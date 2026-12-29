#!/usr/bin/env python3
"""Mục lục T4 "Trong bài này" (Chú duyệt thử 29/12/2026 trên 2 bài).
Chạy: python3 tools/add-toc.py <slug> [<slug> ...]
- Gắn id cho mọi <h2> con trực tiếp của .art-body (giữ id có sẵn), id ASCII không dấu, không trùng.
- Viết khối <details class="pm-toc"> ngay trước <h2> đầu tiên của .art-body; chạy lại thì thay khối cũ (không nhân đôi).
- Số mục khớp số CSS đếm trên H2 (FAQ = "Hỏi"); phút đọc mỗi mục = số chữ / 220, tối thiểu 1.
- Không đổi lời đọc audio: <li> có link bị Grab trong gen_audio_edge bỏ qua, <summary> không được đọc.
Phần dải "mục đang đọc", bảng trượt và mục lục bên lề do panorama-utils.js dựng khi trang có .pm-toc."""
import re, sys, html, unicodedata

def slug(s):
    s = unicodedata.normalize('NFD', s.replace('đ', 'd').replace('Đ', 'D'))
    s = ''.join(c for c in s if unicodedata.category(c) != 'Mn').lower()
    return re.sub(r'[^a-z0-9]+', '-', s).strip('-')[:60].rstrip('-')

def text(x):
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', x))).strip()

def run(sl):
    f = sl + '.html'
    t = open(f, encoding='utf-8').read()
    t = re.sub(r'\n?<details class="pm-toc">.*?</details>\n?', '\n', t, flags=re.S)
    i = t.index('<div class="art-body">') + len('<div class="art-body">')
    # hết .art-body: đếm div lồng nhau
    d, j = 1, i
    for m in re.finditer(r'<div\b|</div>', t[i:]):
        d += 1 if m.group(0) == '<div' else -1
        if d == 0: j = i + m.start(); break
    body = t[i:j]
    # chỉ h2 ở cấp con trực tiếp (độ sâu div = 0)
    hs, depth, pos = [], 0, 0
    for m in re.finditer(r'<div\b|</div>|<h2([^>]*)>(.*?)</h2>', body, re.S):
        g = m.group(0)
        if g.startswith('<div'): depth += 1
        elif g == '</div>': depth -= 1
        elif depth == 0: hs.append(m)
    if len(hs) < 2: print(sl, 'ít hơn 2 mục, bỏ'); return
    used, items, out, last, n = set(), [], [], 0, 0
    for k, m in enumerate(hs):
        attrs, inner = m.group(1), m.group(2)
        idm = re.search(r'\bid="([^"]+)"', attrs)
        hid = idm.group(1) if idm else slug(text(inner)) or f'muc-{k+1}'
        base, c = hid, 2
        while hid in used: hid = f'{base}-{c}'; c += 1
        used.add(hid)
        faq = 'faq-h' in attrs
        if not faq: n += 1
        nxt = hs[k + 1].start() if k + 1 < len(hs) else len(body)
        words = len(text(body[m.end():nxt]).split())
        items.append((hid, 'Hỏi' if faq else f'{n:02d}', inner.strip(), max(1, round(words / 220))))
        out.append(body[last:m.start()])
        out.append(m.group(0) if idm else f'<h2 id="{hid}"{attrs}>{inner}</h2>')
        last = m.end()
    out.append(body[last:])
    body = ''.join(out)
    tot = sum(x[3] for x in items)
    li = '\n'.join(f'  <li><a href="#{h}"><span class="tn">{nn}</span><span class="tt">{tt}</span><span class="tm">{mm}&nbsp;phút</span></a></li>' for h, nn, tt, mm in items)
    box = (f'<details class="pm-toc">\n  <summary><span class="pm-toc-k">Trong bài này</span>'
           f'<span class="pm-toc-c">{len(items)} mục · {tot} phút đọc</span><span class="pm-toc-chev" aria-hidden="true"></span></summary>\n'
           f'  <ol>\n{li}\n  </ol>\n</details>\n')
    first = re.search(r'<h2\b', body)
    # khối đặt trước H2 đầu tiên ở cấp con trực tiếp
    k0 = body.find(f'id="{items[0][0]}"'); k0 = body.rfind('<h2', 0, k0)
    body = body[:k0] + box + body[k0:]
    t = t[:i] + body + t[j:]
    open(f, 'w', encoding='utf-8').write(t)
    print(sl, len(items), 'mục', tot, 'phút')

for s in sys.argv[1:]: run(s)
