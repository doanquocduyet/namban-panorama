# Chặn copy, nguồn chuẩn, quyết định đã chốt, trang chủ, audio

<!-- Tách nguyên văn từ CLAUDE.md ngày 17/12/2026 (Chú duyệt "Rút gọn CLAUDE.md"). Luật ở đây vẫn có hiệu lực như khi nằm trong CLAUDE.md; CLAUDE.md giữ bản tóm tắt + chỉ đường. -->


### CHẶN COPY — CHỪA MỘT CHÌA CHO CHÚ (9/9/2026)

Cuối `panorama-utils.js` có lớp chặn bôi đen chữ, kéo ảnh, chuột phải trên ảnh, Ctrl+S.
Cố ý — giữ ảnh Chú tự chụp và chữ Chú viết khỏi bị lấy nguyên. **Đừng gỡ.**

**Chìa của Chú: thêm `?copy=1` vào cuối bất kỳ địa chỉ nào** → tắt lớp chặn trên máy đó
và **nhớ luôn** (localStorage `pm-copy-ok`), lần sau vào thẳng vẫn copy được. Khoá lại
bằng `?copy=0`. Người khác không có chìa thì vẫn bị chặn nguyên.

Ba điều đã kiểm, đừng bàn lại:
- **Không hại SEO/AEO.** Google và AI đọc thẳng HTML nguồn, không chạy sự kiện `copy`;
  `user-select:none` không đụng tới crawler. Lớp này chỉ ngăn người dùng phổ thông.
- **Chừa sẵn phần liên hệ** (`EXEMPT`): footer, khối liên hệ cuối bài, `tel:`/`mailto:`/
  Zalo, mọi ô nhập. Khách vẫn copy được số mà gọi — không được chặn mấy chỗ này, chặn là
  tự cắt phễu.
- **Chuột phải trên CHỮ vẫn mở menu** (chỉ chặn trên ảnh) để người đọc còn dùng được
  chức năng dịch của trình duyệt. Đừng chặn luôn cho gọn.

Đã QA Playwright 8 nhánh: khách thường bị chặn cả chữ lẫn ảnh · `?copy=1` mở được cả hai ·
vào thẳng lần sau vẫn nhớ · `?copy=0` khoá lại · khách trên máy khác vẫn bị chặn.
`localStorage` lỗi (chế độ ẩn danh) thì **cứ chặn** — ngã về phía an toàn.

### NGUỒN CHUẨN KHI TÀI LIỆU LỆCH NHAU — ĐÃ TRẢ LỜI, ĐỪNG HỎI LẠI (Chú chốt 24/9/2026)

**CLAUDE.md trong repo là chuẩn cao nhất**, mới hơn mọi bản bàn giao, ghi chép cũ hay
hướng dẫn project dán ngoài (bản bàn giao 20/9 cũng cũ hơn file này). Tài liệu ngoài nói
khác CLAUDE.md thì theo CLAUDE.md, không cần hỏi Chú. Năm câu đã có người hỏi:

1. **Khoảng cách:** Nam Ban → Đà Lạt **khoảng 25km** (§2.7). Quét 24/9: "23km" còn 0 chỗ.
2. **Quy hoạch chung:** **7 khu vực phát triển**. "4 phân khu" còn 0 chỗ.
3. **Quy mô site:** đừng dùng con số trong tài liệu, **đếm thẳng repo**. Ngày 24/9: 194 file
   HTML, 178 trang tiếng Việt, 188 URL trong `sitemap.xml`. Danh sách 116 URL ngày 19/8 đã bỏ.
4. **Độ cao:** chuẩn viết là **"khoảng 800–1.000 m"** — gạch nối dài, **dấu chấm ngăn hàng
   nghìn**, như §2.7. KHÔNG phải "800–1000m" viết liền. Site đang có 5 cách viết của cùng số
   này (phổ biến nhất `800–1.000m`, 16 chỗ). Cùng một con số nên **không mở đợt dọn** (Luật 14);
   bài mới và câu nào đang sửa thì viết đúng chuẩn.
5. **CTA và liên hệ:** đọc đúng §2.1–2.2, hai tầng không mâu thuẫn:
   - **Cấm CTA bán ở mọi nơi**: "liên hệ ngay", "mua ngay", "đăng ký nhận giá", nút màu nóng.
   - **Được: một khối liên hệ trầm cuối bài**, CHỈ ở bài phân tích đất/mua bán/thị trường.
     Khối này **do `panorama-utils.js` tự chèn** theo danh sách slug `IN` (đầu file).
     **Không dán tay vào HTML.** Bài mới thuộc diện đó thì thêm slug vào `IN`, kèm một dòng
     ghi chú lý do như các đợt trước. Bài có khối thì footer bỏ SĐT.
   - Ghi chép cũ "Panorama không CTA, không SĐT" là bản trước khi có §2.2. Đã thay.
6. **Chữ "đầu tư": KHÔNG cấm.** Hub `/dau-tu` là một trong ba mục menu chính; 177/178 trang
   tiếng Việt có chữ này (phần lớn là menu). Người ta thật sự gõ "đầu tư đất Nam Ban", cấm là
   tự bỏ từ khóa (§0.6). **Cái cấm là giọng hô hào**, không phải chữ: "cơ hội đầu tư vàng",
   "đầu tư ngay", "sinh lời chắc chắn", "x2 x3", hứa giá tăng. Viết "đầu tư" theo nghĩa trung
   tính và đọc rủi ro kèm theo (§2.8 dám nói đừng mua) thì đúng nếp.
7. **Bài tin có hạn dùng (vd `/mua-lon-nam-ban`):** trước khi đề xuất sửa, kiểm `git log`
   xem đã lên `main` chưa. Bài đó **đã đăng 24/9/2026** với khung sống lâu sẵn (H1 và slug
   không có ngày, dòng ghi chú ngày đăng) và đã hẹn thêm dòng cập nhật — xem sổ chờ ở §5.

### QUYẾT ĐỊNH ĐÃ CHỐT — ĐỪNG BÀN LẠI (26/7/2026)

**0. CÂU CHỦ LỰC (chữ ký) = "Hiểu vùng đất trước khi hiểu giá đất"** (Chú chốt 28/7).
Dùng nhất quán làm tagline định vị (đã sẵn ở slogan trang chủ). Câu phụ *"Panorama không
có huy chương — chỉ có dấu chân trên từng lô đất"* Chú rất thích nhưng **chỉ đặt trong ô
giới thiệu/contact (vd trang Founder), KHÔNG dùng làm slogan.** **Hai biến thể câu ký đều
được — dùng linh hoạt (Chú chốt 29/7):** *"…trên từng lô đất"* (bám business đất) và *"…trên
từng nơi đã đi"* (trầm, rộng hơn — đang dùng ở khối founder trang Trao đổi). Chọn theo ngữ cảnh.

**1. CSS trùng lặp giữa 63 trang → ĐỂ YÊN, KHÔNG GOM.**
Mỗi trang tự chứa ~6,4KB CSS trong `<style>`, trong đó ~5,1KB trùng với trang khác.
Đã đo thật: máy chủ nén trước khi gửi nên mỗi trang chỉ còn **3,3KB**; gom lại chỉ đỡ
**1,4KB/trang ≈ 1 mili-giây trên 4G**. Không đáng đổi lấy rủi ro sửa 63 file.
→ Chỉ gom KHI NÀO làm lại thiết kế toàn site (lúc đó đằng nào cũng mở hết 63 file).
Hại duy nhất hiện tại là **công bảo trì**: đổi màu/font phải sửa 63 chỗ, dễ sót.

**2. `nav.css` → GIỮ, KHÔNG GỠ.** (đã suýt gỡ nhầm, kiểm mới biết)
Site có **HAI hệ thanh nav song song**:
- **Hệ A** — `<nav>` + `.navin` + `.navlinks` · **52 trang** · **CẦN `nav.css`**
  (nav.css cấp `.navin{max-width:1180px;padding:16px 40px}`, `.logo` màu, `.logo-intel`,
  `-webkit-backdrop-filter` cho Safari — CSS inline của trang KHÔNG có mấy thứ này)
- **Hệ B** — `<nav class="nav">` + `.nav-inner` + `.nav-links` · **14 trang** · **KHÔNG cần**
  (có CSS riêng đầy đủ trong `<style>`)
Gỡ `nav.css` = vỡ thanh nav 48 trang hệ A. Đây là nợ kỹ thuật (2 template), không phải lỗi.
Thêm bài mới: theo hệ A thì **nhớ nạp `nav.css`**.

### Trang chủ — khối "Mới cập nhật" + video nhẹ cho điện thoại (Chú gật 6/10/2026: "làm tất cả những gì tốt nhất")
- **Khối "04 · Mới cập nhật"** (sau mục 03, trước chân trang): 6 bài tiếng Việt đăng gần nhất theo `datePublished`, HTML
  tĩnh giữa marker `HOME-LATEST:START/END` — **đừng sửa tay**. Sinh bằng `tools/sync-home-latest.py` (bỏ hub, trang tin,
  Index, trang noindex); workflow `site-sync.yml` tự chạy khi có `.html` đổi trên `main`, chỉ commit khi danh sách đổi.
  Lý do: 24 URL Google chưa ghé đọc đều là bài mới có ít link vào; trang chủ là trang Google ghé nhiều nhất. Tiêu đề
  mục là `<h2 class="kicker">` (trang chủ trước đó 0 H2). Đo lại `docs/gsc-status.md` sau 2–3 tuần.
- **Video hero:** điện thoại ≤ 440px tải `video/hero-m.mp4` (~0,7 MB, cắt sẵn phần giữa), PC/máy tính bảng giữ `hero.mp4`
  (3 MB); video chỉ tải sau sự kiện `load`. Quy tắc 3 lần/phiên giữ nguyên. Cách làm lại bản nhẹ: `video/README.md`.

### Ghi chú ảnh trang chủ (Chú đã chốt — giữ nguyên)
- 5 khối dưới hero có class `.reveal` (scroll-reveal fade-up, có fallback).
- Nút chat nổi `.fab-contact` (glass 44px, viền forest, góc phải dưới).
- **3 ảnh nhịp kích cỡ khác nhau (Kinfolk)**: desktop **360/440/600px**, mobile
  **230/280/370px** — KHÔNG đổi chiều cao này.
- Ảnh đèo Tà Nung (`deo-ta-nung.jpg` 1600×900) **có chữ in sẵn góc dưới-trái**
  ("ĐƯỜNG VỀ NAM BAN — Qua đèo Tà Nung") → dùng `object-position:left bottom` để không cắt
  chữ khi `cover` crop ở cả 2 khổ.

### Nghe bài (audio) — `panorama-utils.js` tự chèn nút `#pm-audio` đầu mỗi bài
- Nút trầm (nút tròn forest + "Nghe bài" + ~phút + tốc độ 1×/1.25×/1.5×), chèn đầu
  `.art-body`/`article`; giọng + nhãn theo `<html lang>` (vi/en/fr/zh/ko/ja).
- **GIỌNG ĐÃ CHỐT (26/7/2026): dùng GIỌNG CÓ SẴN — `vi-VN-NamMinhNeural`** (Microsoft Neural,
  giọng nam Việt, MIỄN PHÍ) qua workflow `.github/workflows/generate-audio-free.yml` (edge-tts).
  **KHÔNG dùng giọng ElevenLabs cá nhân của Chú nữa.** Bài nào có `<meta name="pm-audio"
  content="/audio/<slug>.mp3">` thì player phát MP3 + bật MediaSession (điều khiển màn hình
  khoá → nghe khi lái xe). Bài chưa có MP3 → fallback giọng máy trình duyệt (Web Speech API).
- Tạo audio cho bài mới/còn thiếu = **chạy workflow `generate-audio-free.yml`** (nó tự sinh MP3
  NamMinh + tự chèn `<meta name="pm-audio">`). Không cần Chú thu âm tay.

---

### Trang chủ E1 · một nét đất nung (Chú duyệt 27/12/2026: "Làm e1", số và chữ 01–04 đậm hơn)
- Khối CSS "E1 · một nét đất nung" ở cuối `<style>` của `index.html` và `en/index.html`: chữ nghiêng slogan + gạch nhỏ màu `--clay-text`;
  số mục `.sechead .idx` đất nung, đậm 600, 18px, tên mục đậm 700, gạch mảnh 40px sau tên mục (≥700px); 4 thẻ hành trình viền trên
  1px `--clay-soft`, số 01–04 đất nung đậm 600; mũi tên danh sách đất nung. Không đổi bố cục, ảnh, video, cỡ chữ khác.
- Chú dặn: thay đổi ÍT, điểm nhấn ít mà sang — đã từ chối các bản đổi nhiều (khối nền đậm, dải số liệu to, ô số nền cam).
- **Đường rơi `.drop-line`** (trên quiz "Chúng tôi sẽ giúp bạn nhanh hơn"): màu cam nổi `#f26e22` kiểu "cam vũ trụ" theo ý Chú
  (ảnh điện thoại 27/12/2026). **Ngoại lệ duy nhất ngoài bảng màu, chỉ cho nét trang trí này** — không dùng `#f26e22` cho chữ
  (tương phản trên nền giấy chỉ khoảng 2,6).

### Cam sáng cho chữ nhấn — 29/12/2026 (Chú: "chữ Intelligence, Nam Ban Lâm Hà Lâm Đồng gần Đà Lạt, vùng đất, giá đất đổi thành màu cam sang trọng nổi bật")
- `.logo-intel` (nav.css, mọi trang có nav bài + inline của google-maps-khong-noi-ve-nam-ban): #b8460f, weight 500. /dat và /dau-tu ghi màu ngay trong thẻ (không dùng class), sửa riêng 29/12/2026.
- Trang chủ VI + EN: `.kicker.fu` (dòng đầu hero) #b8460f; `.slogan .s em` #c04a12 weight 400. Khối CSS ở cuối `<style>`, sau khối E1.
- Không dùng #f26e22 cho chữ: 2,54:1 trên giấy, không đạt cả ngưỡng chữ lớn 3:1. Hai tông trên là cam bão hoà nhất đạt 4,5.
- Dòng đầu hero nằm trên video: nền đo được cho khoảng 3,3:1 (trung vị), ngang màu đất nung cũ; có quầng sáng giấy sau chữ. Không tăng độ đậm (khổ ≤ 390 đã hai hàng từ trước).


## Bản đồ Nam Ban + khối bản đồ trang chủ (Chú duyệt 30/12/2026; bản nhẹ cùng ngày: "chủ yếu là ranh và độ cao, không cần siêu chi tiết, nhẹ, phone dễ dùng")
- Trang `/ban-do-nam-ban` (nhà của cụm "bản đồ Nam Ban", "bản đồ Nam Ban Lâm Hà", "ranh xã cũ Nam Ban"; KHÔNG quy hoạch, KHÔNG giá, KHÔNG ranh thửa) và `/en/nam-ban-map`.
- **Ảnh nhẹ là chính, 3D là phụ.** Mở trang chỉ có ảnh webp + SVG bấm được (`ban-do-3d.js`, `ban-do-3d.css`). 3D (`ban-do-3d-xoay.js`, `data/ban-do/`, three.js r170)
  chỉ tải khi bấm "Xoay 3D". Đừng cho 3D tự chạy lại, đừng thêm lớp mái nhà/đường nhỏ.
- Bốn lớp: Nối với Đà Lạt · Ranh xã cũ · Độ cao · Nắng (thêm 31/12/2026). Mở thẳng một lớp/vùng bằng đuôi `#ranh`, `#do-cao`, `#me-linh`, `#trung-tam`, `#dong-thanh`, `#gia-lam`.
- **Ranh xã cũ và tọa độ địa danh lấy theo bản đồ Villas** (Chú: "vị trí ở bản đồ Villas làm chuẩn, tôi tự làm chính xác"); chỉ lấy ranh + địa danh, KHÔNG lấy lô, giá, số lô.
  Ranh gốc là OpenStreetMap/Overture. Diện tích 43/20/34/20 km² đo theo ranh đó (tổng 117,6; thị trấn cũ khớp 20,47 của QĐ 1078), luôn ghi "khoảng".
- **Nam Hà** vẽ kèm từ 30/12/2026 (Chú: "thêm bản đồ Nam Hà vào chung", "không cần chi tiết như Nam Ban", "trang chủ không cần"): khối màu nhạt, đuôi `#nam-ha`, thẻ ngắn, luôn ghi là xã khác.
  Chỉ phần Nam Hà cũ (đo 23 km², khớp 2.345 ha lúc lập xã), chưa có ranh Phi Tô. KHÔNG cộng vào bốn vùng, không vào trang chủ.
- Độ cao từng vùng (Copernicus 30 m, làm tròn): Mê Linh 1.000–1.400, trung tâm 900–1.050, Đông Thanh 950–1.550, Gia Lâm 850–1.100 m. Số chung của Nam Ban vẫn là 800–1.000 m.
- Cao tốc Liên Khương – Prenn: nét mảnh màu trầm, chữ "đèo Prenn" nhỏ, không nổi bật (Chú dặn).
- Trang chủ (VI, EN): khối `section.vt` sau ô tìm kiếm, bấm vào sang trang bản đồ mở sẵn lớp ranh.
- Màu: nền đồi xanh nhạt ấm + Nam Ban xanh rừng (Chú bỏ xanh lá tươi). Màu trong hình bản đồ được ngoài palette; chữ và nút theo palette.
- Dòng "© OpenStreetMap, Overture, Copernicus" là điều kiện giấy phép dữ liệu, giữ chữ nhỏ, đừng gỡ.

### Băng Notes / Brief / Selection / Advisory trên trang chủ — BẤM ĐƯỢC (Chú duyệt 30/12/2026)
Notes → `/nam-ban` · Brief → `/brief` (chữ phụ "Bản tin chuyên đề", vì Brief không định kỳ) · Selection → `/dat#doc-lo` · Advisory → `/dau-tu`. Advisory KHÔNG dẫn về `/trao-doi`
(Chú: "góc nhìn độc lập sao lại để trao đổi"). Mục 03 "Panorama Selection" bên dưới giữ nguyên.

### Lớp "Nắng" của bản đồ (Chú duyệt demo và cho gắn 31/12/2026) — `/ban-do-nam-ban#nang`, `/en/nam-ban-map#nang`
- `ban-do-nang.js` + `ban-do-nang.css` chỉ tải khi bấm nút "Nắng" (hoặc mở bằng `#nang`); file JS tự dựng khung, dùng chung cho VI/EN (chữ ở hai bảng `VI`, `EN` đầu file). Mở trang bình thường không tải gì thêm.
- Vị trí mặt trời theo công thức NOAA; bóng quét trên lưới độ cao THẬT (hình phóng đồi 1,9 lần nhưng bóng tính trước khi phóng). Giờ nắng từng điểm tính bằng đường chân trời riêng; hai cách khớp 5.028/5.049 lần thử.
- Sáu chỗ có sẵn lấy tọa độ từ chấm địa danh của bản đồ. Bảng giờ trong thân bài chép từ chính công cụ này: đổi dữ liệu độ cao hay tọa độ thì tính lại bảng, FAQ, bản EN, llms.
- Luôn ghi: trời quang, theo địa hình, chưa tính mây, nhà, cây; làm tròn 5 phút. Không gắn giá, lô, không gọi chỗ nào "đẹp/xấu". `/demo-nang` đã gỡ, 301 về lớp này.
- **Địa danh trên bản đồ theo Villas (cập nhật 1/1/2027, Chú: "mới cập nhật thêm nhiều vị trí ở Nam Ban Villas"):** lấy từ các nút `data-moc` (data-la, data-lo) trên `nambanvillas.vn/ban-do-dat-nam-ban/`;
  đổi sang tọa độ bản đồ: x=(lon−108.3586)·108980, y=(lat−11.8479)·110620 (khớp đúng 21/21 mốc cũ có trên bản đồ Villas; Hồ Cam Ly Thượng và tam giác mạch không có bên đó, là điểm Panorama tự ghi). Thêm 7: thôn 1 Mê Linh, Chuồn Chuồn Coffee, đập Đạ Chomo (ngay ranh tây bắc Mê Linh, bên kia là Nam Hà),
  đường Ba Đình, cây xăng Dũng Luận, UP Base Camp (trại chó cũ), ngã 3 Ông Thống. KHÔNG lấy các khu biệt thự/dự án (An Sơn Villas, Gia Lâm Villas, Lâm Viên Villas, Thiên Vân Village, Colline, Ecohill…) và quán
  chỉ để quảng bá; không lấy lô, giá, số lô (`/api/ban-do/` là dữ liệu lô, không đụng).
