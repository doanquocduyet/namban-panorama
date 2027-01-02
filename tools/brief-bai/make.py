#!/usr/bin/env python3
"""Dựng một số Panorama Brief từ docs/brief/so-NN.md theo khuôn /mua-nha-xay-san-nam-ban (Brief 07).

  python3 tools/brief-bai/make.py 11 2027-01-02T08:00:00+07:00
Đầu file .md là khối <!-- JSON --> (slug, nhãn, tựa, mô tả, ảnh, thẻ đọc tiếp…), dưới là bài viết markdown gọn:
đoạn, ## mục, bảng |, gạch đầu dòng -, [chữ](/link). Mục "Nguồn & lưu ý" ở cuối.
Sinh: <slug>.html (chưa có mục lục: chạy tools/add-toc.py <slug>) và images/<slug>.jpg (og 1200×630, mờ đen nhẹ mép dưới).
"""
import html, json, os, re, sys
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.chdir(ROOT)
so, ngay = sys.argv[1], sys.argv[2]
md = open(f"docs/brief/so-{so}.md", encoding="utf-8").read()
j, body = re.match(r"<!--\n(.*?)\n-->\n+(.*)", md, re.S).groups()
M = json.loads(j)
B = "https://nambanpanorama.com/"
NB = [("Nam Ban", "Nam&nbsp;Ban"), ("Nam Hà", "Nam&nbsp;Hà"), ("Mê Linh", "Mê&nbsp;Linh"), ("Đông Thanh", "Đông&nbsp;Thanh"), ("Gia Lâm", "Gia&nbsp;Lâm"),
      ("Đà Lạt", "Đà&nbsp;Lạt"), ("Sài Gòn", "Sài&nbsp;Gòn"), ("Liên Khương", "Liên&nbsp;Khương"), ("Bảo Lộc", "Bảo&nbsp;Lộc"), ("Phi Tô", "Phi&nbsp;Tô"), ("đang hái", "đang&nbsp;hái"), ("cao tốc", "cao&nbsp;tốc")]


def nb(s):
    for a, b in NB:
        s = s.replace(a, b)
    s = re.sub(r"(\d) (km|ha|m²|tỷ|triệu|tiếng|năm|tin|đồng|tấn|phút)\b", r"\1&nbsp;\2", s)
    s = re.sub(r"\b([Tt]háng|[Nn]gày|[Qq]uý) (\d|[IVX]|Ba\b|Tư\b|Bảy\b|Chín\b)", r"\1&nbsp;\2", s)
    return s


def giu(s):
    """Giữ hai chữ cuối đi cùng nhau để dòng cuối không rớt một chữ."""
    i = s.rfind(" ")
    return s[:i] + "&nbsp;" + s[i + 1:] if i > 0 and "<" not in s[i:] and len(s) > 30 else s


def inline(s):
    s = html.escape(s, quote=False)
    out, k = [], 0
    for m in re.finditer(r"\[([^\]]+)\]\((/[^)]+)\)", s):
        out += [nb(s[k:m.start()]), f'<a href="{m[2]}">{nb(m[1])}</a>']
        k = m.end()
    return giu("".join(out) + nb(s[k:]))


def bang(rows):
    rows = [[c.strip() for c in r.strip().strip("|").split("|")] for r in rows]
    head, data = rows[0], rows[2:]
    if len(head) == 2:
        t = "".join(f'<tr><th scope="row">{nb(a)}</th><td>{nb(b)}</td></tr>\n' for a, b in data)
        return (f'<div class="tbl-scroll"><table class="fact-table">\n<thead><tr>' + "".join(f'<th scope="col">{nb(h)}</th>' for h in head)
                + f"</tr></thead>\n<tbody>\n{t}</tbody></table></div>")
    t = "".join('<tr><th scope="row">' + nb(r[0]) + "</th>" + "".join(f'<td data-l="{html.escape(h)}">{nb(c)}</td>' for h, c in zip(head[1:], r[1:])) + "</tr>\n" for r in data)
    return ('<div class="tbl-scroll"><table class="fact-table so">\n<thead><tr>' + "".join(f'<th scope="col">{nb(h)}</th>' for h in head)
            + f"</tr></thead>\n<tbody>\n{t}</tbody></table></div>")


def hinh(name, alt, cap):
    w, h = Image.open(f"images/{name}.webp").size
    fig = "margin:38px auto;max-width:460px;" if h > w else "margin:38px 0;"
    return (f'<figure style="{fig}"><img src="/images/{name}.webp" width="{w}" height="{h}" loading="lazy" decoding="async" alt="{html.escape(alt)}" '
            'style="width:100%;height:auto;display:block;border-radius:2px;"><figcaption style="font-family:\'Fraunces\',serif;font-style:italic;font-weight:300;'
            'font-size:13px;color:#6e6759;text-align:center;margin-top:11px;letter-spacing:.2px;line-height:1.5;text-wrap:balance;">' + giu(nb(cap)) + "</figcaption></figure>")


main, src = body.split("\nNguồn & lưu ý\n")
muc = re.split(r"\n## ", "\n" + main.strip())
imgs = list(M["imgs"])
out = []
for im in [x for x in imgs if x[0] == "@đầu"]:  # hình đầu bài: ngay dưới mục lục, trước "Nếu hỏi nhanh"
    out.append(hinh(*im[1:]).replace(' loading="lazy"', "").replace("margin:38px", "margin:6px", 1).replace("margin:6px 0;", "margin:6px 0 34px;").replace("margin:6px auto;", "margin:6px auto 34px;"))
    imgs.remove(im)
for i, sec in enumerate(muc):
    lines = sec.strip().split("\n\n")
    if i:
        t, _, rest = sec.partition("\n")
        out.append(f"<h2>{giu(nb(html.escape(t.strip(), quote=False)))}</h2>")
        lines = rest.strip().split("\n\n")
    for p in lines:
        p = p.strip()
        if not p:
            continue
        ls = p.split("\n")
        k = next((n for n, x in enumerate(ls) if x.startswith(("- ", "|"))), None)
        if k is None:
            if p.startswith("Nếu hỏi nhanh:"):
                out.append('<div class="quick-answer"><strong>Nếu hỏi nhanh:</strong>' + inline(p[14:]) + "</div>")
            else:
                out.append(f"<p>{inline(p)}</p>")
            continue
        if k:
            out.append(f"<p>{inline(' '.join(ls[:k]))}</p>")
        if ls[k].startswith("|"):
            out.append(bang(ls[k:]))
        else:
            out.append("<ul>\n" + "\n".join(f"<li>{inline(x[2:])}</li>" for x in ls[k:]) + "\n</ul>")
    for im in [x for x in imgs if i and t.startswith(x[0])]:
        out.append(hinh(*im[1:]))
        imgs.remove(im)
assert not imgs, ("ảnh không khớp mục nào", imgs)
nguon = "\n".join(f"<li>{inline(x[2:])}</li>" for x in src.strip().split("\n"))
the = "\n".join(f'''  <a href="/{s}" class="next-card">
    <div class="next-card-step">{a}</div>
    <div class="next-card-title">{nb(b)}</div>
    <div class="next-card-desc">{giu(nb(c))}</div>
    <span class="next-card-arrow">→</span>
  </a>''' for s, a, b, c in M["cards"])
ban = f'''<div class="art-body">
''' + "\n\n".join(out) + f'''

<div class="source-box">
<h3>Nguồn &amp; lưu ý</h3>
<ul>
{nguon}
</ul>
</div>

<div class="next-read">
  <div class="next-read-progress">Hành trình hiểu Nam&nbsp;Ban</div>
  <div class="next-read-done">Bạn vừa hiểu: <b>{nb(M["hdr"].split(": ", 1)[1])}</b></div>
{the}
</div>

'''

T = open("mua-nha-xay-san-nam-ban.html", encoding="utf-8").read()
OLD = "mua-nha-xay-san-nam-ban"
s = M["slug"]
a, z = T.index('<div class="art-body">'), T.index('<div class="share-row">')
T = T[:a] + ban + T[z:]


def sub(pat, rep, n=1):
    global T
    T, c = re.subn(pat, lambda m: rep, T, flags=re.S)
    assert c == n, (c, pat)


e = lambda x: html.escape(x, quote=True)
sub(r"<title>.*?</title>", f"<title>{e(M['h1'])} | Nam Ban Panorama</title>")
sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{e(M["meta"])}">')
sub(r'<meta name="keywords" content="[^"]*">', f'<meta name="keywords" content="{e(M["keyword"])}">')
sub(r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{e(M["h1"])}">')
sub(r'<meta property="og:description" content="[^"]*">', f'<meta property="og:description" content="{e(M["meta"])}">')
sub(r'<meta name="pm-audio" content="[^"]*">', f'<meta name="pm-audio" content="{"none" if M["audio"] == "none" else "/audio/" + s + ".mp3"}">')
sub(r'<span class="cur">Số \d+</span>', f'<span class="cur">Số {so}</span>')
sub(r'<span class="issue-date">.*?</time>', f'<span class="issue-date">{M["nhan"]}</span>')
sub(r"<h1>.*?</h1>", "<h1>" + giu(nb(html.escape(M["h1"], quote=False))).replace(": ", ":<br> ", 1) + "</h1>")
T = T.replace(OLD, s)
if ".art-body>ul{" not in T:  # danh sách trong thân bài: thụt vào và cách đoạn dưới
    T = T.replace("</style>", '.art-body>ul{margin:0 0 24px;padding-left:22px;}\n.art-body>ul li{margin-bottom:8px;}\n</style>', 1)
m = re.search(r'<script type="application/ld\+json">(.*?)</script>', T, re.S)
d = json.loads(m[1])
assert d["@type"] == "Article"
d.update(headline=M["h1"], name=M["h1"], description=M["meta"], datePublished=ngay, dateModified=ngay, image=f"{B}images/{s}.jpg", mainEntityOfPage=B + s)
d["about"] = [{"@type": "Thing", "name": x} for x in M["about"]]
d["mentions"] = [{"@type": "Thing", "name": x} for x in M["mentions"]]
d["citation"] = [re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", x[2:]) for x in src.strip().split("\n")]
T = T[:m.start(1)] + "\n" + json.dumps(d, ensure_ascii=False, indent=2) + "\n" + T[m.end(1):]
# các khối JSON-LD khác (breadcrumb) có tựa cũ
for x in re.findall(r'<script type="application/ld\+json">(.*?)</script>', T, re.S)[1:]:
    y = x.replace("Mua nhà xây sẵn ở Nam Ban: nhìn gì ngoài phần hoàn thiện?", M["h1"]).replace('"Số 07"', f'"Số {so}"')
    T = T.replace(x, y)
    json.loads(y)
CSS = open("dat-nen-hay-dat-vuon-nam-ban.html", encoding="utf-8").read()
c0 = CSS.index("/* bảng tra cứu"); CSS = CSS[c0:CSS.index("</style>", c0)]
CSS += (".fact-table thead th{padding:11px 12px 11px 0;white-space:normal}\n"
        ".fact-table.so{font-variant-numeric:tabular-nums}.fact-table.so th,.fact-table.so td{width:auto;white-space:normal;padding-right:12px}\n"
        "@media(max-width:520px){.fact-table.so{font-size:13.5px;line-height:1.5}.fact-table.so :is(th,td){padding-right:8px!important}}\n"
        ".source-box{margin-bottom:44px}\n.source-box ul{margin:0;padding-left:18px}\n"
        ".source-box li{margin:0 0 8px;font-size:14px;line-height:1.6;color:var(--muted)}\n")
k = T.rindex("</style>", 0, T.index("<body"))
T = T[:k] + CSS + T[k:]
assert "Mua nhà xây sẵn" not in T and "Số 07" not in T, "còn chữ của bài mẫu"
open(s + ".html", "w", encoding="utf-8").write(T)

# ảnh chia sẻ
im = Image.open(f"images/{M['og']}.webp").convert("RGB")
w, h = im.size
r = 1200 / 630
if w / h > r:
    nw = int(h * r); im = im.crop(((w - nw) // 2, 0, (w - nw) // 2 + nw, h))
else:
    nh = int(w / r); y = int((h - nh) * M.get("og_y", .6)); im = im.crop((0, y, w, y + nh))
im = im.resize((1200, 630), Image.LANCZOS)
g = Image.new("L", (1, 630))
for y in range(630):
    g.putpixel((0, y), int(255 * .28 * max(0, (y / 630 - .6) / .4)))
im = Image.composite(Image.new("RGB", im.size), im, g.resize(im.size))
im.save(f"images/{s}.jpg", quality=84, optimize=True, progressive=True)
print(s, len(T), "og", os.path.getsize(f"images/{s}.jpg") // 1024, "KB")
# ảnh cho thẻ ở trang /brief
Image.open(f"images/{M['slug']}.jpg").convert("RGB").resize((720, 378), Image.LANCZOS).save(f"images/the-{M['slug']}.webp", quality=74, method=6)
