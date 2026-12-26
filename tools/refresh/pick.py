#!/usr/bin/env python3
"""Lập danh sách trang cần làm mới mỗi tháng (Chú duyệt 26/12/2026: 30 trang, 4 đợt, tự đăng).

  python3 tools/refresh/pick.py [thư-mục-GSC]   lập hàng đợi tháng này (đã có thì thôi; --force để lập lại)
  python3 tools/refresh/pick.py --next [N]      in N trang kế tiếp chưa làm trong tháng (mặc định 8)
  python3 tools/refresh/pick.py --done <slug> sua|giu ["ghi chú"]   ghi sổ: đã sửa / đã kiểm, giữ nguyên

Chạy trong gsc-report.yml, TRƯỚC bước mã hoá. Repo công khai → queue.json chỉ có slug, lý do, chỗ nghi cũ;
từ khoá và số Google chỉ ghi vào <thư-mục-GSC>/lam-moi.md, file đó được mã hoá cùng báo cáo.
Không có thư mục GSC thì xếp theo CORE + trang lâu chưa kiểm.
"""
import datetime as D, glob, html, json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
HERE = os.path.join(ROOT, "tools", "refresh")
Q, LOG = os.path.join(HERE, "queue.json"), os.path.join(HERE, "log.json")
SIZE = 32  # 4 đợt × 8 trang
TODAY = (D.datetime.now(D.timezone.utc) + D.timedelta(hours=7)).date()
MONTH = TODAY.strftime("%Y-%m")

# Key quan trọng: tháng nào cũng có mặt dù số Google thấp.
CORE = """mua-dat-nam-ban ban-dat-nam-ban dat-gan-da-lat tiem-nang-dau-tu tach-thua-dat-nam-ban bang-gia-dat-nam-ban
nam-ban-la-gi thac-voi-nam-ban duong-di-nam-ban san-bay-lien-khuong-mo-lai xa-nam-ban-lam-ha cho-nam-ban
vung-ven-da-lat-nao-tot-nhat mua-nha-xay-san-nam-ban""".split()
# Máy đã tự cập nhật, giao diện khoá, hoặc trang không có nội dung cần kiểm.
SKIP = {"index", "namban-index", "nam-ban-co-gi-moi", "nam-ban", "dat", "dau-tu", "brief", "brief-01", "doc-nhanh",
        "hoi-nhanh", "trao-doi", "ra", "doc-lo-dat"}


def jl(p, d):
    return json.load(open(p, encoding="utf-8")) if os.path.exists(p) else d


def dump(p, o):
    open(p, "w", encoding="utf-8").write(json.dumps(o, ensure_ascii=False, indent=1) + "\n")


def path(slug):
    for f in (slug + ".html", slug + "/index.html"):
        if os.path.exists(os.path.join(ROOT, f)):
            return os.path.join(ROOT, f)


def stale(slug):
    """Mốc thời gian trong chữ đã quá 60 ngày — chỉ là gợi ý chỗ cần nhìn, không phải kết luận sai."""
    t = open(path(slug), encoding="utf-8").read()
    t = re.sub(r"<head.*?</head>|<(script|style|nav|footer|figure|time)\b.*?</\1>", " ", t, flags=re.S)
    t = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", t)).replace("\xa0", " "))
    out = []
    pat = r"(?:[Tt]ính tới|[Tt]ính đến|[Tt]ới(?: ngày| tháng)?|[Tt]heo giá|[Cc]hưa có[^.]{0,40}tới)\s*(?:ngày |tháng )?((?:\d{1,2}/)?\d{1,2}/20\d\d)"
    for m in re.finditer(pat, t):
        p = [int(x) for x in m.group(1).split("/")]
        try:
            d = D.date(p[-1], p[-2], p[0] if len(p) == 3 else 28)
        except ValueError:
            continue
        if (TODAY - d).days > 60:
            out.append(t[max(0, m.start() - 40):m.end() + 40].strip())
    out += [t[max(0, m.start() - 40):m.end() + 40].strip() for m in re.finditer(r"giữa năm 20\d\d|đầu năm 20\d\d", t)]
    return list(dict.fromkeys(out))[:4]


def build(gsc):
    log = jl(LOG, {})
    data = {}
    if gsc:
        fs = sorted(glob.glob(os.path.join(gsc, "panorama-*.json")))
        data = json.load(open(fs[-1], encoding="utf-8")) if fs else {}
    pages = {}
    for u, v in data.get("pages", {}).items():
        s = u.strip("/")
        if s and s not in SKIP and path(s) and "noindex" not in open(path(s), encoding="utf-8").read(6000):
            pages[s] = v
    pick, why = [], {}

    def add(s, r):
        if s not in why and s not in SKIP and path(s) and len(pick) < SIZE:
            pick.append(s); why[s] = r
    for s in CORE:
        add(s, "key quan trọng")
    near = [s for s, v in pages.items() if 10.5 < v["pos"] <= 30 and v["imp"] >= 5]
    for s in sorted(near, key=lambda s: -pages[s]["imp"])[:8]:
        add(s, "sát trang 1")
    for s in sorted((s for s in pages if pages[s]["pos"] <= 10.5), key=lambda s: -pages[s]["imp"]):
        add(s, "đang hiện trên Google")
    for s in sorted(log, key=lambda s: log[s]["kiem"]):
        add(s, "lâu chưa kiểm")
    pick.sort(key=lambda s: log.get(s, {}).get("kiem", "2000-01-01"))  # lâu chưa kiểm làm trước
    dump(Q, {"thang": MONTH, "lap_ngay": TODAY.isoformat(), "nguon": "GSC" if pages else "không có số GSC",
             "trang": [{"slug": s, "vi_sao": why[s], "nghi_cu": stale(s)} for s in pick]})
    if gsc and pages:
        L = [f"# Làm mới tháng {MONTH} — số Google từng trang", ""]
        for s in pick:
            v = pages.get(s)
            L.append(f"## {s} — {why[s]}" + (f" · hiện {v['imp']}, bấm {v['clicks']}, vị trí {v['pos']}" if v else " · chưa có số"))
            for q, x in sorted(data.get("queries", {}).items(), key=lambda z: -z[1]["imp"]):
                if any(k.strip("/") == s for k in x.get("by_page", {})):
                    L.append(f"- {q} (vị trí {x['pos']}, hiện {x['imp']})")
            L.append("")
        open(os.path.join(gsc, "lam-moi.md"), "w", encoding="utf-8").write("\n".join(L))
    print(f"Hàng đợi {MONTH}: {len(pick)} trang ({'có' if pages else 'không có'} số Google)")


a = sys.argv[1:]
if a and a[0] == "--next":
    q, log = jl(Q, {"thang": "", "trang": []}), jl(LOG, {})
    if q["thang"] != MONTH:
        build(None); q = jl(Q, {})
    left = [x for x in q["trang"] if log.get(x["slug"], {}).get("kiem", "")[:7] != MONTH]
    n = int(a[1]) if len(a) > 1 else 8
    print(f"Tháng {MONTH}: còn {len(left)}/{len(q['trang'])} trang, lấy {min(n, len(left))}")
    for x in left[:n]:
        print(f"- {x['slug']} | {x['vi_sao']} | lần kiểm trước {log.get(x['slug'], {}).get('kiem', 'chưa')}")
        for z in x["nghi_cu"]:
            print("    nghi cũ:", z)
elif a and a[0] == "--done":
    if len(a) < 3 or a[2] not in ("sua", "giu") or not path(a[1]):
        sys.exit("Cách dùng: --done <slug> sua|giu [ghi chú]")
    log = jl(LOG, {}); e = log.setdefault(a[1], {})
    e["kiem"] = TODAY.isoformat()
    if a[2] == "sua":
        e["sua"] = TODAY.isoformat()
    e["ghi"] = a[3] if len(a) > 3 else ("đã sửa" if a[2] == "sua" else "không có gì mới, giữ nguyên ngày")
    dump(LOG, dict(sorted(log.items()))); print("ghi", a[1], e)
else:
    g = next((x for x in a if not x.startswith("--")), None)
    if jl(Q, {}).get("thang") == MONTH and "--force" not in a:
        print(f"Hàng đợi {MONTH} đã có, giữ nguyên.")
    else:
        build(g)
