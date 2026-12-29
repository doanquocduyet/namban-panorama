#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Mục lục ảnh PA5 của 3 hub (/nam-ban, /dat, /dau-tu) — Chú duyệt 29/12/2026.

Chạy: python3 tools/add-hub-toc.py          (site-sync.yml tự chạy sau mỗi push)
      python3 tools/add-hub-toc.py --anh    (cắt lại ảnh nhỏ images/hub/ khi đổi ảnh)

Đọc các chương có sẵn trong hub (section.pick-sec / section.hgroup có id), đếm bài, viết lại khối giữa
<!-- HUB-TOC:START --> và <!-- HUB-TOC:END -->. Đừng sửa tay trong khối. Thêm chương mới thì thêm một dòng vào CFG,
không thì script dừng (thà báo lỗi còn hơn lên mục lục thiếu ảnh).
CSS ở cuối hub-system.css; phần chạy khi cuộn (nút trên điện thoại, hàng dính trên máy tính) ở hub-toc.js.
"""
import html, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# id chương: (ảnh gốc, vùng cắt x,y,w,h hoặc None = cắt giữa, alt, tên ngắn hoặc None, dòng phụ hoặc None = số bài)
CFG = {
 "nam-ban": ("Trong trang này", {
  "co-gi-moi": ("xe-lu-tham-nhua-duong-trung-tam-nam-ban", (0, 0, 768, 960), "Xe lu trên mặt đường nhựa mới thảm ở trung tâm Nam Ban", None, None),
  "chon-loc": ("mai-ngoi-nhin-doi-ca-phe", None, "Mái ngói một căn nhà ở Nam Ban nhìn ra đồi cà phê", None, None),
  "doi-song": ("nam-ban-thung-lung-ao-ho", None, "Thung lũng Nam Ban với ao hồ xen giữa ruộng vườn", None, None),
  "du-lich": ("flycam-thac-voi-trung-tam-nam-ban", None, "Thác Voi và trung tâm Nam Ban nhìn từ trên cao", None, None),
  "con-nguoi": ("lam-banh-cuon-nam-ban", None, "Người làm bánh cuốn trong gian bếp ở Nam Ban", None, None),
  "so-sanh": ("ho-xuan-huong-quang-truong-lam-vien-da-lat", None, "Hồ Xuân Hương và quảng trường Lâm Viên, Đà Lạt", None, None)}),
 "dat": ("Bạn đang ở đâu?", {
  "gia": ("flycam-lo-dat-do-duong-be-tong-moi", None, "Một lô đất đỏ bên đường bê tông mới, phía sau là vườn cà phê", "Giá đất", "Chưa biết giá"),
  "chon-khu": ("flycam-khu-dan-cu-doc-duong-giua-vuon", None, "Một xóm nhà dọc con đường đất, bao quanh là vườn cà phê", "Chọn khu", "Đang chọn khu"),
  "muc-dich": ("nha-go-do-trong-vuon-me-linh", None, "Căn nhà gỗ sơn đỏ trong vườn cây ở Mê Linh, Nam Ban", "Mua để làm gì", "Chưa rõ mục đích"),
  "doc-lo": ("flycam-thung-lung-vuon-ca-phe-duong-be-tong", None, "Khoảnh vườn bên đường bê tông dưới chân đồi, nhìn từ trên cao", "Đọc mảnh đất", "Đang xem một lô"),
  "phap-ly": ("ban-do-cao-do-thua-dat-nam-ban", (120, 40, 376, 470), "Bản đồ thửa đất và đường ở Nam Ban trên màn hình", "Pháp lý, đặt cọc", "Sắp đặt cọc"),
  "sau-khi-mua": ("nha-mai-chu-a-san-co-nam-ban", None, "Căn nhà mái chữ A có sân cỏ ở Nam Ban", "Mua xong", "Đã có đất"),
  "so-sanh": ("hai-che-doi-cau-dat", (382, 0, 368, 460), "Người hái chè trên đồi chè Cầu Đất, Đà Lạt", "So sánh", "Đang so sánh")}),
 "dau-tu": ("Đọc theo thứ tự", {
  "thesis": ("flycam-khu-phan-lo-duong-nhua-moi", None, "Khu đất chia nền có đường nhựa mới giữa vườn cà phê vùng Nam Ban", None, None),
  "quy-hoach": ("ban-do-quy-hoach-nam-ban-mau-tren-man-hinh", None, "Bản đồ quy hoạch Nam Ban với các mảng màu phân khu", None, None),
  "ha-tang": ("duong-nhua-moi-ranh-thoat-nuoc-nam-ban", None, "Đường nhựa mới thảm có rãnh thoát nước ở trung tâm Nam Ban", None, None),
  "gia-von": ("ca-phe-chin-vang-tren-cay-nam-ban", None, "Cành cà phê sai trái chín vàng ở Nam Ban", None, None),
  "thuong-vu": ("flycam-lo-dat-xe-trang-duong-dat", (0.78, 0, 0, 0), "Ô tô dừng bên đường đất trước một lô đất ở vùng Nam Ban", None, None)}),
}
W, H, Q = 400, 500, 74
S, E = "<!-- HUB-TOC:START (sinh bởi tools/add-hub-toc.py, đừng sửa tay) -->", "<!-- HUB-TOC:END -->"


def nb(t):
    return re.sub(r"Nam (Ban|Hà)", r"Nam&nbsp;\1", t)


def anh():
    from PIL import Image, ImageOps
    os.makedirs(os.path.join(ROOT, "images/hub"), exist_ok=True)
    for hub, (_, ch) in CFG.items():
        for cid, (src, box, *_r) in ch.items():
            im = Image.open(os.path.join(ROOT, "images", src + ".webp")).convert("RGB")
            if box and box[2]:
                x, y, w, h = box
                im = im.crop((x, y, x + w, y + h))
            # box[0] nhỏ hơn 1 = vị trí ngang của khung cắt (0 trái, 1 phải)
            c = (box[0], .5) if box and not box[2] else (.5, .5)
            im = ImageOps.fit(im, (W, H), Image.LANCZOS, centering=c)
            p = os.path.join(ROOT, "images/hub", f"{hub}-{cid}.webp")
            for q in range(Q, 50, -4):      # tấm nhiều chi tiết thì hạ dần cho tới dưới 40 KB
                im.save(p, "WEBP", quality=q, method=6)
                if os.path.getsize(p) <= 40960:
                    break
            print(os.path.relpath(p, ROOT), os.path.getsize(p) // 1024, "KB")


def toc(hub, t):
    ten, ch = CFG[hub]
    secs = []
    for m in re.finditer(r'<section class="(pick-sec|hgroup)"([^>]*)>(.*?)</section>', t, re.S):
        i = re.search(r'\bid="([^"]+)"', m.group(2))
        k = re.search(r'<(\w+) class="heye"[^>]*>(.*?)</\1>', m.group(3), re.S)
        if not i or i.group(1) not in ch:
            sys.exit(f"!! {hub}: chương {k and k.group(2)!r} chưa có trong CFG của add-hub-toc.py")
        name = re.sub(r"<[^>]+>", "", re.sub(r'<span class="gnum">.*?</span>', "", k.group(2))).strip()
        links = list(dict.fromkeys(re.findall(r'<a\b[^>]*\bhref="(/[^"#?]+)"', m.group(3))))
        secs.append((i.group(1), m.group(1), name, links))
    if [s[0] for s in secs] != list(ch):
        sys.exit(f"!! {hub}: thứ tự chương lệch CFG: {[s[0] for s in secs]}")
    allp, out, n = set(), [], 0
    for cid, kind, name, links in secs:
        _src, _b, alt, short, sub = ch[cid]
        if cid == "co-gi-moi":
            unit = f"{len([l for l in links if l != '/nam-ban-co-gi-moi'])} tin"
        else:
            unit = f"{len(links)} bài"
            allp.update(links)
        if kind == "hgroup":
            n += 1
        num = f"{n:02d}" if kind == "hgroup" else "—"
        s = f' data-s="{short}"' if short else ""
        name = nb(name)
        out.append(f'        <a href="#{cid}" data-u="{unit}"{s}><span class="ph"><img src="/images/hub/{hub}-{cid}.webp" width="{W}" height="{H}" alt="{html.escape(alt)}" loading="lazy" decoding="async"></span>'
                   f'<span class="n">{num}</span><span class="t">{name}</span><span class="c">{sub or unit}</span></a>')
    return (f'{S}\n    <div class="hub-toc" role="navigation" aria-label="Các phần trong trang">\n'
            f'      <p class="hub-toc-k"><b>{ten}</b><span>{len(secs)} phần · {len(allp)} bài</span></p>\n'
            f'      <div class="hub-toc-g" data-n="{len(secs)}">\n' + "\n".join(out) + f"\n      </div>\n    </div>\n    {E}")


def main():
    if "--anh" in sys.argv:
        return anh()
    for hub in CFG:
        p = os.path.join(ROOT, hub + ".html")
        t = open(p, encoding="utf-8").read()
        if t.count(S) != 1 or t.count(E) != 1:
            sys.exit(f"!! {hub}.html thiếu hoặc thừa marker HUB-TOC")
        a, b = t.index(S), t.index(E) + len(E)
        new = t[:a] + toc(hub, t) + t[b:]
        if new != t:
            open(p, "w", encoding="utf-8").write(new)
        print(hub, "đổi" if new != t else "giữ nguyên")


if __name__ == "__main__":
    main()
