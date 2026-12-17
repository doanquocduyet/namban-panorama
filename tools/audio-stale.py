#!/usr/bin/env python3
"""Liệt kê bài tiếng Việt có MP3 mà lời đọc đã đổi so với lúc sinh MP3 (Luật 21b).

So narration() của bản hiện tại với narration() của chính file HTML tại commit sinh ra MP3
(git log -1 -- audio/<slug>.mp3). Lệch → in slug. Chỉ thêm/đổi ảnh, đổi ngày cập nhật thì
lời đọc không đổi nên không in. Dùng trong audio-auto.yml (cần checkout fetch-depth: 0).

  python3 tools/audio-stale.py            → in các slug cách nhau dấu phẩy (rỗng nếu không có)
  python3 tools/audio-stale.py -v         → thêm lý do từng bài ra stderr
"""
import glob, importlib.util, os, re, subprocess, sys, tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
spec = importlib.util.spec_from_file_location("g", os.path.join(ROOT, "scripts", "gen_audio_edge.py"))
g = importlib.util.module_from_spec(spec)
spec.loader.exec_module(g)
verbose = "-v" in sys.argv


def git(*a):
    return subprocess.run(["git", *a], capture_output=True, text=True).stdout


def narr_at(rev, path):
    src = git("show", f"{rev}:{path}")
    if not src:
        return None
    with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False, encoding="utf-8") as f:
        f.write(src)
        tmp = f.name
    try:
        return g.narration(tmp)
    finally:
        os.unlink(tmp)


out = []
for fp in sorted(glob.glob("*.html")):
    if fp.startswith("_"):
        continue
    h = open(fp, encoding="utf-8").read()
    m = re.search(r'<meta name="pm-audio" content="/audio/([^"]+)\.mp3">', h)
    if not m or not re.search(r'<html[^>]*lang="vi', h):
        continue
    slug = m.group(1)
    mp3 = f"audio/{slug}.mp3"
    if not os.path.exists(mp3):
        continue  # bài thiếu MP3: audio-auto đã lo ở bước trước
    rev = git("log", "-1", "--format=%H", "--", mp3).strip()
    if not rev:
        continue
    old = narr_at(rev, fp)
    if old is None:
        continue
    if old != g.narration(fp):
        out.append(slug)
        if verbose:
            print(f"lệch: {slug} (MP3 tại {rev[:7]})", file=sys.stderr)
print(",".join(out))
