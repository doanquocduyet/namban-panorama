#!/usr/bin/env python3
"""Theo dõi nguồn tin về Nam Ban (Chú giao 2/12/2026: "cập nhật liên tục tất cả cho web theo các link này").

Chạy trên GitHub (workflow source-watch.yml), không tốn token. Mỗi lượt:
  1. đọc trang danh sách của từng nguồn (cổng xã, namban.vn), tôn trọng robots.txt;
  2. so với tools/source-watch/state.json — link bài nào chưa thấy thì là tin mới;
  3. tải bài mới, lưu chữ vào tools/source-watch/inbox/<ngày>-<nguồn>-<slug>.md.
Phiên Claude theo lịch đọc inbox, lọc theo CLAUDE.md (tin có bài nhà → vào bài nhà; không đăng mọi tin
của xã; namban.vn chỉ là radar đề tài, không phải nguồn dữ kiện, không chép), rồi đánh dấu đã xử lý
bằng: python3 tools/source-watch.py --done <file inbox> [...].

Lượt đầu (state trống) chỉ ghi nhận mọi link làm mốc, không đổ hàng trăm bài cũ vào inbox.
--snapshot: lưu chữ của các trang danh sách vào tools/source-watch/snapshots/ để người xem cấu trúc.
"""
import argparse, datetime as dt, hashlib, html, json, os, re, sys, time
import urllib.parse, urllib.request, urllib.robotparser
import xml.etree.ElementTree as ET

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = os.path.join(ROOT, "tools", "source-watch")
STATE = os.path.join(BASE, "state.json")
INBOX = os.path.join(BASE, "inbox")
DONE = os.path.join(BASE, "done")
SNAP = os.path.join(BASE, "snapshots")
UA = "Mozilla/5.0 (compatible; SourceWatch/1.0)"
VN = dt.timezone(dt.timedelta(hours=7))

SOURCES = [
    {"id": "xa", "name": "Cổng thông tin xã Nam Ban Lâm Hà", "kind": "html",
     "host": "nambanlamha.lamdong.gov.vn",
     "pages": ["https://nambanlamha.lamdong.gov.vn/",
               "https://nambanlamha.lamdong.gov.vn/du-lich-360"]},
    # Cổng xã (và mọi trang *.lamdong.gov.vn, IP 14.225.40.38) chặn máy ở nước ngoài — cả máy GitHub lẫn phiên
    # Claude đều "Network is unreachable" (đo 2/12/2026). Giữ nguồn này phòng khi mở lại; tin của xã thường lên
    # Báo Lâm Đồng nên đọc thêm nguồn dưới.
    {"id": "baolamdong", "name": "Báo Lâm Đồng (lọc theo đường dẫn bài, rồi kiểm thân bài)", "kind": "daily",
     "host": "baolamdong.vn", "daily": "https://baolamdong.vn/sitemap-article-{d}.xml", "days": 3,
     # Tầng 1 — đường dẫn có địa danh trong vùng. Vẫn kiểm thân bài vì "viet-nam-ban-256gb" cũng khớp "nam-ban".
     "match": r"(?<!viet)(^|-)(nam-ban|lam-ha|dinh-van|phi-to|nam-ha-lam-ha|thac-voi|linh-an|tong-doi|tien-lam|"
              r"lien-khuong|ta-nung|dt-?725|deo-ca|prenn|me-linh|dong-thanh|gia-lam|tan-ha-lam-ha)(-|$)",
     # Tầng 2 — chủ đề Panorama theo dõi ở cấp tỉnh (đất đai, quy hoạch, hạ tầng, cây trồng). Chỉ nhận khi thân bài
     # nói tới Lâm Đồng hoặc địa danh trong vùng; tin giá cà phê mỗi ngày, dự báo thời tiết cả nước bị bỏ.
     "match_topic": r"(^|-)(tach-thua|hop-thua|chuyen-muc-dich|bang-gia-dat|gia-dat|luat-dat-dai|dat-dai|thu-hoi-dat|"
                    r"giai-phong-mat-bang|dau-gia|quy-hoach|cao-toc|giay-phep-xay-dung|ca-phe|eudr|dau-tam|bo-sap|"
                    r"ocop|bat-dong-san|nha-o-xa-hoi|san-bay|duong-ket-noi|du-lich-nong-nghiep)(-|$)",
     "skip": r"^(gia-ca-phe-(hom-nay|chieu-nay)|du-bao-thoi-tiet|thoi-tiet-ngay)|website|ky-gui|bo-xit",
     # Tầng 2 không có địa danh trong vùng thì chỉ nhận khi tựa có "Lâm Đồng" và chủ đề là đất đai, hạ tầng lớn, EUDR.
     "topic_core": r"(^|-)(tach-thua|hop-thua|chuyen-muc-dich|bang-gia-dat|gia-dat|luat-dat-dai|dat-dai|thu-hoi-dat|"
                   r"giay-phep-xay-dung|eudr|cao-toc|san-bay)(-|$)",
     "pages": []},
    # lamdong.gov.vn và cổng xã: máy GitHub và máy phiên Claude không vào được, nhưng công cụ đọc web (WebFetch) của
    # phiên Claude vào được (kiểm 16/12/2026). Nên hai nguồn này do phiên Claude theo lịch đọc, xem CLAUDE_ONLY.
    {"id": "nambanvn", "name": "namban.vn (blog cá nhân — chỉ dùng làm radar đề tài)", "kind": "sitemap",
     "host": "namban.vn", "sitemap": "https://namban.vn/sitemap_index.xml",
     "pages": ["https://namban.vn/", "https://namban.vn/blog/"]},
]
# Link không phải bài: trang chức năng, phân trang, tệp, mạng xã hội.
# Nguồn chỉ đọc được bằng công cụ đọc web của phiên Claude (không chạy ở đây). Phiên theo lịch đọc các trang này,
# lọc tin theo KEEP / chủ đề như dưới, rồi xử lý như tin trong inbox.
CLAUDE_ONLY = [
    "https://lamdong.gov.vn/ (Tin nổi bật, Tin trong tỉnh, Tin địa phương, Văn bản chỉ đạo)",
    "https://lamdong.gov.vn/sitemap",
    "https://nambanlamha.lamdong.gov.vn/ (cổng xã: tin tức sự kiện, thông báo)",
]
# Thân bài phải nhắc một trong các tên này mới vào inbox (tầng 1); tầng 2 nhận thêm "Lâm Đồng".
KEEP = re.compile(r"(?<!Việt )Nam Ban|Lâm Hà|Đinh Văn|Phi Tô|Liên Khương|Tà Nung|thác Voi|Linh Ẩn|Tổng Đội|Tiền Lâm|"
                  r"ĐT\.?\s?725|Prenn|Đèo Cả|Nam Hà Lâm Hà|Tân Hà Lâm Hà", re.I)
SKIP = re.compile(r"(/tag/|/category/|/author/|/page/\d|/wp-|/feed|/lien-he|/contact|/gioi-thieu-ban-than|"
                  r"/chinh-sach|/sitemap|/search|/tim-kiem|/dang-nhap|/login|#|\.(jpg|jpeg|png|gif|webp|pdf|docx?|xlsx?|zip)$)",
                  re.I)


def now_vn():
    return dt.datetime.now(VN)


_robots = {}


def allowed(url):
    p = urllib.parse.urlsplit(url)
    key = f"{p.scheme}://{p.netloc}"
    if key not in _robots:
        rp = urllib.robotparser.RobotFileParser()
        try:
            req = urllib.request.Request(key + "/robots.txt", headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=30) as r:
                rp.parse(r.read().decode("utf-8", "ignore").splitlines())
        except Exception:
            rp.parse([])  # không đọc được robots.txt thì coi như không cấm
        _robots[key] = rp
    return _robots[key].can_fetch(UA, url)


def get(url, tries=3):
    if not allowed(url):
        raise RuntimeError(f"robots.txt không cho đọc {url}")
    last = None
    for i in range(tries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept-Language": "vi,en;q=0.5"})
            with urllib.request.urlopen(req, timeout=45) as r:
                raw = r.read()
                enc = r.headers.get_content_charset() or "utf-8"
                return raw.decode(enc, "ignore")
        except Exception as e:  # noqa: BLE001
            last = e
            time.sleep(4 * (i + 1))
    raise RuntimeError(f"{url}: {last}")


def text_of(fragment):
    s = re.sub(r"(?is)<(script|style|noscript|svg|header|footer|nav|form)\b.*?</\1>", " ", fragment)
    s = re.sub(r"(?i)<br\s*/?>|</(p|div|li|h[1-6]|tr)>", "\n", s)
    s = html.unescape(re.sub(r"<[^>]+>", " ", s))
    s = re.sub(r"[ \t ]+", " ", s)
    return "\n".join(l.strip() for l in s.splitlines() if l.strip())


def anchors(page_html, base, host):
    out = {}
    for href, inner in re.findall(r'(?is)<a\b[^>]*href="([^"]+)"[^>]*>(.*?)</a>', page_html):
        url = urllib.parse.urljoin(base, html.unescape(href)).split("#")[0]
        p = urllib.parse.urlsplit(url)
        if p.netloc.lower().removeprefix("www.") != host or SKIP.search(url):
            continue
        t = re.sub(r"\s+", " ", text_of(inner)).strip()
        if len(t) >= 20 and url.rstrip("/") != f"{p.scheme}://{p.netloc}":
            out.setdefault(url, t)
    return out


def sitemap_urls(url, depth=0):
    xml = get(url)
    root = ET.fromstring(xml.encode("utf-8", "ignore"))
    ns = {"s": "http://www.sitemaps.org/schemas/sitemap/0.9"}
    found = {}
    for sm in root.findall("s:sitemap", ns):
        loc = sm.findtext("s:loc", default="", namespaces=ns)
        if depth < 2 and re.search(r"(post|page)-sitemap", loc):
            found.update(sitemap_urls(loc, depth + 1))
    for u in root.findall("s:url", ns):
        loc = u.findtext("s:loc", default="", namespaces=ns)
        if loc and not SKIP.search(loc):
            found[loc] = u.findtext("s:lastmod", default="", namespaces=ns)
    return found


def article(url):
    page = get(url)
    title = re.search(r"(?is)<h1[^>]*>(.*?)</h1>", page) or re.search(r"(?is)<title>(.*?)</title>", page)
    title = text_of(title.group(1)) if title else url
    body = None
    for pat in (r"(?is)<article\b.*?</article>", r'(?is)<div[^>]+class="[^"]*(entry-content|post-content|news-content|'
                r'article-content|noidung|content-detail|detail)[^"]*".*?</div>\s*</div>'):
        m = re.search(pat, page)
        if m and len(text_of(m.group(0))) > 300:
            body = text_of(m.group(0))
            break
    if body is None:
        body = text_of(re.sub(r"(?is)^.*?<body[^>]*>", "", page))
    date = re.search(r'(?i)(datePublished"?\s*[:=]\s*"?|article:published_time" content=")([0-9T:+\-]{10,25})', page)
    return title.strip(), (date.group(2) if date else ""), body[:20000]


def slugify(t):
    t = re.sub(r"[đĐ]", "d", t.lower())
    import unicodedata
    t = unicodedata.normalize("NFKD", t).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", t).strip("-")[:60] or hashlib.md5(t.encode()).hexdigest()[:8]


def load_state():
    if os.path.exists(STATE):
        return json.load(open(STATE, encoding="utf-8"))
    return {"sources": {}}


def save_state(st):
    os.makedirs(BASE, exist_ok=True)
    with open(STATE, "w", encoding="utf-8") as f:
        json.dump(st, f, ensure_ascii=False, indent=1, sort_keys=True)
        f.write("\n")


def run(snapshot=False, backfill=0):
    st = load_state()
    today = now_vn().strftime("%Y-%m-%d")
    report = []
    for src in SOURCES:
        sid = src["id"]
        s = st["sources"].setdefault(sid, {"seen": {}, "errors": 0})
        first = not s["seen"]
        found = {}
        try:
            if src["kind"] == "sitemap":
                for u, lm in sitemap_urls(src["sitemap"]).items():
                    found[u] = lm
            if src["kind"] == "daily":
                for k in range(max(src["days"], backfill)):
                    d = (now_vn() - dt.timedelta(days=k)).strftime("%Y-%m-%d")
                    for u in sitemap_urls(src["daily"].format(d=d)):
                        slug = u.rstrip("/").rsplit("/", 1)[-1]
                        if src.get("skip") and re.search(src["skip"], slug, re.I):
                            continue
                        if re.search(src["match"], slug, re.I):
                            found[u] = "vung"
                        elif src.get("match_topic") and re.search(src["match_topic"], slug, re.I):
                            found[u] = "chu-de"
                    time.sleep(1)
            for pg in src["pages"]:
                ph = get(pg)
                if snapshot:
                    os.makedirs(SNAP, exist_ok=True)
                    with open(os.path.join(SNAP, f"{sid}-{slugify(pg)}.txt"), "w", encoding="utf-8") as f:
                        f.write(f"# {pg} — đọc {now_vn():%d/%m/%Y %H:%M}\n\n{text_of(ph)[:40000]}\n")
                for u, t in anchors(ph, pg, src["host"]).items():
                    found.setdefault(u, t)
                time.sleep(2)
            s["errors"] = 0
            s["last_ok"] = today
        except Exception as e:  # noqa: BLE001
            s["errors"] = s.get("errors", 0) + 1
            s["last_error"] = f"{today}: {str(e)[:300]}"
            report.append(f"{sid}: LỖI {e}")
            print(f"::warning::source-watch {sid}: {e}")
            continue
        new = [u for u in found if u not in s["seen"]]
        for u in found:
            s["seen"].setdefault(u, today)
        if first:
            report.append(f"{sid}: lượt đầu, ghi nhận {len(found)} link làm mốc")
            continue
        n_saved = n_drop = 0
        for u in new[:40]:
            if n_saved >= 15:
                break
            try:
                title, date, body = article(u)
            except Exception as e:  # noqa: BLE001
                report.append(f"{sid}: không tải được {u}: {e}")
                continue
            tier = found.get(u) if src["kind"] == "daily" else ""
            if tier:
                # Chỉ xét tựa + phần đầu bài: phần cuối trang báo hay lẫn tin liên quan, nhắc địa danh không dính bài.
                hits = sorted({m.group(0) for m in KEEP.finditer(title + "\n" + body[:6000])})
                slug = u.rstrip("/").rsplit("/", 1)[-1]
                core = (tier == "chu-de" and "Lâm Đồng" in title and src.get("topic_core")
                        and re.search(src["topic_core"], slug, re.I))
                if not hits and not core:
                    n_drop += 1
                    time.sleep(1)
                    continue
                tier = f"{tier} · {', '.join(hits[:6]) or 'Lâm Đồng'}"
            os.makedirs(INBOX, exist_ok=True)
            fn = os.path.join(INBOX, f"{today}-{sid}-{slugify(title)}.md")
            with open(fn, "w", encoding="utf-8") as f:
                f.write(f"---\nsource: {sid}\nsource_name: {src['name']}\nurl: {u}\ntitle: {title}\n"
                        f"published: {date}\nfirst_seen: {today}\n" + (f"match: {tier}\n" if tier else "") +
                        f"---\n\n{body}\n")
            n_saved += 1
            time.sleep(2)
        report.append(f"{sid}: {len(found)} link, {len(new)} mới, lưu {n_saved} vào inbox, bỏ {n_drop} (thân bài không nói tới vùng)")
    save_state(st)
    report.append("Đọc bằng phiên Claude (máy này không vào được): " + " · ".join(CLAUDE_ONLY))
    print("\n".join(report))


def done(files):
    os.makedirs(DONE, exist_ok=True)
    for fp in files:
        if os.path.exists(fp):
            os.replace(fp, os.path.join(DONE, os.path.basename(fp)))
            print("đã xử lý:", os.path.basename(fp))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--snapshot", action="store_true")
    ap.add_argument("--done", nargs="+")
    ap.add_argument("--backfill", type=int, default=0, help="đọc lùi N ngày sitemap Báo Lâm Đồng (chạy tay)")
    a = ap.parse_args()
    if a.done:
        done(a.done)
    else:
        run(snapshot=a.snapshot, backfill=a.backfill)
