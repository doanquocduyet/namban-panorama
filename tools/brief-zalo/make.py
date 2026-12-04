#!/usr/bin/env python3
"""Brief Nam Ban — lá thư hằng tháng gửi Zalo (Chú giao 4/12/2026).

MỘT ảnh dọc 1080×1920 mỗi tháng (Chú chọn bản một trang 4/12/2026: "dùng cái này"): lời đầu tháng ·
mặt bằng giá (tự lấy từ Nam Ban Index) · quy hoạch, hạ tầng, pháp lý · đáng chú ý. Nội dung biên tập nằm ở
tools/brief-zalo/<YYYY-MM>.json (viết từ dữ kiện đã kiểm trên site — không thêm số chưa có nguồn). Số giá
KHÔNG gõ tay: đọc data/index/monthly.json, so với tháng trước theo đúng luật của Index (dưới 20 tin → không so,
để trống — Chú bỏ chữ "ít tin, chưa so" 4/12/2026; lệch dưới 3 % → "đi ngang"). Riêng một loại đất mà Chú cấp
khoảng giá thực địa (khoá "thuc_dia" trong JSON, vd {"view": "3,5–3,9"}) thì dòng đó in khoảng giá ấy, ghi
"ghi nhận thực địa" ở dòng phụ và chú thích — không gán cho Index.

    python3 tools/brief-zalo/make.py 2026-11        # ra brief-zalo/2026-11.png
    python3 tools/brief-zalo/make.py 2026-11 --html # chỉ ghi HTML để xem

Ảnh ra ở brief-zalo/ (công khai trên web) để Chú mở bằng điện thoại, bấm giữ → lưu → gửi Zalo.
"""
import html, json, os, re, subprocess, sys, tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, "brief-zalo")
GROUPS = [
    ("tach_thua_150_300", "Đất nền 150–300 m²", "tách thửa"),
    ("lo_500_tho_cu", "Lô khoảng 500 m²", "có thổ cư"),
    ("dat_tren_1000", "Đất trên 1.000 m²", "tách từ rẫy"),
    ("view", "Lô view hồ, đồi", "toàn cảnh"),
]


def vn(x, nd=2):
    return f"{x:.{nd}f}".replace(".", ",")


def prev_month(m):
    y, mo = map(int, m.split("-"))
    y, mo = (y - 1, 12) if mo == 1 else (y, mo - 1)
    return f"{y}-{mo:02d}"


def prices(month):
    d = json.load(open(os.path.join(ROOT, "data/index/monthly.json"), encoding="utf-8"))
    by = {x["month"]: x for x in d["monthly"]}
    cur, pre = by.get(month), by.get(prev_month(month))
    if not cur:
        raise SystemExit(f"monthly.json chưa có tháng {month}")
    pm = int(prev_month(month)[5:])
    rows = []
    for key, name, sub in GROUPS:
        g = cur["ghi_nhan"]["groups"].get(key) or {}
        p = (pre or {}).get("ghi_nhan", {}).get("groups", {}).get(key) or {}
        med, n = g.get("median_vnd_m2"), g.get("n") or 0
        if not med or n < 10:
            rows.append({"name": name, "sub": sub, "val": None, "n": n, "chg": f"{n} tin, chưa đủ để tính"})
            continue
        chg = ""
        pmed, pn = p.get("median_vnd_m2"), p.get("n") or 0
        if pmed and n >= 20 and pn >= 20:  # dưới 20 tin ở một trong hai tháng: không so, để trống
            pct = (med / pmed - 1) * 100
            if abs(pct) < 3:
                chg = f"đi ngang so tháng {pm}"
            else:
                chg = f"{'↑' if pct > 0 else '↓'} {abs(pct):.0f}% so tháng {pm}"
        rows.append({"name": name, "sub": sub, "val": vn(med / 1e6), "n": n, "chg": chg})
    # ngày đo: tháng đang mở lấy từ idx-live-state, tháng đã đóng ghi cả tháng
    until = ""
    try:
        st = json.load(open(os.path.join(ROOT, "tools/idx-live-state.json"), encoding="utf-8"))
        y, mo = month.split("-")
        if st.get("ky") == f"{int(mo)}/{y}" and cur.get("status") != "closed":
            until = st.get("d_full", "")
    except Exception:
        pass
    return rows, until


def build(month):
    c = json.load(open(os.path.join(HERE, f"{month}.json"), encoding="utf-8"))
    y, mo = month.split("-")
    mo = int(mo)
    rows, until = prices(month)
    fd = c.get("thuc_dia") or {}
    for (key, _, _), r in zip(GROUPS, rows):
        if key in fd:
            r.update(val=fd[key], chg="", sub=r["sub"] + " · ghi nhận thực địa", fd=True)
    def e(t):  # chữ thân thư: khoảng số không bẻ đôi, số dính đơn vị, gạch nối không đứng đầu dòng
        t = html.escape(t)
        t = re.sub(r"(\d) (m²|m|ha|tầng|năm|làn|lĩnh vực|tin|tỷ|triệu)(?=[\s,.;:)]|$)", "\\1\u00a0\\2", t)
        t = t.replace(" – ", "\u00a0– ")
        t = re.sub(r"(tháng|quý) (\d)", "\\1\u00a0\\2", t)
        return re.sub(r"\d[\d.,]*–\d[\d.,]*(?:\s(?:triệu|tỷ|m²|ha)(?:/m²)?)?",
                      lambda m: '<span style="white-space:nowrap">' + m.group(0) + "</span>", t)
    lede = "".join(f"<p>{e(p)}</p>" for p in c["lede"])
    note = f'<div class="note">{e(c["lede_note"])}</div>' if c.get("lede_note") else ""
    pr = "".join(
        f'<div class="row"><div class="nm">{html.escape(r["name"])}<span>{html.escape(r["sub"])}'
        + ("" if r.get("fd") else f' · {r["n"]}\u00a0tin') + '</span></div>'
        + (f'<div class="v">{r["val"]}<small>tr/m²</small></div>' if r["val"] else '<div class="v na">—</div>')
        + f'<div class="ch">{e(r["chg"])}</div></div>'
        for r in rows)
    meas = f"đo tới {until}" if until else f"cả tháng {mo}/{y}"
    fdn = [r["name"].replace(" ", "\u00a0") for r in rows if r.get("fd")]
    fdnote = (f" {', '.join(fdn)}: khoảng giá ghi nhận thực địa của chúng tôi tháng {mo}/{y}." if fdn else "")

    def items(lst):
        return "".join(f'<li><b>{e(i["d"])}</b><span>{e(i["t"])}</span></li>' for i in lst)

    top = (f'<div class="top"><div class="kick">Nam Ban Panorama · lá thư hằng tháng</div>'
           f'<h1>Brief Nam Ban</h1><div class="issue">Tháng {mo} · {y}</div></div><div class="rule"></div>')
    foot = (f'<div class="foot"><div class="d">nambanpanorama.com</div>'
            f'<div class="t">Hiểu vùng đất trước khi hiểu giá đất</div></div>')
    body = (top + f'<div class="sec lede"><div class="sh"><i>01</i><span>Tháng này ở Nam Ban</span></div>{lede}{note}</div>'
            f'<div class="sec"><div class="sh"><i>02</i><span>Mặt bằng giá</span></div>{pr}'
            f'<div class="pnote">Trung vị giá rao trên tin đăng, {meas}, triệu đồng/m². Giá rao, chưa phải giá chốt. '
            f'Nguồn: Nam Ban Index.{e(fdnote)}</div></div>'
            f'<div class="sec"><div class="sh"><i>03</i><span>Quy hoạch, hạ tầng, pháp lý</span></div>'
            f'<ul>{items(c["quy_hoach"])}</ul></div>'
            f'<div class="sec"><div class="sh"><i>04</i><span>Đáng chú ý</span></div><ul>{items(c["chu_y"])}</ul></div>' + foot)
    return f"""<!doctype html><html lang="vi"><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,300;0,9..144,400;1,9..144,300;1,9..144,400&family=Be+Vietnam+Pro:wght@300;400;500&display=block" rel="stylesheet">
<style>
:root{{--s:1;--ink:#1a1815;--paper:#f1ece2;--card:#faf6ee;--forest:#2f4034;--clay:#9d5d38;--muted:#6e6759;--line:#d9cfbd;}}
*{{box-sizing:border-box;margin:0;padding:0}}
html,body{{width:1080px;height:1920px;background:var(--paper);overflow:hidden}}
body{{font-family:'Be Vietnam Pro',sans-serif;color:var(--ink);padding:calc(92px*var(--s)) 88px 0;display:flex;flex-direction:column}}
.top{{text-align:center}}
.kick{{font-size:calc(19px*var(--s));letter-spacing:.32em;text-transform:uppercase;color:var(--clay);font-weight:500}}
h1{{font-family:'Fraunces',serif;font-weight:300;font-size:calc(116px*var(--s));letter-spacing:-.01em;line-height:1;margin-top:calc(26px*var(--s))}}
.issue{{font-family:'Fraunces',serif;font-style:italic;font-weight:300;font-size:calc(40px*var(--s));color:var(--forest);margin-top:calc(16px*var(--s))}}
.rule{{border-top:2px solid var(--ink);border-bottom:1px solid var(--ink);height:6px;margin:calc(40px*var(--s)) 0 0}}
.sec{{margin-top:calc(50px*var(--s))}}
.sh{{display:flex;align-items:baseline;gap:18px;margin-bottom:calc(20px*var(--s))}}
.sh i{{font-family:'Fraunces',serif;font-weight:300;font-size:calc(28px*var(--s));color:#8a8172}}
.sh span{{font-size:calc(19px*var(--s));letter-spacing:.3em;text-transform:uppercase;color:var(--clay);font-weight:500}}
.lede p{{font-family:'Fraunces',serif;font-weight:300;font-size:calc(38px*var(--s));line-height:1.42;text-wrap:pretty}}
.lede p+p{{margin-top:calc(16px*var(--s))}}
.note{{font-size:calc(19px*var(--s));color:var(--muted);font-style:italic;margin-top:calc(12px*var(--s))}}
.row{{display:grid;grid-template-columns:1.25fr 1fr 1fr;align-items:baseline;gap:16px;padding:calc(16px*var(--s)) 0;border-top:1px solid var(--line)}}
.row:last-of-type{{border-bottom:1px solid var(--line)}}
.nm{{font-size:calc(26px*var(--s));line-height:1.25}}
.nm span{{display:block;font-size:calc(18px*var(--s));color:var(--muted);margin-top:4px}}
.v{{white-space:nowrap;font-family:'Fraunces',serif;font-weight:400;font-size:calc(54px*var(--s));line-height:1;color:var(--forest);text-align:right}}
.v small{{font-family:'Be Vietnam Pro',sans-serif;font-size:calc(18px*var(--s));color:var(--muted);margin-left:8px}}
.ch{{font-size:calc(20px*var(--s));color:var(--muted);text-align:right}}
.pnote{{font-size:calc(18px*var(--s));color:var(--muted);margin-top:calc(12px*var(--s));line-height:1.5}}
ul{{list-style:none}}
li{{display:grid;grid-template-columns:150px 1fr;gap:18px;padding:calc(13px*var(--s)) 0;border-top:1px solid var(--line)}}
li:last-child{{border-bottom:1px solid var(--line)}}
li b{{font-family:'Fraunces',serif;font-style:italic;font-weight:400;font-size:calc(25px*var(--s));color:var(--forest);line-height:1.35}}
li span{{font-size:calc(25px*var(--s));line-height:1.42;text-wrap:pretty}}
.foot{{margin-top:auto;padding:calc(34px*var(--s)) 0 calc(60px*var(--s));text-align:center;border-top:1px solid var(--ink)}}
.foot .d{{font-family:'Fraunces',serif;font-size:calc(30px*var(--s));letter-spacing:.04em}}
.foot .t{{font-family:'Fraunces',serif;font-style:italic;font-weight:300;font-size:calc(22px*var(--s));color:var(--muted);margin-top:8px}}
</style></head><body>
{body}
</body></html>"""


RENDER = r"""
const { chromium } = require('playwright');
(async () => {
  const [src, out] = process.argv.slice(2);
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
  await p.goto('file://' + src, { waitUntil: 'networkidle' });
  await p.evaluate(async () => { await Promise.all(['300 40px Fraunces','italic 300 40px Fraunces','400 40px Fraunces','400 20px "Be Vietnam Pro"','500 20px "Be Vietnam Pro"'].map(f => document.fonts.load(f))); await document.fonts.ready; });
  // co chữ từng nấc tới khi vừa 1920 px (chân trang không bị đẩy ra ngoài)
  let s = 1;
  for (; s >= 0.6; s = Math.round((s - 0.01) * 100) / 100) {
    await p.evaluate(v => document.documentElement.style.setProperty('--s', v), s);
    const over = await p.evaluate(() => { const f = document.querySelector('.foot'); return f.getBoundingClientRect().bottom > 1920 || document.body.scrollHeight > 1920; });
    if (!over) break;
  }
  const fontsOk = await p.evaluate(() => document.fonts.check('300 40px Fraunces') && document.fonts.check('400 20px "Be Vietnam Pro"'));
  await p.screenshot({ path: out, clip: { x: 0, y: 0, width: 1080, height: 1920 } });
  console.log(JSON.stringify({ scale: s, fontsOk }));
  await b.close();
})();
"""


def main():
    month = sys.argv[1]
    tmp = tempfile.mkdtemp()
    js = os.path.join(tmp, "render.js")
    open(js, "w").write(RENDER)
    os.makedirs(OUT, exist_ok=True)
    env = dict(os.environ)
    if "NODE_PATH" not in env:
        env["NODE_PATH"] = subprocess.check_output(["npm", "root", "-g"], text=True).strip()
    for _ in (1,):
        src = os.path.join(tmp, f"brief-{month}.html")
        open(src, "w", encoding="utf-8").write(build(month))
        if "--html" in sys.argv:
            print(src)
            continue
        out = os.path.join(OUT, f"{month}.png")
        r = subprocess.run(["node", js, src, out], env=env, capture_output=True, text=True)
        if r.returncode:
            raise SystemExit(r.stderr[-2000:])
        info = json.loads(r.stdout.strip().splitlines()[-1])
        if not info["fontsOk"]:
            raise SystemExit("Font Fraunces / Be Vietnam Pro chưa tải được — không ghi ảnh dùng font dự phòng.")
        if info["scale"] < 0.6:
            raise SystemExit("Thư quá dài (phải co chữ dưới 60 %) — bớt mục hoặc rút câu trong file JSON.")
        print(f"Đã ghi {os.path.relpath(out, ROOT)} (cỡ chữ ×{info['scale']})")


if __name__ == "__main__":
    main()
