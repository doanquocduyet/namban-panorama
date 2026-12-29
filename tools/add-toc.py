#!/usr/bin/env python3
"""Mục lục "Trong bài này" — bản C (Chú chốt 29/12/2026: "Làm c cho tất cả").
Chạy: python3 tools/add-toc.py --all        (mọi bài có .art-body và từ MIN_MUC mục H2 trở lên)
      python3 tools/add-toc.py <slug> ...   (từng bài; slug có thể kèm thư mục, vd en/living-in-nam-ban)
Idempotent: chạy lại thì viết lại khối cũ (khớp lại tên mục, phút đọc) — site-sync.yml chạy --all sau mỗi lần push.
- Gắn id ASCII không dấu cho mọi <h2> con trực tiếp của .art-body (giữ id có sẵn), không trùng.
- Viết <nav class="pm-toc"> làm phần tử ĐẦU của .art-body (nút "Nghe bài" do JS chèn lên trên nó → thứ tự: Nghe bài, mục lục, Trả lời nhanh).
- Số mục khớp số CSS đếm trên H2 (FAQ = "Hỏi"); phút đọc mỗi mục = số chữ / 220 (EN 230), tối thiểu 1.
- KHÔNG dùng <p>/<h*> trong khối (bộ soạn lời đọc chỉ lấy h1–h3, p, li, blockquote; li có link bị bỏ) → giọng đọc không đổi.
  llms-full-refresh bỏ thẻ <nav>, gen-chat-index tách theo H2 nên khối này (đứng trước H2 đầu) không lọt vào kho.
JS (panorama-utils.js) thu gọn còn 3 mục + nút "Xem đủ N mục", dựng dải mục đang đọc, bảng trượt, mục lục bên lề."""
import re, sys, html, glob, os, unicodedata

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MIN_MUC = 4
L = {'vi': ('Trong bài này', 'mục', 'phút đọc', 'phút', 'Xem đủ {n} mục', 'Hỏi', 220),
     'en': ('In this article', 'sections', 'min read', 'min', 'See all {n} sections', 'FAQ', 230)}
OPEN = '<div class="art-body">'

def slug(s):
    s = unicodedata.normalize('NFD', s.replace('đ', 'd').replace('Đ', 'D'))
    s = ''.join(c for c in s if unicodedata.category(c) != 'Mn').lower()
    return re.sub(r'[^a-z0-9]+', '-', s).strip('-')[:60].rstrip('-')

def text(x):
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', x))).strip()

def run(path, quiet=False):
    t0 = open(path, encoding='utf-8').read()
    if OPEN not in t0: return None
    lang = (re.search(r'<html[^>]*\blang="([a-z]{2})', t0) or [None, 'vi'])[1]
    if lang not in L: return None
    K, U, R, M1, MORE, FAQ, WPM = L[lang]
    t = re.sub(r'\n?<details class="pm-toc">.*?</details>\n?', '\n', t0, flags=re.S)
    t = re.sub(r'\n?<nav class="pm-toc"[^>]*>.*?</nav>\n?', '\n', t, flags=re.S)
    i = t.index(OPEN) + len(OPEN)
    d, j = 1, len(t)
    for m in re.finditer(r'<div\b|</div>', t[i:]):
        d += 1 if m.group(0) == '<div' else -1
        if d == 0: j = i + m.start(); break
    body = t[i:j]
    hs, depth = [], 0
    for m in re.finditer(r'<div\b|</div>|<h2\b([^>]*)>(.*?)</h2>', body, re.S):
        g = m.group(0)
        if g.startswith('<div'): depth += 1
        elif g == '</div>': depth -= 1
        elif depth == 0: hs.append(m)
    if len(hs) < MIN_MUC:
        if '<div class="tl">' in body and lang == 'vi':
            return news(path, t0, t, i, j)
        if t != t0: open(path, 'w', encoding='utf-8').write(t)   # gỡ khối cũ nếu bài rút còn ít mục
        return None
    used = set(re.findall(r'\bid="([^"]+)"', t[:i] + t[j:]))
    items, out, last, n = [], [], 0, 0
    for k, m in enumerate(hs):
        attrs, inner = m.group(1), m.group(2)
        idm = re.search(r'\bid="([^"]+)"', attrs)
        hid = idm.group(1) if idm else (slug(text(inner)) or f'muc-{k+1}')
        if not idm:
            base, c = hid, 2
            while hid in used: hid = f'{base}-{c}'; c += 1
        used.add(hid)
        faq = 'faq-h' in attrs
        if not faq: n += 1
        nxt = hs[k + 1].start() if k + 1 < len(hs) else len(body)
        words = len(text(body[m.end():nxt]).split())
        tt = re.sub(r'<br\s*/?>', ' ', inner.strip())
        tt = re.sub(r'<(?!/?(em|i|b|strong)\b)[^>]+>', '', tt)
        items.append((hid, FAQ if faq else f'{n:02d}', tt, max(1, round(words / WPM))))
        out.append(body[last:m.start()])
        out.append(m.group(0) if idm else f'<h2 id="{hid}"{attrs}>{inner}</h2>')
        last = m.end()
    out.append(body[last:])
    body = ''.join(out)
    tot = sum(x[3] for x in items)
    li = '\n'.join(f'  <li><a href="#{h}"><span class="tn">{nn}</span><span class="tt">{tt}</span><span class="tm">{mm}&nbsp;{M1}</span></a></li>' for h, nn, tt, mm in items)
    box = (f'\n<nav class="pm-toc" aria-label="{K}">\n'
           f'  <div class="pm-toc-h"><span class="pm-toc-k">{K}</span><span class="pm-toc-c">{len(items)} {U} · {tot} {R}</span></div>\n'
           f'  <ol>\n{li}\n  </ol>\n'
           f'  <button type="button" class="pm-toc-more" hidden>{MORE.format(n=len(items))}</button>\n</nav>\n')
    body = box + body.lstrip('\n')
    t = t[:i] + body + t[j:]
    if t != t0:
        open(path, 'w', encoding='utf-8').write(t)
    return len(items), tot, t != t0

def news(path, t0, t, i, j):
    """Trang tin (/nam-ban-co-gi-moi, Chú hỏi 29/12/2026): không có H2 → mục lục theo THÁNG.
    Gắn id thang-M-YYYY vào tin đầu của mỗi tháng; mục lục đặt ngay trước dòng thời gian."""
    body = re.sub(r'(<div class="tl-item")\s+id="thang-[0-9]+-[0-9]+"', r'\1', t[i:j])
    groups, out, last = [], [], 0
    for m in re.finditer(r'<div class="tl-item"([^>]*)>\s*<div class="tl-date">(.*?)</div>', body, re.S):
        mm = re.search(r'(\d{1,2})/(20\d\d)\s*$', text(m.group(2)))
        if not mm: continue
        key = (int(mm.group(1)), mm.group(2))
        if groups and groups[-1][0] == key:
            groups[-1][1] += 1; continue
        hid = f'thang-{key[0]}-{key[1]}'
        if any(g[2] == hid for g in groups):      # tháng lặp lại không liền nhau → đếm vào nhóm cũ
            next(g for g in groups if g[2] == hid)[1] += 1; continue
        groups.append([key, 1, hid])
        out.append(body[last:m.start()]); out.append(f'<div class="tl-item" id="{hid}"' + body[m.start() + len('<div class="tl-item"'):m.end()])
        last = m.end()
    out.append(body[last:]); body = ''.join(out)
    if len(groups) < MIN_MUC:
        return None
    n = sum(g[1] for g in groups)
    li = '\n'.join(f'  <li><a href="#{h}"><span class="tn">{k+1:02d}</span><span class="tt">Tháng {key[0]}/{key[1]}</span><span class="tm">{c}&nbsp;tin</span></a></li>'
                   for k, (key, c, h) in enumerate(groups))
    box = ('<nav class="pm-toc" aria-label="Trong trang này" data-unit="tin">\n'
           f'  <div class="pm-toc-h"><span class="pm-toc-k">Trong trang này</span><span class="pm-toc-c">{n} tin · {len(groups)} tháng</span></div>\n'
           f'  <ol>\n{li}\n  </ol>\n'
           f'  <button type="button" class="pm-toc-more" hidden>Xem đủ {len(groups)} tháng</button>\n</nav>\n')
    k = body.index('<div class="upd">')
    body = body[:k] + box + body[k:]
    t = t[:i] + body + t[j:]
    if t != t0: open(path, 'w', encoding='utf-8').write(t)
    return len(groups), n, t != t0

def targets():
    fs = sorted(glob.glob(os.path.join(ROOT, '*.html')) + glob.glob(os.path.join(ROOT, 'en', '*.html')))
    return [f for f in fs if not os.path.basename(f).startswith('_') and 'demo' not in os.path.basename(f)]

if __name__ == '__main__':
    args = sys.argv[1:]
    paths = targets() if args == ['--all'] else [os.path.join(ROOT, a if a.endswith('.html') else a + '.html') for a in args]
    have = changed = 0
    for p in paths:
        r = run(p)
        if r:
            have += 1; changed += r[2]
            if args != ['--all']: print(os.path.relpath(p, ROOT), r[0], 'mục', r[1], 'phút')
    print(f'add-toc: {have} bài có mục lục, {changed} file đổi')
