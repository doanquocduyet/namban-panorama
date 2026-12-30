#!/usr/bin/env python3
"""Sổ dấu vân nội dung: SHA-256 của mọi trang, ảnh, dữ liệu, bản đồ tại một ngày + ngày đăng ghi trên trang.
Ra docs/bang-chung/<YYYY-MM>.txt. Luật dùng: docs/claude/chong-chep.md"""
import glob, hashlib, os, re, subprocess, sys, datetime
os.chdir(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
ky = sys.argv[1] if len(sys.argv) > 1 else datetime.date.today().strftime('%Y-%m')
fs = [f for p in ('*.html', 'en/*.html', 'images/*', 'data/ban-do/*', 'data/index/monthly.*', 'data/*.json', '*.js', '*.css')
      for f in glob.glob(p) if os.path.isfile(f)]
head = subprocess.run(['git', 'rev-parse', 'HEAD'], capture_output=True, text=True).stdout.strip()
d = ['# Sổ dấu vân nội dung Nam Ban Panorama — nambanpanorama.com', f'# Kỳ {ky} · bản mã nguồn {head}',
     '# SHA-256 | ngày đăng ghi trên trang | file']
for f in sorted(set(fs)):
    b = open(f, 'rb').read(); ngay = '-'
    if f.endswith('.html'):
        m = re.search(rb'"datePublished"\s*:\s*"([\d-]{10})', b); ngay = m[1].decode() if m else '-'
    d.append(f'{hashlib.sha256(b).hexdigest()} {ngay} {f}')
out = f'docs/bang-chung/{ky}.txt'
os.makedirs('docs/bang-chung', exist_ok=True)
open(out, 'w', encoding='utf-8').write('\n'.join(d) + '\n')
print(out, len(d) - 3, 'file')
