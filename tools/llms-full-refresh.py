#!/usr/bin/env python3
"""Trích lại khối của một bài trong llms-full.txt theo HTML hiện tại (Luật 25).

  python3 tools/llms-full-refresh.py <slug> [<slug>…]
Chỉ thay khối của slug đã có; số khối và số dòng "URL:" không đổi, lệch thì dừng, không ghi.
Bài mới thì vẫn thêm khối bằng tay như cũ.
"""
import html, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
F = os.path.join(ROOT, "llms-full.txt")
BASE = "https://nambanpanorama.com/"
SEP = "\n\n---\n\n"


def text(x):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", x)).replace("\xa0", " ")).strip()


def block(slug):
    t = open(os.path.join(ROOT, slug + ".html"), encoding="utf-8").read()
    h1 = text(re.search(r"<h1[^>]*>(.*?)</h1>", t, re.S).group(1))
    desc = html.unescape(re.search(r'name="description" content="([^"]*)"', t).group(1))
    m = re.search(r'<div class="art-body">|<article', t)
    b = re.split(r'<div class="share-row"|<div class="next-read|<section class="next|<footer', t[m.end():])[0]
    b = re.sub(r"<(script|style|figure|svg|button|nav)\b.*?</\1>", "", b, flags=re.S)
    b = re.sub(r"</t[hd]>\s*<t[hd][^>]*>", " | ", b)
    b = re.sub(r"</(p|div|li|tr|h1|h2|h3|h4|blockquote|section|summary|table)>|<br\s*/?>", "\n", b)
    ls = [text(x) for x in b.split("\n")]
    body = "\n\n".join(x for x in ls if x)
    return f"## {h1}\n\nURL: {BASE}{slug}\n\nTóm tắt: {desc}\n\n{body}"


full = open(F, encoding="utf-8").read()
bl = full.split(SEP)
n0 = len(re.findall(r"^URL: ", full, re.M))
for s in sys.argv[1:]:
    i = [k for k, x in enumerate(bl) if re.search(rf"^URL: {re.escape(BASE + s)}\s*$", x, re.M)]
    if len(i) != 1 or len(re.findall(r"^URL: ", bl[i[0]], re.M)) != 1:
        sys.exit(f"DỪNG: {s} có {len(i)} khối hoặc khối có hơn một URL")
    tail = re.search(r"\n*$", bl[i[0]]).group(0)
    bl[i[0]] = block(s) + tail
new = SEP.join(bl)
if len(re.findall(r"^URL: ", new, re.M)) != n0 or SEP + SEP.strip("\n") in new:
    sys.exit("DỪNG: số URL đổi hoặc có khối rỗng")
open(F, "w", encoding="utf-8").write(new)
print(f"OK: trích lại {len(sys.argv) - 1} khối · {n0} URL giữ nguyên")
