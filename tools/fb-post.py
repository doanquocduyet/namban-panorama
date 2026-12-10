#!/usr/bin/env python3
"""Đăng bài Facebook từ hàng đợi `data/fb-queue.json`.

Chạy trên GitHub Actions, KHÔNG chạy từ phiên Claude — `graph.facebook.com`
bị chặn ở đó (đã thử: mã trả về 000). Runner của GitHub thì gọi được.

Cách chạy: mỗi lần chạy lấy **một** bài đến hạn, đăng **ảnh + caption** lên
Trang, rồi đăng link bài web vào **comment đầu tiên** (kỹ thuật ở
`docs/facebook-panorama.md` mục 1.2 — link ngoài đặt trong caption làm tụt
tiếp cận). Caption KHÔNG chứa link; link chỉ nằm ở comment.

Ảnh lấy theo thứ tự: trường `image` của bài trong hàng đợi → `og:image` đọc
thẳng từ `<slug>.html`. Nhờ vậy không phải khai ảnh cho từng bài — bài nào
cũng đã có og:image chuẩn 1200×630 (§3 CLAUDE.md). Không tìm ra ảnh thì
đăng chữ, không dừng.

Không có secret thì chạy khô (dry-run) và in ra bài sắp đăng. Nhờ vậy bật
workflow trước, cấp token sau, mà không có run nào đỏ.

CHỈ CẦN MỘT SECRET. Page Access Token đã tự gắn với đúng một Trang, nên
`GET /me` trả về chính Trang đó — không phải đi tìm Page ID dạng số. Script
tự hỏi, rồi **đối chiếu username trả về với `EXPECT_PAGE`**; lệch thì dừng,
không đăng. Đây là chốt chặn thật: token cấp nhầm Trang khác (Chú quản nhiều
Trang, bấm nhầm ở bước Get Page Access Token) sẽ bị bắt ngay, thay vì bài
Panorama rơi lên tường của một Trang khác rồi mới phát hiện.

Biến môi trường:
    FB_PAGE_TOKEN  — Page Access Token không hết hạn. BẮT BUỘC.
    FB_PAGE_ID     — tuỳ chọn, ép đăng vào một node cụ thể. Bỏ trống thì
                     script tự resolve từ token (đường đi thường dùng).
    FB_DRY_RUN     — đặt "1" để buộc chạy khô dù đã có token.
"""
import datetime
import json
import os
import re
import sys
import urllib.error
import urllib.parse
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import social_auto as auto  # noqa: E402  (nhịp 5 ngày + bộ tự chọn bài, 26/11/2026)

QUEUE = os.path.join(ROOT, "data", "fb-queue.json")
GRAPH = "https://graph.facebook.com/v21.0"
SITE = "https://nambanpanorama.com"

# Trang đích: facebook.com/nambanpanorama. Ghi cứng ở đây làm chốt chặn —
# token phải trỏ đúng Trang này thì mới đăng.
EXPECT_PAGE = "nambanpanorama"

# Trần caption từng nền tảng. Facebook 63.206 ký tự — bài dài nhất của site
# chưa tới 9.000 nên đăng nguyên bài thoải mái. Instagram 2.200, không bài
# nào lọt, nên Instagram luôn rơi về câu mồi (xem `caption_for`).
FB_LIMIT = 63000
IG_LIMIT = 2200
THREADS_LIMIT = 500

# Chuỗi cấm — cùng danh sách với §2.1 CLAUDE.md. Bài Facebook cũng là mặt
# publication, nên chặn ngay ở đây thay vì trông vào người soạn nhớ.
BANNED = [
    "liên hệ ngay", "mua ngay", "đăng ký nhận giá", "trả lời trong ngày",
    "không cần đăng ký", "inbox ngay", "chốt ngay", "giá tốt nhất",
    "cam kết lời", "nhanh tay", "kẻo lỡ",
]
# GỠ "chỉ còn" khỏi danh sách (22/9/2026). Nó KHÔNG phải CTA bán — tiếng Việt
# thường ngày dùng nó để đo khoảng cách và thời gian. Ca thật chặn nhầm:
# /duong-ha-bac-nam-ban "điểm cuối đường chỉ còn cách chừng 3km là tới tuyến
# Lâm Hà – Đà Lạt". Câu đo đường, không bán gì. Mấy cụm hối thúc thật
# ("nhanh tay", "kẻo lỡ") vẫn giữ.

# Dấu nháy site dùng, cả thẳng lẫn cong. Dùng để tách phần TRÍCH DẪN.
_QUOTES = [('"', '"'), ("\u201c", "\u201d"), ("\u00ab", "\u00bb")]


def _unquoted(text):
    """Bỏ mọi đoạn nằm trong ngoặc kép, trả phần còn lại.

    Lý do (Luật 17, ca thật 22/9/2026): nếp viết của site là TRÍCH lời rao
    rồi bác lại — /san-bay-lien-khuong-mo-lai có câu `Ai bảo "sân bay mở,
    đất sắp sốt, mua ngay đi" là đang bán cho bạn một câu chuyện`. Đó chính
    là §2.8 "dám nói đừng mua" đang chạy đúng. Grep thẳng thì bắt trúng cụm
    ĐANG BỊ PHÊ PHÁN và chặn luôn bài tử tế nhất.
    Nên: cụm cấm nằm TRONG ngoặc kép -> chỉ nhắc; nằm NGOÀI -> chặn thật.

    Hai kiểu nháy phải xử KHÁC nhau, đây là chỗ bản đầu sai (22/9/2026):
      - Nháy CONG mở/đóng khác ký tự -> quét theo cặp mở…đóng.
      - Nháy THẲNG mở/đóng CÙNG ký tự -> không phân biệt được mở với đóng,
        phải lấy **đoạn chẵn/lẻ xen kẽ**: cắt theo `"` thì mảnh lẻ là phần
        bên trong. Bản đầu đi tìm `"` đóng gần nhất nên ăn nhầm dấu MỞ của
        cụm sau, và câu ở /san-bay-lien-khuong-mo-lai vẫn bị chặn.
    """
    out = text
    # 1) nháy cong / nháy nhọn — mở và đóng khác nhau
    for op, cl in (("\u201c", "\u201d"), ("\u00ab", "\u00bb")):
        res, i = [], 0
        while True:
            k = out.find(op, i)
            if k < 0:
                res.append(out[i:]); break
            res.append(out[i:k])
            j = out.find(cl, k + 1)
            if j < 0:
                break                      # mở mà không đóng: bỏ phần đuôi
            i = j + 1
        out = " ".join(res)
    # 2) nháy thẳng — cùng ký tự, nên giữ các mảnh CHẴN (phần ngoài ngoặc)
    parts = out.split('"')
    out = " ".join(parts[::2])
    return out


def load():
    with open(QUEUE, encoding="utf-8") as fh:
        return json.load(fh)


def save(q):
    with open(QUEUE, "w", encoding="utf-8") as fh:
        json.dump(q, fh, ensure_ascii=False, indent=2)
        fh.write("\n")


def mark_posted(post, field, pid):
    """Ghi **phiếu** đánh dấu đã đăng, KHÔNG tự sửa hàng đợi trong repo.

    Sửa thẳng `fb-queue.json` ở đây là nguồn của lỗi im lặng 17/9/2026 —
    `actions/checkout` cầm ảnh chụp cũ nên hai nhánh trong cùng một run
    chọi nhau, rebase vỡ, bài đã đăng mà hàng đợi không ghi nhận. Xem
    `tools/apply-mark.py` để biết cả câu chuyện.

    Phiếu nhỏ, workflow dán nó lên bản `origin/main` mới nhất.
    """
    rec = {
        "slug": post.get("slug"),
        # Khoá riêng của MỤC hàng đợi (27/9/2026). Một trang có thể được đăng
        # nhiều lần — mỗi tin mới của /nam-ban-co-gi-moi, bản cập nhật của bài
        # sân bay. Khớp theo slug thì phiếu trúng mục CŨ đã đăng, mục mới không
        # bao giờ được đánh dấu → đăng lặp mỗi ngày. Mục không ghi `key` thì
        # khoá = slug, y như trước.
        "key": post.get("key") or post.get("slug"),
        "field": field,
        "id": pid,
        "at": datetime.datetime.now(datetime.timezone.utc).isoformat(),
    }
    # Mục tự chọn (tools/social_auto.py) chưa nằm trong hàng đợi: phiếu mang theo nguyên mục,
    # apply-mark.py chèn vào rồi mới ghi dấu.
    if post.get("auto"):
        rec["entry"] = {k: v for k, v in post.items() if not k.startswith(("posted", "fix_"))}
    path = os.path.join(ROOT, "data", ".pending-mark.json")
    with open(path, "w", encoding="utf-8") as fh:
        json.dump(rec, fh, ensure_ascii=False, indent=2)
        fh.write("\n")
    print("Đã ghi phiếu đánh dấu %r cho /%s." % (field, rec["slug"]))


def check(post, caption=None, comment=""):
    """Chặn bài phạm luật TRƯỚC khi gọi API. Đăng rồi mới phát hiện thì
    đã nằm trên tường Trang, sửa cũng còn dấu.

    Kiểm trên **caption thật sắp đăng**, không kiểm trên trường `message`.
    Từ 16/9/2026 caption có thể là nguyên bài bóc từ web, nên kiểm `message`
    là kiểm một chuỗi không ai đọc — đúng họ Luật 12 (file tồn tại không
    chứng minh nội dung đúng).
    """
    errs = []
    if caption is None:
        caption = post.get("message", "")
    text = (caption + " " + comment).lower()
    bare = _unquoted(text)
    for b in BANNED:
        if b in bare:
            errs.append("chuỗi cấm §2.1: %r" % b)
        elif b in text:
            print("  (bỏ qua %r — chỉ nằm trong ngoặc kép, là lời rao bị bài "
                  "phê phán chứ không phải lời của bài)" % b)
    if not caption.strip():
        errs.append("caption rỗng")
    # Chú chốt 16/9/2026: KHÔNG để link trong caption. Vừa là ý Chú, vừa
    # đúng mục 1.2 — link ngoài trong caption làm Facebook bóp tiếp cận.
    # Link chỉ nằm ở comment đầu tiên.
    if re.search(r"https?://|nambanpanorama\.com", caption):
        errs.append("caption có link — link phải để ở comment, không để trên bài")
    slug = post.get("slug")
    if slug and not os.path.exists(os.path.join(ROOT, slug + ".html")):
        errs.append("slug không tồn tại: /%s" % slug)
    return errs


def pick_image(post):
    """Tìm ảnh cho bài. Trả về (url tuyệt đối, đường dẫn tương đối) hoặc (None, lý do).

    Chú chốt 16/9/2026: đăng **bài + ảnh**, link để dưới comment. Ảnh không
    khai tay cho từng bài — mọi bài đã có `og:image` cắt chuẩn 1200×630, đó
    đúng là tấm dành cho mặt chia sẻ. Đọc thẳng từ HTML nên không phải nuôi
    thêm một danh sách dễ lệch.

    Kiểm file có thật trong repo trước khi đưa cho Facebook: Graph tải ảnh
    bằng cách tự đi lấy URL đó, đưa nhầm đường dẫn thì nó báo lỗi mơ hồ,
    khó dò hơn nhiều so với bắt ngay ở đây.
    """
    rel = (post.get("image") or "").strip()
    if not rel:
        slug = post.get("slug")
        if not slug:
            return None, "bài không có slug, cũng không khai ảnh"
        path = os.path.join(ROOT, slug + ".html")
        try:
            with open(path, encoding="utf-8") as fh:
                html = fh.read()
        except OSError as e:
            return None, "không đọc được %s.html (%s)" % (slug, e)
        m = re.search(
            r'<meta[^>]+property="og:image"[^>]+content="([^"]+)"', html)
        if not m:
            return None, "/%s không có thẻ og:image" % slug
        rel = m.group(1)

    rel = rel.replace(SITE, "")
    if not rel.startswith("/"):
        rel = "/" + rel
    local = os.path.join(ROOT, rel.lstrip("/"))
    if not os.path.exists(local):
        return None, "ảnh không có trong repo: %s" % rel
    return SITE + rel, rel


def pick_video(post):
    """Video dọc của mục chiến dịch (`video`: đường dẫn trong repo, vd /video/social/x.mp4). Trả url tuyệt đối hoặc None.
    Facebook từ 2025 đăng mọi video thành Reels; Instagram đăng dạng REELS; Threads dạng VIDEO."""
    rel = (post.get("video") or "").strip()
    if not rel:
        return None
    rel = "/" + rel.replace(SITE, "").lstrip("/")
    if not os.path.exists(os.path.join(ROOT, rel.lstrip("/"))):
        print("CẢNH BÁO: video không có trong repo: %s — đăng ảnh thay." % rel)
        return None
    return SITE + rel


def _grab_module():
    """Nạp `scripts/gen_audio_edge.py` làm module rời, không chạy phần main."""
    path = os.path.join(ROOT, "scripts", "gen_audio_edge.py")
    src = open(path, encoding="utf-8").read().split("\nif __name__")[0]
    g = {"__file__": path, "__name__": "gen_audio_edge"}
    exec(compile(src, path, "exec"), g)
    return g


def article_blocks(slug):
    """Bóc lời bài kèm **vai của từng khối** — h2, h3, p, li.

    Dùng lại nguyên bộ bóc của audio (`Grab` trong `gen_audio_edge.py`) thay
    vì viết bộ thứ hai: bộ đó đã chạy thật cho toàn bộ audio của site, đã
    biết bỏ `<figure>`, khối Nguồn, khối liên hệ, nút Nghe bài và mục "Đọc
    gì tiếp". Nuôi hai bộ bóc song song là nuôi hai cách hiểu "thân bài"
    khác nhau — đúng cái bẫy Luật 13b/13c.

    Chỉ kế thừa thêm một việc: nhớ lại thẻ của mỗi khối. Bản audio không cần
    biết đâu là tiêu đề vì giọng đọc tuần tự; bản Facebook thì cần, không
    thì mọi dòng bằng nhau và bài đọc ra như máy nhả chữ (Chú bắt 16/9/2026).
    """
    g = _grab_module()

    class Tagged(g["Grab"]):
        def __init__(self):
            super().__init__()
            self.tagged = []

        def handle_endtag(self, tag):
            cap, n = self.cap, len(self.parts)
            super().handle_endtag(tag)
            if cap and len(self.parts) > n:
                self.tagged.append((cap, self.parts[-1]))

    fp = os.path.join(ROOT, slug + ".html")
    raw = open(fp, encoding="utf-8").read()
    t = Tagged()
    t.feed(raw)
    blocks = t.tagged

    m = (re.search(r'<div class="art-header">.*?<h1>(.*?)</h1>', raw, re.S)
         or re.search(r"<h1>(.*?)</h1>", raw, re.S))
    h1 = ""
    if m:
        import html as _h
        h1 = " ".join(re.sub(r"<[^>]+>", "", _h.unescape(re.sub(r"<br\s*/?>", " ", m.group(1)))).split())
    if h1:
        blocks = [("h1", h1)] + [b for b in blocks if b[1] != h1]
    return blocks


# Vạch ngăn mục: ba gạch ngang đứng riêng một dòng — đúng lối vạch mảnh của
# trang (§2.3 "im lặng mà sang"). Facebook không có chữ đậm nên đây là cách
# tách mục mà không phải dùng emoji hay CHỮ HOA.
# Cố ý dùng em-dash chứ không dùng ký tự vạch dài lạ: em-dash có trong mọi
# bộ chữ, không sợ ra ô vuông trên máy Android đời cũ.
RULE = "———"


def article_text(slug):
    """Dựng lời bài thành một bài Facebook có nhịp, không phải một khối chữ.

    Bốn quy ước, rút từ chỗ Chú chê 16/9/2026 ("suông từ trên xuống"):
      • **Tựa** đứng riêng trên cùng.
      • **Mỗi mục H2** mở bằng một dòng vạch `⸻` rồi tới tên mục — mắt có
        chỗ nghỉ, biết bài đang sang phần khác.
      • **Câu hỏi FAQ (H3) dính liền câu trả lời** — cách nhau một lần xuống
        dòng thôi, còn giữa hai cặp mới là dòng trống. Hỏi và đáp đứng thành
        cặp thì đọc ra cặp; cách đều nhau thì đọc ra danh sách.
      • **Gạch đầu dòng** cho `<li>`, để danh sách ra danh sách.
    """
    out, i = [], 0
    blocks = article_blocks(slug)
    while i < len(blocks):
        tag, text = blocks[i]
        if tag == "h1":
            out.append(text)
        elif tag == "h2":
            out.append(RULE + "\n\n" + text)
        elif tag == "h3":
            # Gộp câu hỏi với câu trả lời ngay sau nó thành một khối.
            block = text
            while i + 1 < len(blocks) and blocks[i + 1][0] in ("p", "li"):
                nxt = blocks[i + 1][1]
                block += "\n" + ("· " + nxt if blocks[i + 1][0] == "li" else nxt)
                i += 1
            out.append(block)
        elif tag == "li":
            out.append("· " + text)
        else:
            out.append(text)
        i += 1
    return "\n\n".join(b for b in out if b.strip())


def caption_for(post, limit=None):
    """Caption cuối cùng cho một bài, kèm lý do đã chọn cái gì.

    Chú chốt 16/9/2026: đăng **100% nội dung như bài trên web**. Nên mặc
    định là nguyên bài; `"full": false` trong hàng đợi thì quay về câu mồi
    viết tay ở trường `message`.

    `limit` dành cho Instagram (2.200 ký tự). Bài đủ luôn dài hơn, nên khi
    vượt trần thì lùi về câu mồi thay vì cắt ngang giữa câu — cắt ngang là
    đăng một bài cụt, tệ hơn hẳn một câu mồi viết tử tế.
    """
    hook = post.get("message", "").strip()
    if not post.get("full", True) or not post.get("slug"):
        return hook, "câu mồi viết tay"
    try:
        body = article_text(post["slug"])
    except Exception as e:
        return hook, "không bóc được lời bài (%s) — dùng câu mồi" % e
    if not body.strip():
        return hook, "bóc ra rỗng — dùng câu mồi"
    # Hashtag chỉ nằm ở câu mồi viết tay, thân bài web không có. Đăng nguyên
    # bài mà bỏ luôn hashtag là mất một đường người ta tìm ra bài — nên nhặt
    # lại dòng hashtag cuối câu mồi, đắp xuống chân bài.
    tags = [ln.strip() for ln in hook.splitlines()
            if ln.strip().startswith("#")]
    tail = post.get("tail", "").strip()
    for extra in (tail, " ".join(tags)):
        if extra and extra not in body:
            body = body + "\n\n" + extra
    if limit and len(body) > limit:
        return hook, ("nguyên bài %d ký tự, quá trần %d — dùng câu mồi"
                      % (len(body), limit))
    return body, "nguyên bài, %d ký tự" % len(body)


def api(path, params, token):
    data = urllib.parse.urlencode(dict(params, access_token=token)).encode()
    req = urllib.request.Request(GRAPH + path, data=data, method="POST")
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.loads(r.read().decode())


def get(path, params, token):
    qs = urllib.parse.urlencode(dict(params, access_token=token))
    with urllib.request.urlopen(GRAPH + path + "?" + qs, timeout=60) as r:
        return json.loads(r.read().decode())


def token_info(token):
    """In hạn dùng của token ngay đầu log.

    Câu Chú hỏi 16/9/2026: "làm sao biết mã vĩnh viễn hay có hạn 2–3 tháng".
    Không ai nhớ đi kiểm Debugger định kỳ, nên script tự kiểm mỗi lần chạy.
    `expires_at = 0` nghĩa là không hết hạn — đó là thứ cần thấy.
    Token người dùng dài hạn sống 60 ngày; lấy nhầm một bậc là đúng hai
    tháng sau hệ thống chết mà không ai biết.
    """
    try:
        d = get("/debug_token", {"input_token": token}, token).get("data", {})
    except Exception as e:                      # không chặn việc đăng
        print("Không kiểm được hạn token (%s) — vẫn đăng tiếp." % e)
        return
    exp = d.get("expires_at", -1)
    typ = d.get("type", "?")
    if exp == 0:
        han = "KHÔNG HẾT HẠN"
    elif exp and exp > 0:
        left = (datetime.datetime.fromtimestamp(exp, datetime.timezone.utc)
                - datetime.datetime.now(datetime.timezone.utc)).days
        han = ("CÒN %d NGÀY (hết hạn %s) — token này sẽ chết, xem "
               "docs/facebook-panorama.md mục 0-A bước 3"
               % (left, datetime.date.fromtimestamp(exp).isoformat()))
    else:
        han = "không rõ"
    print("Token: loại %s · %s" % (typ, han))
    if typ != "PAGE":
        print("CẢNH BÁO: token KHÔNG phải loại PAGE. Token người dùng không "
              "đăng được lên Trang — lấy lại theo mục 0-A bước 2.")


def resolve_page(token):
    """Hỏi token nó thuộc Trang nào, rồi đối chiếu với EXPECT_PAGE.

    Trả về (page_id, mô tả) nếu đúng Trang; ném RuntimeError nếu lệch.
    Không dùng `username` để đăng — Facebook cho Trang đổi username, còn id
    dạng số thì không đổi.
    """
    me = get("/me", {"fields": "id,name,username"}, token)
    uname = (me.get("username") or "").lower()
    if uname and uname != EXPECT_PAGE:
        raise RuntimeError(
            "Token trỏ tới Trang %r (%s), không phải %r. Không đăng."
            % (me.get("name"), uname, EXPECT_PAGE))
    if not uname:
        # Trang chưa đặt username thì không đối chiếu được — báo rõ để
        # người bấm nút tự nhìn tên, đừng lặng lẽ đăng bừa.
        print("CẢNH BÁO: Trang chưa có username. Tên Trang theo token: %r"
              % me.get("name"))
    return me["id"], "%s (%s)" % (me.get("name"), uname or "chưa có username")


# Chú chốt 22/9/2026: ƯU TIÊN đăng bài CẬP NHẬT THÔNG TIN và bài VỀ NAM BAN
# trước. Trước đó bộ chọn lấy `due[0]` — tức thuần thứ tự trong file, ai nạp
# trước đi trước. Giờ xếp theo `priority` rồi mới tới `date`:
#   0 = SỰ KIỆN / TIN MỚI trong tuần (Chú chốt 27/9/2026): mỗi mục mới của
#       /nam-ban-co-gi-moi, bài sự kiện (Trung thu…), mưa lũ, sân bay… Đăng
#       trước mọi thứ vì tin mau cũ. Trang đã đăng rồi mà có tin mới → thêm
#       MỤC MỚI có `key` riêng (vd "san-bay-lien-khuong-mo-lai#2026-09-singapore"),
#       `full: false`, câu mồi `message` + bản Threads `threads` viết tay.
#   1 = tin cập nhật (hạ tầng, buổi làm việc, tiến độ, mốc có ngày tháng)
#   2 = bài nền về Nam Ban (vùng đất, dữ kiện, đời sống)
#   5 = còn lại (đất, mua bán, thao tác) — mặc định khi mục không ghi
# Mục cũ không có trường này vẫn chạy được, nó rơi về 5.
def by_priority(p):
    return (p.get("priority", 5), p.get("date", "9999"))


def main():
    page = os.environ.get("FB_PAGE_ID", "").strip()
    token = os.environ.get("FB_PAGE_TOKEN", "").strip()
    dry = os.environ.get("FB_DRY_RUN") == "1" or not token

    queue = load()
    # Nhịp 5 ngày một bài + tự chọn bài khi hàng đợi viết tay đã hết (Chú chốt 26/11/2026) —
    # luật đầy đủ ở đầu tools/social_auto.py. Bấm chạy tay (SOCIAL_FORCE=1) thì bỏ qua nhịp.
    post, why = auto.pick(queue, "posted", force=os.environ.get("SOCIAL_FORCE") == "1",
                          ok=lambda p: not check(p, p.get("message", "") + "\n" + p.get("threads", ""),
                                                 p.get("comment", "")))
    print("Hôm nay (giờ VN) %s · %s" % (auto.today_vn(), why))
    if not post:
        return 0
    print("Chọn: /%s (ưu tiên %s, hẹn %s, khoá %s)"
          % (post.get("slug"), post.get("priority", 5), post.get("date"), post.get("key")))
    if post.get("auto"):
        print("Mục tự chọn — phiếu đánh dấu mang theo mục này để chèn vào hàng đợi:")
        print(json.dumps(post, ensure_ascii=False, indent=1))

    link = "%s/%s" % (SITE, post["slug"]) if post.get("slug") else ""
    comment = post.get("comment", "").strip()
    if link and link not in comment:
        comment = (comment + "\n" + link).strip()

    caption, why = caption_for(post, limit=FB_LIMIT)
    print("Caption:", why)

    errs = check(post, caption, comment)
    if errs:
        print("DỪNG — bài %r không qua kiểm:" % post.get("slug"))
        for e in errs:
            print("   -", e)
        return 1

    img, note = pick_image(post)
    vid = pick_video(post)

    if dry:
        print("=== CHẠY KHÔ — KHÔNG ĐĂNG GÌ ===")
        if token:
            print("(có token, nhưng ô \"Chạy khô\" đang để true)")
        else:
            print("(chưa có FB_PAGE_TOKEN)")
        print("Trang:", "facebook.com/" + EXPECT_PAGE)
        print("ngày :", post.get("date"))
        print("bài  :", link or "(không có link)")
        print("ảnh  :", img or "KHÔNG CÓ — sẽ đăng chữ (%s)" % note)
        print("video:", vid or "(không)")
        print("---- caption (%s) ----" % why)
        print(caption)
        print("---- comment 1 ----")
        print(comment)
        print("=== hết. Chưa đăng gì lên Facebook. ===")
        return 0

    token_info(token)

    if not page:
        page, who = resolve_page(token)
        print("Đăng lên Trang:", who, "· id", page)

    pid = None
    if vid:
        # Mục chiến dịch có video: đăng qua /videos (từ 2025 Facebook tự đăng thành Reels). Hỏng thì lùi về ảnh,
        # không để mất bài của ngày hôm đó.
        try:
            res = api("/%s/videos" % page, {"file_url": vid, "description": caption, "published": "true"}, token)
            pid = res.get("post_id") or res["id"]
            print("Đã đăng video:", pid, "·", vid)
        except urllib.error.HTTPError as e:
            print("CẢNH BÁO: đăng video lỗi %s: %s — đăng ảnh thay."
                  % (e.code, e.read().decode(errors="replace")[:300]))
    if pid:
        pass
    elif img:
        # /photos trả về `id` của ảnh và `post_id` của bài trên tường.
        # Comment phải gắn vào `post_id` thì mới nằm dưới bài.
        res = api("/%s/photos" % page,
                  {"url": img, "caption": caption, "published": "true"},
                  token)
        pid = res.get("post_id") or res["id"]
        print("Đã đăng ảnh + caption:", pid, "· ảnh", img)
    else:
        print("Không có ảnh (%s) — đăng chữ." % note)
        res = api("/%s/feed" % page, {"message": caption}, token)
        pid = res["id"]
        print("Đã đăng:", pid)

    if comment:
        c = api("/%s/comments" % pid, {"message": comment}, token)
        print("Đã đăng comment 1:", c["id"])

    mark_posted(post, "posted", pid)
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except RuntimeError as e:
        print("DỪNG —", e, file=sys.stderr)
        sys.exit(1)
    except urllib.error.HTTPError as e:
        body = e.read().decode(errors="replace")
        print("LỖI GRAPH API %s: %s" % (e.code, body), file=sys.stderr)
        sys.exit(1)
