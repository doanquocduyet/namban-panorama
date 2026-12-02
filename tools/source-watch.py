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
    {"id": "baolamdong", "name": "Báo Lâm Đồng (lọc theo đường dẫn bài)", "kind": "daily",
     "host": "baolamdong.vn", "daily": "https://baolamdong.vn/sitemap-article-{d}.xml", "days": 3,
     "match": r"nam-ban|thac-voi|chua-linh-an|tong-doi|cau-tien-lam|lien-khuong|ta-nung|nam-ha-lam-ha|dt-?725",
     "pages": []},
    {"id": "nambanvn", "name": "namban.vn (blog cá nhân — chỉ dùng làm radar đề tài)", "kind": "sitemap",
     "host": "namban.vn", "sitemap": "https://namban.vn/sitemap_index.xml",
     "pages": ["https://namban.vn/", "https://namban.vn/blog/"]},
]
# Link không phải bài: trang chức năng, phân trang, tệp, mạng xã hội.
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


def run(snapshot=False):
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
                for k in range(src["days"]):
                    d = (now_vn() - dt.timedelta(days=k)).strftime("%Y-%m-%d")
                    for u in sitemap_urls(src["daily"].format(d=d)):
                        if re.search(src["match"], u, re.I):
                            found[u] = d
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
        n_saved = 0
        for u in new[:15]:
            try:
                title, date, body = article(u)
            except Exception as e:  # noqa: BLE001
                report.append(f"{sid}: không tải được {u}: {e}")
                continue
            os.makedirs(INBOX, exist_ok=True)
            fn = os.path.join(INBOX, f"{today}-{sid}-{slugify(title)}.md")
            with open(fn, "w", encoding="utf-8") as f:
                f.write(f"---\nsource: {sid}\nsource_name: {src['name']}\nurl: {u}\ntitle: {title}\n"
                        f"published: {date}\nfirst_seen: {today}\n---\n\n{body}\n")
            n_saved += 1
            time.sleep(2)
        report.append(f"{sid}: {len(found)} link, {len(new)} mới, lưu {n_saved} vào inbox")
    save_state(st)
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
    a = ap.parse_args()
    if a.done:
        done(a.done)
    else:
        run(snapshot=a.snapshot)
