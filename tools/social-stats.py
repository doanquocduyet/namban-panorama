#!/usr/bin/env python3
"""Đo chiến dịch mạng xã hội mỗi tuần (Chú giao 10/12/2026, chiến dịch 60 ngày).

Đọc số công khai của Trang Facebook, Instagram, Threads (người theo dõi; lượt cảm xúc, bình luận, chia sẻ từng bài;
lượt tiếp cận nếu token có quyền đọc insights) rồi ghi `docs/social-stats.md`. Chỉ đọc, không đăng, không sửa gì.
Chạy trên GitHub (workflow social-stats.yml) — phiên Claude không gọi được graph.facebook.com.
Quyền nào token chưa có thì ghi "chưa đọc được" thay vì dừng.
"""
import datetime
import json
import os
import urllib.error
import urllib.parse
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GRAPH = "https://graph.facebook.com/v21.0"
THREADS = "https://graph.threads.net/v1.0"
VN = datetime.timezone(datetime.timedelta(hours=7))


def get(base, path, params, token):
    url = base + path + "?" + urllib.parse.urlencode(dict(params, access_token=token))
    with urllib.request.urlopen(url, timeout=60) as r:
        return json.loads(r.read().decode())


def safe(fn, *a):
    try:
        return fn(*a), None
    except urllib.error.HTTPError as e:
        return None, "%s %s" % (e.code, e.read().decode(errors="replace")[:160])
    except Exception as e:  # noqa
        return None, str(e)[:160]


def vn(ts):
    try:
        return datetime.datetime.fromisoformat(ts.replace("+0000", "+00:00").replace("Z", "+00:00")) \
            .astimezone(VN).strftime("%d/%m %H:%M")
    except Exception:
        return ts or ""


def short(t, n=60):
    t = " ".join((t or "").split())
    return (t[:n] + "…") if len(t) > n else t


def facebook(tok, out):
    me, err = safe(get, GRAPH, "/me", {"fields": "id,name,followers_count,fan_count"}, tok)
    if not me:
        out.append("Facebook: chưa đọc được (%s)\n" % err)
        return
    out.append("## Facebook — %s\n\nNgười theo dõi: **%s** · lượt thích Trang: %s\n"
               % (me.get("name"), me.get("followers_count", "?"), me.get("fan_count", "?")))
    fields = ("id,created_time,message,permalink_url,shares,"
              "reactions.summary(total_count).limit(0),comments.summary(total_count).limit(0)")
    d, err = safe(get, GRAPH, "/%s/posts" % me["id"], {"fields": fields, "limit": 40}, tok)
    if not d:
        out.append("Bài: chưa đọc được (%s)\n" % err)
        return
    out.append("| Ngày | Bài | Cảm xúc | Bình luận | Chia sẻ | Tiếp cận |\n|---|---|---|---|---|---|")
    for p in d.get("data", []):
        ins, _ = safe(get, GRAPH, "/%s/insights" % p["id"], {"metric": "post_impressions_unique"}, tok)
        reach = "—"
        if ins and ins.get("data"):
            reach = ins["data"][0]["values"][0]["value"]
        out.append("| %s | [%s](%s) | %s | %s | %s | %s |" % (
            vn(p.get("created_time")), short(p.get("message")).replace("|", "/"), p.get("permalink_url", ""),
            p.get("reactions", {}).get("summary", {}).get("total_count", 0),
            p.get("comments", {}).get("summary", {}).get("total_count", 0),
            (p.get("shares") or {}).get("count", 0), reach))
    out.append("")


def instagram(tok, out):
    me, err = safe(get, GRAPH, "/me", {"fields": "id,instagram_business_account"}, tok)
    acc = (me or {}).get("instagram_business_account")
    if not acc:
        out.append("Instagram: chưa đọc được (%s)\n" % (err or "Trang chưa gắn Instagram"))
        return
    ig, err = safe(get, GRAPH, "/%s" % acc["id"], {"fields": "username,followers_count,media_count"}, tok)
    if not ig:
        out.append("Instagram: chưa đọc được (%s)\n" % err)
        return
    out.append("## Instagram — @%s\n\nNgười theo dõi: **%s** · số bài: %s\n"
               % (ig.get("username"), ig.get("followers_count", "?"), ig.get("media_count", "?")))
    d, err = safe(get, GRAPH, "/%s/media" % acc["id"],
                  {"fields": "id,timestamp,caption,media_type,like_count,comments_count,permalink", "limit": 40}, tok)
    if not d:
        out.append("Bài: chưa đọc được (%s)\n" % err)
        return
    out.append("| Ngày | Loại | Bài | Thích | Bình luận | Tiếp cận |\n|---|---|---|---|---|---|")
    for p in d.get("data", []):
        ins, _ = safe(get, GRAPH, "/%s/insights" % p["id"], {"metric": "reach"}, tok)
        reach = ins["data"][0]["values"][0]["value"] if ins and ins.get("data") else "—"
        out.append("| %s | %s | [%s](%s) | %s | %s | %s |" % (
            vn(p.get("timestamp")), p.get("media_type", ""), short(p.get("caption")).replace("|", "/"),
            p.get("permalink", ""), p.get("like_count", 0), p.get("comments_count", 0), reach))
    out.append("")


def threads(tok, out):
    me, err = safe(get, THREADS, "/me", {"fields": "id,username"}, tok)
    if not me:
        out.append("Threads: chưa đọc được (%s)\n" % err)
        return
    out.append("## Threads — @%s\n" % me.get("username"))
    d, err = safe(get, THREADS, "/me/threads", {"fields": "id,timestamp,text,permalink", "limit": 40}, tok)
    if not d:
        out.append("Bài: chưa đọc được (%s)\n" % err)
        return
    out.append("| Ngày | Bài | Lượt xem | Thích | Trả lời | Đăng lại |\n|---|---|---|---|---|---|")
    for p in d.get("data", []):
        ins, _ = safe(get, THREADS, "/%s/insights" % p["id"], {"metric": "views,likes,replies,reposts"}, tok)
        m = {x["name"]: x["values"][0]["value"] for x in (ins or {}).get("data", []) if x.get("values")}
        out.append("| %s | [%s](%s) | %s | %s | %s | %s |" % (
            vn(p.get("timestamp")), short(p.get("text")).replace("|", "/"), p.get("permalink", ""),
            m.get("views", "—"), m.get("likes", "—"), m.get("replies", "—"), m.get("reposts", "—")))
    out.append("")


def main():
    fbt = os.environ.get("FB_PAGE_TOKEN", "").strip()
    tht = os.environ.get("THREADS_TOKEN", "").strip()
    now = datetime.datetime.now(VN)
    out = ["# Số đo mạng xã hội — Nam Ban Panorama\n",
           "Tự sinh mỗi tuần bởi `tools/social-stats.py` (workflow social-stats.yml), đọc lúc %s giờ VN. "
           "Chỉ là số công khai của ba kênh; dấu — là token chưa có quyền đọc chỉ số đó.\n"
           % now.strftime("%H:%M %d/%m/%Y")]
    if fbt:
        facebook(fbt, out)
        instagram(fbt, out)
    else:
        out.append("Chưa có FB_PAGE_TOKEN.\n")
    if tht:
        threads(tht, out)
    path = os.path.join(ROOT, "docs", "social-stats.md")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write("\n".join(out) + "\n")
    print("\n".join(out))


if __name__ == "__main__":
    main()
