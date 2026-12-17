#!/usr/bin/env python3
"""Đồng bộ <lastmod> trong sitemap.xml theo dateModified mới nhất của từng trang.

Chỉ đẩy lastmod TIẾN lên (không lùi), để không giành với bộ sinh Index hay các bot khác.
In ra các URL vừa đổi (dùng để báo IndexNow). Không đụng changefreq, priority.
"""
import json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SM = os.path.join(ROOT, "sitemap.xml")
BASE = "https://nambanpanorama.com"


def page_file(path):
    p = path.strip("/")
    if not p:
        return "index.html"
    f = p + ".html"
    if os.path.exists(os.path.join(ROOT, f)):
        return f
    f = p + "/index.html"
    return f if os.path.exists(os.path.join(ROOT, f)) else None


def date_modified(fp):
    h = open(os.path.join(ROOT, fp), encoding="utf-8").read()
    ds = re.findall(r'"dateModified"\s*:\s*"(\d{4}-\d{2}-\d{2})', h)
    return max(ds) if ds else None


s = open(SM, encoding="utf-8").read()
changed = []


def fix(m):
    loc, lm = m.group(2), m.group(3)
    fp = page_file(loc[len(BASE):]) if loc.startswith(BASE) else None
    dm = date_modified(fp) if fp else None
    if dm and dm > lm[:10]:
        changed.append(loc)
        return m.group(1) + dm + m.group(4)
    return m.group(0)


PAT = re.compile(r'(<url>\s*<loc>([^<]+)</loc>(?:(?!</url>).)*?<lastmod>)([^<]+)(</lastmod>)', re.S)
n = len(PAT.findall(s))
s2 = PAT.sub(fix, s)
if s2 != s:
    open(SM, "w", encoding="utf-8").write(s2)
print("\n".join(changed))
print(f"sitemap: {n} URL có lastmod, {len(changed)} tiến theo dateModified", file=sys.stderr)
