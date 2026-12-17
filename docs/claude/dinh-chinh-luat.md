# Đính chính luật 7.1–7.7 (bản gốc §7)

<!-- Tách nguyên văn từ CLAUDE.md ngày 17/12/2026 (Chú duyệt "Rút gọn CLAUDE.md"). Luật ở đây vẫn có hiệu lực như khi nằm trong CLAUDE.md; CLAUDE.md giữ bản tóm tắt + chỉ đường. -->


## 7. ĐÍNH CHÍNH LUẬT — 6 điểm đã kiểm chứng (26/8/2026)

Báo cáo rà soát 8/2026 nêu 6 luật quá tuyệt đối. Kiểm thật trên repo cho thấy nếu áp máy móc
sẽ **phá nội dung đang đúng**. Đây là bản đã sửa — dùng bản này, không dùng bản cũ.

### 7.1 "phía Tây" — TÁCH LÀM HAI, đừng gộp

- **Hướng địa lý:** Nam Ban nằm **phía tây Đà Lạt** — ĐÚNG, giữ nguyên. Đã kiểm **20 ca**
  trong repo, tất cả đều đúng nghĩa la bàn.
- **Vùng quy hoạch tỉnh:** tên hành chính là **"Vùng trung tâm phía Bắc"** — đây là danh từ
  riêng trong văn bản quy hoạch, KHÔNG phải hướng la bàn.
- ⚠️ Hai thứ này KHÁC NHAU. Sửa "phía tây" thành "phía Bắc" hàng loạt = **gây lỗi địa lý toàn
  site**. Chỉ đụng khi câu đang nói về *tên vùng quy hoạch*, không đụng khi nói *hướng đi*.

### 7.2 "EN → EN only" — CÓ NGOẠI LỆ: bộ chuyển ngữ

Luật gốc: bài `lang="en"` chỉ link tới trang `lang="en"` (tiền tố `/en/` không phải điều kiện).
**Ngoại lệ bắt buộc giữ:** `.l10n` (bộ chuyển ngữ), `<link rel="alternate" hreflang>`, và
`canonical`. Mấy cái này BẮT BUỘC trỏ sang ngôn ngữ khác — đó là chức năng của nó.
Gỡ đi = **vỡ cụm hreflang**, mất tín hiệu đa ngữ với Google. Khi đếm "link ra ngoài ngôn ngữ",
**loại trừ `.l10n` + `hreflang` + `canonical`** rồi mới đếm.

### 7.3 FAQ trùng — "1 ngoại lệ" là SAI, thật ra **1 + 3**

- **1 ngoại lệ có chủ đích:** *"Nam Ban cách Đà Lạt bao xa"* ở `/duong-di-nam-ban` và
  `/nam-ban-la-gi` — cố ý, giữ.
- **3 cặp hub↔spoke với `/hoi-nhanh`:** hợp lệ. `/hoi-nhanh` là hub hỏi-đáp, trùng câu với bài
  chuyên sâu là ĐÚNG mô hình hub↔spoke, không phải lỗi.
- → Tổng **4 nhóm trùng, cả 4 đều hợp lệ**. Đừng gỡ.
- **Nhóm thứ 5 phát hiện 9/9/2026 — ĐÃ XỬ, KHÔNG phải ngoại lệ:** *"Xã Nam Ban Lâm Hà
  rộng bao nhiêu, bao nhiêu dân?"* từng nằm ở cả `/nam-ban-la-gi` và `/xa-nam-ban-lam-ha`.
  Không dính `/hoi-nhanh`, không phải intent khác nhau — chỉ là hai bài cùng giữ một câu
  vì chưa ai rà. **Đã gỡ khỏi FAQPage của pillar `/nam-ban-la-gi`** (thân bài vẫn nói
  diện tích, dân số — chỉ bỏ khỏi schema), giữ ở `/xa-nam-ban-lam-ha` theo §5 *"bài về
  cái đó là nhà"*. Rà bằng: quét mọi `FAQPage` trang `lang="vi"`, chuẩn hoá `\xa0` +
  bỏ dấu câu + lowercase rồi gom theo chuỗi. Lần quét 9/9: **951 câu, 946 chuỗi khác
  nhau, 5 nhóm trùng nguyên câu, 0 trùng trong cùng một bài.**

### 7.3b FAQ HIỂN THỊ NHIỀU HƠN FAQ TRONG SCHEMA — LÀ THIẾT KẾ, KHÔNG PHẢI LỖI (đóng sổ 9/9/2026)

Có phiếu báo `/ho-bai-cong-nam-ban` hiển thị FAQ *"Đường Hà Bắc ở Nam Ban là đường
nào?"* mà thiếu trong `FAQPage`. Nghe như lỗi. **Quét cả site thì ra 19 trang, 23 ca
cùng kiểu — và cả 23 ca đều CỐ Ý.**

Bằng chứng: với mỗi câu bị bỏ khỏi schema, **có một bài khác đang giữ đúng câu đó
trong schema của nó** — tức bài nhà. 18/23 khớp nguyên văn, 5 ca còn lại khớp biến
thể (*"Nam Ban trồng cây gì?"* ↔ `/dat-nam-ban-trong-cay-gi` giữ *"Đất Nam Ban trồng
được những cây gì?"*; *"Nam Ban ở đâu, cách Đà Lạt bao xa?"* ↔ `/nam-ban-la-gi` giữ
cả hai vế rời). **23/23 đều có nhà.** Một ca còn là ca §5 kill-list luật 2 chạy đúng:
*"Nacasoo Hill ở đâu?"* là cơ sở kinh doanh nên cố ý không vào schema.

**Vì sao nếp này đúng, và là nếp nên giữ:**
- Google **bắt buộc** nội dung `FAQPage` phải hiển thị được trên trang. Nên
  **hiển thị mà không có trong schema = hợp lệ**; **có trong schema mà không hiển
  thị = vi phạm chính sách**. Quét 9/9: chiều vi phạm đó **0 ca**. Không có lỗi nào.
- Câu hiển thị phục vụ **người đọc đang ở trang đó**. Bỏ nó khỏi schema để **chỉ bài
  nhà tranh rich result** cho truy vấn đó. Đúng §5 kill-list luật 1, đúng §7.3.
- Thêm câu vào schema = tự tay tạo trùng nguyên câu giữa hai bài — đúng thứ §7.3
  vừa dọn hôm 9/9.

**Luật:** phiếu nào báo "FAQ thiếu trong schema" thì **KHÔNG vá**. Hỏi trước: câu này
có bài nhà chưa? Có rồi thì schema bỏ nó ra là ĐÚNG. Chỉ xét thêm vào schema khi câu
đó **không có nhà ở đâu cả** — và kể cả lúc đó vẫn phải qua bộ lọc Luật 14.
Rà lại bằng: so `<h3>` trong khối FAQ hiển thị (cắt từ `<h2>Câu hỏi thường gặp</h2>`
tới `<div class="source-box">`, không tính `<h3>Nguồn &amp; lưu ý</h3>`) với
`mainEntity` của `FAQPage`. **Chiều duy nhất cần báo động là schema-có-mà-không-hiển-thị.**

### 7.3c FAQ/H1/H2 CÓ THẬT SỰ HIỆN KHÔNG — ĐÃ ĐO TOÀN SITE, 0 LỖI (24/9/2026)

Chú lo lỗi kiểu Villas (schema có FAQ mà trang không hiển thị / Google không đọc được).
Đã đo **172 trang vi, 1.037 câu FAQ, 1.273 H2** theo hai góc: (1) tắt JS, đọc mã gốc
như Googlebot; (2) bật JS, cuộn hết trang, đo `getBoundingClientRect` + `display/visibility/
opacity` cả chuỗi tổ tiên, ở 390 và 1440. **Kết quả: 0 câu FAQ chỉ nằm trong schema; 0 FAQ/
H1/H2 bị ẩn bằng CSS/JS; H1 mỗi trang đúng 1; 0 trang noindex.** Không có gì để vá.

Bốn kiểu **báo động giả** của bộ đo, gặp lại thì đừng tin số thô:
- `aria-hidden="true"` trên **SVG nút Chia sẻ** (138 trang) — chỉ ẩn icon với trình đọc màn
  hình, không ẩn chữ.
- `/hoi-nhanh` để câu hỏi trong `<div class="qa-q">`, đáp trong `<p class="qa-a">` (không
  h3) — bộ đo chỉ dò h3/strong nên báo "không có phần tử". Đã đo riêng: 50/50 hiện.
- **3 bài viết FAQ dạng `<p><strong>Hỏi</strong><br>Đáp</p>`** (`/dat-gan-da-lat`,
  `/nam-ban-co-gi`, `/san-bay-lien-khuong-mo-lai`): đáp nằm cùng `<p>` với hỏi, phần tử kế
  tiếp là `<br>` (cao 0) → bộ đo tưởng đáp bị ẩn. Hợp lệ, không sửa.
- Câu hỏi trùng với nhãn khối `.quick-answer` (`/chua-linh-an-nam-ban`, `/nuoc-o-nam-ban`):
  bộ đo khớp `<strong>` đầu bài trước, không phải `<h3>` FAQ thật ở dưới.

**`/trao-doi` — ĐÃ ĐỔI SANG "LÁ THƯ" (Chú chốt 4/10/2026, phương án 1, ảnh màu).** Bỏ hẳn form (dropdown, ô tên/SĐT, nút
Gửi, script Google Form) ở cả `/trao-doi` lẫn `/en/trao-doi`. Một bố cục chung PC + mobile nên H1 hiện ở mọi khổ (lỗi H1 ẩn
trên mobile của bản hai bố cục cũ đã hết). Thứ tự: nhãn "Trao đổi" → H1 "Kể cho *Panorama* nghe." → lá thư ngắn ("Gửi bạn,
người đang đọc về Nam Ban," + 2 đoạn) → ký tên ảnh tròn màu (`founder.webp`) + `<h2>` tên → lời mời chữ "Gửi thẳng một tin
qua Zalo →" (gạch chân mảnh, KHÔNG nút khối, KHÔNG icon) → "hoặc thư điện tử · SĐT" → dòng ba sự thật ("Hơn 190 trang ghi
chép · Giá đất đo mỗi tuần · Ảnh chụp tại chỗ" — số trang đếm từ `search-index.json`, đừng tăng khi chưa đếm lại) → ảnh
`doi-ca-phe-suong-nam-ban.webp` (đủ trần 2 bài cùng `/do-cao-nam-ban`; KHÔNG chú thích dưới ảnh — Chú gỡ 4/10) → câu ký → footer. Đừng dựng lại form hay khối
"Cứ nhắn" thứ hai.
**CỬA VÀO HAI CHIỀU (phiếu ô content, Chú duyệt 10/12/2026; mục tiêu 50 người thật biết và tin Chú, không phải lượt xem).**
(1) `/trao-doi`: dòng "Gửi thẳng một tin qua Zalo →" + "hoặc thư điện tử · SĐT" đã THAY bằng khối tin nhắn mẫu (giữa ký tên và dòng ba
sự thật, nền `#ece5d7` như khối Cộng đồng trang chủ): H2 "Một tin nhắn như thế này là đủ", 4 chip `aria-pressed` (Định lên sống · Có đất
· Làm nghề ở đây · Môi giới) đổi hai bong bóng trong khung điện thoại CSS, thanh trên khung chỉ ghi "Nam Ban Panorama" + ảnh `nam-ban-panorama-chat-avatar.webp` (Chú đổi 10/12, bỏ tên), nút "Chép năm dòng" (chép đúng 5 dòng "Tôi là: …"…; bị chặn
clipboard thì bôi đen bong bóng), "Mở Zalo", dòng nhỏ "Zalo 0978 758 788. Tôi chỉ giới thiệu khi cả hai bên đồng ý…". SĐT chỉ còn ở khối này
và chân trang; email ở chân trang. Bong bóng + dòng nhỏ có `.pm-selectable` (lớp chặn copy chừa ra). Khung chat giữ cao bằng cặp tin dài nhất
(JS `fit()`) để đổi chip không nhảy trang. Không form, không lưu gì. `/en/trao-doi` chưa đổi (phiếu chỉ áp `/` và `/trao-doi`).
(2) Trang chủ khối "Bắt đầu từ đây": công tắc hai nút (`.jn-sw`, mặc định "Tôi đang tìm hiểu Nam Ban"; ≤560px chữ ngắn "Đang tìm hiểu" /
"Đã có đất, có việc") lật giữa bộ ô cũ `#jnA` và bộ ô mới `#jnB` (Có đất ở đây · Làm nghề, làm ăn ở đây · Làm môi giới · Kể cho Panorama),
cùng thẻ `.jn-card` + "Gợi ý đọc" xổ trong thẻ; chữ link = H1 bài. Bo 18px (≤560: 16px), mobile luôn 2×2, các thẻ đóng cao bằng nhau
(min-height). KHÔNG thêm hàng thẻ thứ hai, không thêm lựa chọn vào quiz 2 câu, không sửa khối Cộng đồng, không có chữ "Villas".

### 7.4 Pillar — GIẢI MÂU THUẪN

Báo cáo có 2 câu chọi nhau: *"pillar phải là trang nhiều inbound nhất site"* vs *"internal link
không tối ưu theo quota"*. Thực tế: `/nam-ban-la-gi` xếp **47/121** với 6 inbound;
`/truoc-khi-xuong-tien` có 29. **Chốt:**

- **Luật "không tối ưu theo quota" THẮNG.** Không đi rải link để kéo pillar lên hạng 1 — đó
  đúng là hành vi Luật 14 cấm.
- Pillar được nhận diện bằng **vai trò nội dung** (trang trả lời câu gốc "Nam Ban là gì"), không
  bằng thứ hạng inbound.
- Chỉ thêm link tới pillar khi **câu đó thật sự cần dẫn người đọc sang** — tự nhiên trong mạch bài.
- Khi đếm inbound để tham khảo: **loại link nav/footer**, chỉ đếm link trong thân bài.

### 7.5 "huyện Lâm Hà" — ĐƯỢC DÙNG khi nói về ranh giới CŨ

35 ca trong repo, gần hết đều đúng: đang mô tả đơn vị hành chính **trước sáp nhập**. Viết lịch
sử mà cấm gọi tên cũ là sai. **Chỉ sửa** khi câu đang mô tả hiện trạng SAU sáp nhập mà vẫn ghi
"huyện Lâm Hà" như thể còn tồn tại.

### 7.6 "cây số vuông" / "ba vạn dân" — ĐƯỢC DÙNG trong văn xuôi

5 ca, đều cố ý — giọng publication, đọc mượt. **Luật đúng:** bảng dữ kiện / fact card / JSON-LD
/ `data/*.json` dùng **số chuẩn** (`117 km²`, `khoảng 33.000 người`); thân bài được phép dùng
lối nói trên. Hai chỗ không mâu thuẫn vì cùng một con số.

### 7.7 SỐ TRÒN vs SỐ LẺ — luật chung (Chú chốt 4/9/2026)

**Số làm tròn dùng trong văn kể. Số lẻ chỉ xuất hiện KÈM NGUỒN, trong bài tra cứu và trong
schema. Không đồng nhất hai loại.**

Rút ra từ hai ca thật cùng ngày:
- `117,53 km²` **giữ** ở `/ban-do-quy-hoach-nam-ban` vì trích thẳng văn bản quy hoạch, có nguồn
  kèm, và đó là bài tồn tại để truyền độ chính xác. Bài kể chuyện ghi `khoảng 117 km²`.
- `khoảng 33.035 người` **giữ** ở `/quy-hoach-chung-nam-ban` và các bản sao dữ liệu, vì nó luôn
  đứng cùng câu với `11.753,83 ha` — cặp số trích từ một hồ sơ. Làm tròn một nửa cặp là tự
  mâu thuẫn ngay trong câu.

**DÂN SỐ — số chuẩn cho văn kể là `khoảng 33.000 người`.** Trước 4/9/2026 site có **bảy cách
viết, bốn con số** (33.035 · 33.000 · 32.770 · 30.000), ai trích rời một câu là ra số khác nhau.
Đã quét dọn một lượt. **Số lịch sử KHÔNG đụng**: `4.100 nhân khẩu` và `2.345 ha` (xã Nam Hà lập
2002), `~11.000 nhân khẩu` và `2.089 ha` (thị trấn Nam Ban còn lại sau 2002) — đó là số của một
thời điểm khác, không phải cách làm tròn khác.

Khi thấy hai số lẻ khác nhau cho **cùng một đại lượng** (ví dụ 32.770 và 33.035 cùng là dân số
xã), đó là mâu thuẫn thật — gom về số tròn, đừng giữ cả hai.

---

**Ghi nhớ chung cho §7:** cả 6 điểm trên đều là ca *"checker báo lỗi nhưng nội dung đang đúng"*.
Đây chính là Luật 14 trong thực tế — **chứng minh cải thiện trước, sửa sau.**

---
