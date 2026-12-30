#!/usr/bin/env python3
"""Dò trang chép bài Panorama. Luật dùng: docs/claude/chong-chep.md
  do.py chon [N] [--ky YYYY-MM]   in N câu riêng của mình (mỗi tháng một nhóm bài khác nhau) để đem tìm trên mạng
  do.py so <url> [slug]           tải trang nghi chép, đo % cụm 8 chữ trùng với bài mình (có hỏi robots.txt)
"""
import glob, hashlib, html, re, subprocess, sys, datetime, os
from urllib.parse import urlparse
from urllib.robotparser import RobotFileParser
GOC = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
UA = 'Mozilla/5.0 (compatible; kiem-tra-trung-noi-dung/1.0)'
BO = {'index', '404', 'trao-doi', 'search'}

def chu(t):
    t = re.sub(r'(?is)<(script|style|nav|footer|header|svg|noscript)\b.*?</\1>', ' ', t)
    t = re.sub(r'(?i)</(p|li|h\d|div|td|th|figcaption|blockquote)>|<br\s*/?>', '\n', t)
    t = html.unescape(re.sub(r'(?s)<[^>]+>', ' ', t)).replace('\xa0', ' ')
    return re.sub(r'[ \t]+', ' ', t)

def cum(t, n=8):
    w = re.findall(r'\w+', t.lower())
    return {' '.join(w[i:i+n]) for i in range(len(w)-n+1)}

def bai():
    for f in sorted(glob.glob(GOC + '/*.html')):
        s = os.path.basename(f)[:-5]
        t = open(f, encoding='utf-8').read()
        if s not in BO and 'noindex' not in t[:6000] and 'art-body' in t:
            yield s, t

def chon(n, ky):
    ds = []
    for s, t in bai():
        th = t[t.find('art-body'):]
        cau = []
        for p in re.findall(r'(?is)<p\b[^>]*>(.*?)</p>', th):
            for c in re.split(r'(?<=[.!?])\s+', chu(p).strip()):
                w = c.split()
                # câu kể, đủ dài để là của riêng, không phải câu dẫn nguồn hay số liệu nhà nước
                if 13 <= len(w) <= 24 and not re.search(r'http|Nguồn|Quyết định|Nghị|Luật|theo Báo|\d{3}', c):
                    cau.append(c)
        if cau:
            cau.sort(key=lambda c: hashlib.sha1((ky + c).encode()).hexdigest())
            ds.append((hashlib.sha1((ky + s).encode()).hexdigest(), s, cau[0]))
    for _, s, c in sorted(ds)[:n]:
        print(f'{s}\t{c}')

def so(url, slug=None):
    u = urlparse(url)
    tai = lambda x: subprocess.run(['curl', '-sL', '--proto', '=http,https', '-m', '30', '-A', UA, '--', x],
                                   capture_output=True).stdout.decode('utf-8', 'replace')
    r = RobotFileParser(); r.parse(tai(f'{u.scheme}://{u.netloc}/robots.txt').splitlines())
    if not r.can_fetch(UA, url):
        sys.exit('robots.txt không cho đọc trang này → mở bằng tay')
    ho = cum(chu(tai(url)))
    if len(ho) < 80:
        sys.exit(f'Trang chỉ có {len(ho)} cụm chữ (trống, bị chặn hoặc dựng bằng JS) → KHÔNG kết luận được')
    kq = []
    for s, t in bai():
        if slug and s != slug: continue
        ta = cum(chu(t[t.find('art-body'):])); g = ta & ho
        if g: kq.append((len(g)/len(ta), len(g), s, sorted(g)[:3]))
    kq.sort(reverse=True)
    print(f'{url}: {len(ho)} cụm')
    for p, n, s, v in kq[:3]: print(f'  /{s}: {p:.0%} bài mình có trên trang đó ({n} cụm). Ví dụ: {v}')
    if not kq: print('  không trùng cụm nào')

if __name__ == '__main__':
    a = sys.argv[1:]
    if a[:1] == ['chon']:
        ky = a[a.index('--ky')+1] if '--ky' in a else datetime.date.today().strftime('%Y-%m')
        chon(int(a[1]) if len(a) > 1 and a[1].isdigit() else 10, ky)
    elif a[:1] == ['so'] and len(a) > 1: so(*a[1:3])
    else: print(__doc__)
