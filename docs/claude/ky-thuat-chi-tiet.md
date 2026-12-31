# Luật kỹ thuật đầy đủ (bản gốc §3, phần bullet đầu)

<!-- Tách nguyên văn từ CLAUDE.md ngày 17/12/2026 (Chú duyệt "Rút gọn CLAUDE.md"). Luật ở đây vẫn có hiệu lực như khi nằm trong CLAUDE.md; CLAUDE.md giữ bản tóm tắt + chỉ đường. -->


## 3. LUẬT KỸ THUẬT (bắt buộc mỗi lần sửa)

- Sửa bằng **`str_replace`/Edit exact từng đoạn**. TUYỆT ĐỐI KHÔNG regex DOTALL xóa cả
  block (đã từng gây vỡ layout). Đọc chuỗi thật → thay chuỗi thật.
- **H2 CÓ `&nbsp;` (ghi 25/9/2026):** 66 H2 (đợt 97 câu, 9/2026) dùng &nbsp; nối tên riêng.
  Mọi phiếu str_replace trên H2 phải chạy khô với cả bản có &nbsp;; mọi grep/đếm phải chuẩn
  hóa &nbsp; về khoảng trắng trước khi so. *(Đếm toàn site 25/9: **418 H2 trên 82 trang vi**
  có `&nbsp;`, không riêng 66 câu của đợt đó — nên luật áp cho MỌI H2, xem thêm Luật 13d.)*
- **Verify trước khi push**: (1) CSS braces cân `{`=`}` trong `<style>`; (2)
  `<div>/<section>/<nav>/<footer>/<script>` mở=đóng; (3) mọi JSON-LD `JSON.parse()` được.
- **QA THẬT bằng Playwright trên CẢ HAI khổ 1440px + 390px** (và kiểm 1920px không tràn):
  tràn ngang (`scrollWidth > innerWidth`), tỷ lệ/kích thước ảnh, số dòng chữ, contrast.
- Không tràn ngang ở 1440/1920/390. Trang dùng `html{overflow-x:clip}` + ẩn `.mobile-menu`
  trên PC (`@media(min-width:901px)`) — **giữ nguyên cơ chế, đừng chồng `overflow-x:hidden`**.
- Hamburger nằm **NGOÀI** `.navlinks`. Menu mobile là panel `#mobileMenu` + `#menuOverlay`,
  mở bằng `toggleMenu()`.
- **WCAG ≥ 4.5.** Số/giá KHÔNG để màu clay/gold trên nền trắng (fail contrast). Chữ trắng
  trên ảnh phải có overlay đủ tối.
- **VỠ DÒNG CHỮ PHẢI ĐẸP — KHÔNG "RỚT CHỮ" (Chú nhắc SUỐT — bổ sung 29/7, phần UX/UI hay bị bỏ sót).**
  Mọi câu — nhất là **câu dẫn (standfirst), câu ký/khẩu hiệu, tiêu đề, caption, tên/dòng mô tả** —
  phải ngắt dòng ĐẸP: **không để 1–2 chữ rơi lẻ xuống dòng cuối** (widow/orphan), **không cắt giữa
  cụm từ** (vd "Những gì" treo cuối dòng). 3 tầng xử lý: (1) câu ký/khẩu hiệu **2 vế → chủ động
  `<br>` đúng chỗ ngắt ý** (vd `Panorama không có huy chương.<br>Chỉ có dấu chân trên từng nơi đã đi.`);
  (2) thêm **`text-wrap:balance`** cho tiêu đề/câu ngắn, **`text-wrap:pretty`** cho thân bài; (3)
  **`&nbsp;`** giữa 2 chữ cuối để chữ chót không rớt lẻ. **BẮT BUỘC ngó lại chữ đã wrap trên CẢ
  1440 lẫn 390 (Playwright screenshot) trước khi đăng** — chữ vỡ dòng đẹp là một phần của "im lặng
  mà sang", đừng để câu hay bị hình thức làm hỏng.
  **KHÔNG có luật "đoạn tối đa N dòng ở 360px" (gỡ 31/8/2026).** Từng có phiếu đặt trần
  "tối đa 3 dòng" — đo thật thì KHÔNG bài nào trên site đạt, kể cả bài trụ (`/truoc-khi-xuong-tien`
  đoạn dài nhất **19 dòng**; bài mới nhất 8 dòng, tức đã gọn hơn nhiều). Giữ trần đó = phải bẻ
  văn Chú thành câu cụt, trái mục 4 §0. Thước đo đúng chỉ là: **chữ vỡ dòng đẹp, không rớt lẻ
  1–2 chữ ở CẢ 1440 lẫn 360**. Đừng tự đặt lại trần số dòng, cũng đừng nhận phiếu có trần đó.
- **Animation phải có fallback**: khối `.reveal` ẩn tự hiện sau 2.5s nếu observer lỗi; hiện
  luôn nếu không JS (chỉ ẩn khi `<html class="js">`). Không để nội dung biến mất.
- **Ảnh chỉ dùng file trong `/images/`.** KHÔNG URL ảnh ngoài. Ảnh mới optimize <300KB
  (~quality 85), đặt vào `/images/`. File nặng/rác/0-tham-chiếu → xóa.
- **CHỌN LỌC ẢNH — KHÔNG NHỒI (Chú chốt 30/7, "ko phải web tạp nham").** Chú đưa cả kho ảnh
  là để **CHỌN**, không phải nhét hết. Kho hình là **dữ liệu dùng dần cho nhiều bài sau** — cứ để dành.
  Mỗi bài chỉ gắn **1–2 ảnh thật sự TÔN bài** (đúng nội dung đoạn đó), đặt cách nhau bằng chữ; **cấm
  2 ảnh cùng loại dính sát nhau** (vd 2 quán café kề nhau → nát bài). Ảnh Chú up **không xóa tấm nào**
  (mỗi tấm có ý — kể cả đồ ăn/đồ uống = sinh hoạt thường nhật, để dành bài đời sống), chỉ **nén lại**
  cho web. Thà ít mà tinh (quiet luxury) còn hơn nhiều mà rối. Không chắc ảnh có tôn bài không → để dành.
- **ẢNH TRÊN PANORAMA MẶC ĐỊNH LÀ CHÚ CHỤP (Chú chốt 24/9/2026)** — kể cả ảnh flycam, ảnh
  camera nhà (EZVIZ). **Không cần ghi chú người chụp, không cần ghi bản quyền** — không thêm
  dòng "ảnh: …" vào caption, không thêm `creator`/`creditText`/`copyrightNotice` vào schema
  bài mới (schema giữ `"image": "<og url>"` như nếp bài thường). Đừng hỏi lại bản quyền. Cái
  vẫn phải hỏi là **chụp ở đâu** khi nhìn ảnh không xác định được (Luật 19); tự chụp ≠ biết vị trí.
  Ảnh chụp màn hình chat/mạng xã hội có tên người khác → không đưa lên web, dù Chú chụp.
  Up ảnh thẳng vào gốc repo là **lên web công khai ngay** (không có `.vercelignore`) — em
  nén rồi chuyển vào `/images/`, gỡ file gốc khỏi gốc repo.
- **TRẦN DÙNG LẠI: MỘT TẤM TỐI ĐA 2 BÀI (Chú chốt 13/9/2026).** Chú ở Nam Ban, kho ảnh gốc
  còn nhiều — không có lý do gì để một tấm đi khắp site. Trần này tính trên **bài gốc tiếng
  Việt**, tách riêng hai vai: ảnh **hiển thị** trong thân bài đếm riêng, ảnh **og** đếm riêng.
  **KHÔNG tính bản dịch** (`en/ fr/ zh/ ko/ ja/`) — bản dịch của cùng một bài BẮT BUỘC dùng
  cùng ảnh, đếm gộp vào là báo động giả (đếm thô ra 22 tấm vượt trần, lọc đúng còn 10 + 4).
  Rà bằng `data/images-manifest.json`, lọc `used_in` bỏ tiền tố ngoại ngữ, tách vai
  `display` với `og`/`twitter`/`schema`.
  **Ngoại lệ duy nhất:** ảnh brand mặc định (`nam-ban-toan-canh-og.jpg`…) được phép vượt trần
  **tạm thời** ở bài chưa có ảnh riêng — nhưng mỗi lần Chú cấp ảnh mới thì phải rút dần, không
  coi là chuyện bình thường. Bài mới: **không lấy ảnh đã dùng 2 bài**, chọn tấm chưa dùng
  trong kho hoặc xin Chú chụp.
- **BẢN ĐỒ ẢNH — đọc trước, đừng rà tay (tiết kiệm token/time).** Ảnh nào dùng ở đâu, đóng
  vai gì (`display`/`og`/`twitter`/`schema`), tấm nào chưa dùng → xem `data/images-manifest.json`.
  Sinh bằng `python3 tools/gen-image-manifest.py`. **Sau mỗi lần thêm/xóa/đổi tên ảnh → chạy
  lại script rồi commit manifest.** Quy ước site: `.webp` cho ảnh hiển thị (nhẹ, nhanh),
  `.jpg` cho ảnh `og:image` chia sẻ (Facebook/Zalo — 56 trang theo chuẩn này). Không nuôi
  cả 2 định dạng cùng 1 ảnh trừ khi mỗi bản đóng đúng 1 vai (vd `deo-ta-nung`: webp=hiển thị,
  jpg=OG). 5 tấm để dành có chủ đích trong kho: `gia-lam-biet-thu-o-to.webp` (biệt thự người
  khác — lệch làn), `me-linh-vuon-doi-cao.webp` (đồi chè — sai chủ đề cà phê), `duong-deo-mua-suong-mo.webp` (đường đèo mưa sương mờ — Chú để dành up bài khác),
  `duong-ta-nung-nam-ban-dt725.webp` (ĐT.725 đoạn Tà Nung – Nam Ban; biển hiệu một quán chiếm
  góc phải khá lớn, gắn vào bài dễ thành giới thiệu cơ sở kinh doanh — §5 kill-list luật 2),
  `doi-che-chua-ro-vi-tri.jpg` (đồi chè, **chưa xác định chụp ở đâu** — nguyên là og cũ của
  `/ho-me-linh-nam-ban-cam-ly-thuong`, đã gỡ theo Luật 19; chờ Chú xác nhận vị trí mới dùng).
- **CHUẨN og:image (Chú chốt 26/7/2026 — làm VẬY cho MỌI bài từ nay):** ảnh chia sẻ Zalo/FB
  = **`/images/<slug>.jpg`, cắt chuẩn 1200×630** (tỷ lệ 1.91:1) từ ảnh đẹp của bài,
  **KHÔNG ghi chữ lên hình** (thiết kế chữ-trên-ảnh không đẹp), có **mờ đen NHẸ mép dưới**
  (gradient bắt đầu ~60% chiều cao, tối đa ~28%). Chèn 4 thẻ: `og:image` + `og:image:width=1200`
  + `og:image:height=630` + `twitter:image`. **Bài KHÔNG có ảnh** → lấy ảnh HỢP CHỦ ĐỀ nhất từ
  kho làm og (bài bơ→ảnh bơ; bài đất→ảnh lô đất/toàn cảnh); không có ảnh hợp thì dùng **ảnh
  brand mặc định** (`nam-ban-aerial.jpg` / `nam-ban-toan-canh.jpg`) — TRÁNH ảnh lệch làn
  (villa/HT86). Không để bài nào thẻ share trống.
- **BA SCRIPT PHẢI CHẠY LẠI KHI THÊM/XÓA BÀI HOẶC ẢNH — gom một chỗ để khỏi sót:**
  `python3 tools/gen-search-index.py` (sau khi **thêm/xóa/đổi tựa hoặc description một bài**
  — nếu quên thì bài mới không tìm được trong ô search) · `python3 tools/gen-image-manifest.py`
  và `python3 tools/gen-image-sitemap.py` (sau khi **thêm/xóa/đổi tên ảnh**). Commit luôn file
  chúng sinh ra (`search-index.json`, `data/images-manifest.json`, `image-sitemap.xml`).
  **Thêm script thứ tư (25/9/2026): `python3 tools/sync-updated-date.py` sau MỖI lần sửa bài (đổi
  `dateModified`).** Nó ghi sẵn `<time id="pm-updated" datetime="…">Cập nhật d/m/yyyy</time>` vào HTML gốc —
  bot AI (GPTBot, PerplexityBot, ClaudeBot…) không chạy JS nên trước đây không thấy ngày chính xác. Ô ngày
  vốn ghi "CẬP NHẬT THÁNG …" thì được thay bằng ngày chính xác ngay trong ô (khỏi hai dòng "cập nhật");
  ô ghi "Tháng …, 2026" (tháng đăng) giữ nguyên, ngày cập nhật đứng cạnh. Quên chạy thì người đọc vẫn thấy
  đúng (JS tự đồng bộ chữ + `datetime` theo JSON-LD), chỉ bot thấy ngày cũ. Không đổi lời đọc audio.
  (14/10/2026: script giờ có phương án cuối "h1 bất kỳ" như JS, nên 21 bài template cũ không có `.art-header` cũng có ngày tĩnh.)
  (19/11/2026: trang không có Article — FAQPage `/hoi-nhanh`, `/doc-nhanh` — từng đứng "Cập nhật Tháng 6/T6/2026" dù đã sửa nhiều lần;
  script và JS giờ lấy `dateModified` mới nhất của mọi khối JSON-LD và thay ngay trong ô `.issue-date`. Không chèn dòng mới vào hub.)
- **KHOÁ TỰA — `python3 tools/check-title-locks.py` TRƯỚC MỖI LẦN PUSH (học Villas 13/10/2026).** Danh sách `tools/title-locks.json`
  (không lên web): 42 trang = mọi khoá tựa trong CLAUDE.md + trang có lượt hiện GSC 28 ngày tới 9/10/2026. So title + H1 theo chữ
  người đọc thấy (thêm `&nbsp;`, `<br>`, span nowrap không tính là đổi). Lệch → báo đỏ, trả lại tựa cũ. Chú duyệt đổi tựa thì chạy
  `--update <slug>`. Workflow `title-lock-check.yml` chạy lại sau mỗi lần `main` đổi (chỉ báo, không chặn được push — nên phải chạy
  tay trước). Khoá có hạn (`until`) tự hết; trang mới lên hạng thì thêm vào danh sách. Villas rớt key "giá đất nam ban hôm nay" sau 4 lần
  đổi tựa trong 8 ngày — đây là lý do có bộ kiểm.
- **Dòng "nguồn ưu tiên trên Google" ở footer — ĐÃ GỠ 4/10/2026 (Chú: "tôi ko hiểu dòng đó là sao… bỏ đi, khó khăn
  quá").** Người đọc Việt không biết tính năng Preferred sources, bấm vào là rời site sang Google không quay lại, Panorama
  là bài phân tích nên ít vào khối tin. Không qua bộ lọc 2/3 (người đọc · Google · AI). Đừng dựng lại.
- **Slug mới → kiểm `vercel.json` trước (vấp thật 26/9/2026).** `/khi-hau-nam-ban` đăng xong vẫn bị một luật
  `redirects` cũ (25/8/2026, lúc slug này đã bị xóa) chuyển 308 sang `/nam-ban-co-dang-song` — trang có trong repo,
  sitemap, hub, mà người đọc và Google không bao giờ tới được. Đặt slug mới hoặc dựng lại slug cũ thì
  `grep '"/<slug>"' vercel.json`; có luật thì gỡ. Sau deploy, `curl -sI` từng link mới phải ra **200**, không phải 308.
- Xong: `git add -A && git commit && git push origin main` → chờ Vercel → **báo link**.

### Ảnh trong bài so sánh vùng (Chú chốt 25/12/2026)
- Mỗi bài so sánh vùng (`nam-ban-hay-*`, `so-sanh-*`, `vung-ven-da-lat-nao-tot-nhat`, `dat-gan-da-lat`) có **một ảnh ngay trước H2 đầu tiên**
  (sau khối trả lời nhanh / đoạn mở), gắn `fetchpriority="high"`, không `loading="lazy"`. Ưu tiên ảnh của vùng được so (Cầu Đất, Măng Đen…),
  ảnh Nam Ban đặt sâu trong bài. Rà 25/12/2026: 12/12 bài đã có.
- Ảnh vùng khác Chú up đều là **ảnh team Chú chụp** (Chú xác nhận 25/12/2026) — dùng được, không ghi credit; vẫn bỏ tấm có logo/watermark/chữ ký bên thứ ba.
- **Kho ảnh Villas dùng được cho Panorama (Chú cho phép 25/12/2026: "có thể lấy kho ảnh của namban villas dùng"):** chỉ lấy ẢNH, không lấy giá, số liệu, thông tin lô.
  `images/nam-ban` + `images/articles` bên đó gần như trùng ảnh Panorama; ảnh mới nằm ở `images/listings/<lô>/`. Bỏ sổ đỏ, sơ đồ lô, vạch/khung tô màu, ảnh làm mờ,
  ảnh chỉnh màu gắt. Đổi tên file theo cảnh + nơi chụp, không để tên lô/tên cụm; chú thích không nhắc lô đang bán. Ảnh không đúng chủ thể của bài thì ghi "ảnh minh họa".
- Trước khi nhập ảnh mới phải so trùng với TOÀN BỘ `/images/` (ca thật 24/12/2026: nhập lại ảnh thác đã có). Đợt 25/12/2026: thêm 49 ảnh vào 40 bài.
- **Kho tin đăng của Villas là kho dùng chung (Chú nhắc lại 25/12/2026: "Villas đăng bán nhà đất rất nhiều, dùng chung kho đó").** Bài mới hoặc bài thiếu hình thì tìm ở đó
  trước, khỏi chờ Chú up. Đợt 2 ngày 25/12/2026: rà 689 ảnh, còn 529 tấm không trùng Panorama, đã gắn 53 ảnh vào 51 bài. Ảnh nội thất và nhà còn nhiều, dùng dần.

### Giao diện bài viết B1 + số mục (Chú duyệt 27/12/2026: "Làm B1" + "Thêm số mục như B2")
- Nằm ở cuối `panorama-article.css` (khối "Giao diện B1 + số mục"), áp cho mọi trang có `.art-body`; trang chủ và 3 hub không dùng `.art-body` nên không đổi.
- Mỗi `.art-body > h2` có ô số 01, 02… nền đất nung (CSS counter). H2 hỏi đáp phải mang **`class="faq-h"`**: ô ghi "Hỏi nhanh" (trang `lang="en"`: "Quick answers"), không tính số, và các cặp `h3 + p` (hoặc `p > strong` đầu đoạn) sau nó thành thẻ nền kem viền đất nung. **Bài mới có mục hỏi đáp → nhớ gắn `class="faq-h"`.**
- Ô Trả lời nhanh (`.quick-answer`, `.tldr`) nền kem sáng `#f7eee3`, viền trái đất nung. **Chữ in đậm = màu cam đất nung `--clay-text` #9a5b37, không gạch chân** (Chú chốt 27/12/2026 qua ảnh điện thoại: "các chữ đậm gạch dưới đổi thành các chữ màu cam đậm"); tương phản 4,66. Đừng làm nền ô đậm hơn `#f7eee3` — đậm hơn thì chữ cam rớt dưới 4,5 (ở `#ece2d5` chỉ còn 4,18). Nhãn "Nếu hỏi nhanh:" (strong đầu ô) và link trong ô giữ xanh rừng.
- Bảng: hàng tiêu đề nền xanh rừng chữ giấy (`!important` vì nhiều bảng có màu chữ inline), hàng chẵn nền kem, cột đầu xanh rừng đậm, lề trong 12px; `.cmp-table`/`.cost-tbl` ở khổ ≤720px dàn đều 12px.
- Gắn `faq-h` không đổi lời đọc audio (đã so `narration()` cả 176 bài) và không đổi `dateModified`.
- Kiểm: `scratchpad/gs/audit.js` kiểu — 189 trang × 390/1440, tràn khổ + tương phản mọi th/td đầu/strong/link/h3/p trong `.art-body` ≥ 4,5: 0 lỗi.

### Học GreenSpacers 28/12/2026 (Chú duyệt việc 1, 2, 3, 5; việc 4 mục lục đang chờ chọn demo)
- **Tải trước trang:** đã có từ trước trong `panorama-utils.js` (speculation rules **prefetch**, moderate). Giữ prefetch, KHÔNG đổi sang
  prerender (lý do ghi ngay trong file: tốn dữ liệu 4G, GA4 dễ đếm lệch).
- **Header bảo mật** (`vercel.json`, nguồn `/(.*)`): `X-Content-Type-Options: nosniff`, `Referrer-Policy: strict-origin-when-cross-origin`,
  `X-Frame-Options: SAMEORIGIN`, `Permissions-Policy` tắt camera/mic/vị trí/thanh toán. **Chưa đặt CSP** — dễ làm gãy GA, audio, script nội tuyến;
  muốn đặt thì chạy `Content-Security-Policy-Report-Only` trước.
- **Nút "Bỏ qua tới nội dung"**: `panorama-utils.js` tự chèn đầu `<body>`, nhảy tới `main, article, .art-body, .art-header, h1` đầu tiên
  (gán `id="noi-dung"` nếu chưa có id). Chỉ hiện khi bấm Tab. Trang EN chữ "Skip to content".
- **Bản quyền ảnh — KHÔNG ghi chữ bản quyền trên trang, dưới ảnh hay trong chú thích** (Chú chốt 29/12/2026: "rất quê mùa"; đoạn
  "Bản quyền ảnh." thêm ở /trao-doi ngày 28/12 đã gỡ). Bản quyền chỉ khai cho máy đọc, ở hai chỗ:
  1. Schema: mọi `ImageObject` có `creator`, `creditText`, `copyrightNotice`, `license` và `acquireLicensePage` (hai trường sau trỏ
     `https://nambanpanorama.com/trao-doi`). Bài mới có ImageObject phải đủ các trường này. KHÔNG gắn vào `Dataset` của /namban-index.
  2. Ngay trong file ảnh (XMP + EXIF), đủ cả 705 ảnh từ 29/12/2026: Creator, Rights/Copyright, Credit, UsageTerms, WebStatement
     `https://nambanpanorama.com`, LicensorURL `https://nambanpanorama.com/trao-doi`. Ảnh mới: chạy `exiftool` như lệnh dưới (không đụng điểm ảnh,
     không thêm GPS) trước khi commit. 219 ảnh gắn trước đó còn ghi "Namban Panorama" viết liền trong metadata, để yên (ghi lại sẽ phình repo ~50 MB).
     `exiftool -overwrite_original -P -XMP-dc:Creator="Đoàn Quốc Duyệt" -XMP-dc:Rights="© 2026 Nam Ban Panorama — nambanpanorama.com"
     -XMP-photoshop:Credit="Nam Ban Panorama" -XMP-photoshop:Source="Nam Ban Panorama" -XMP-xmpRights:Marked=True
     -XMP-xmpRights:UsageTerms="© Nam Ban Panorama. Không sao chép khi chưa được phép." -XMP-xmpRights:WebStatement="https://nambanpanorama.com"
     -XMP-plus:LicensorURL="https://nambanpanorama.com/trao-doi" -EXIF:Copyright="© 2026 Nam Ban Panorama — nambanpanorama.com"
     -EXIF:Artist="Đoàn Quốc Duyệt" images/<file>` (cài: `apt-get install -y libimage-exiftool-perl`).
  Thêm các trường này không đổi `dateModified`.
- Ô nhiệt độ lúc này (Open-Meteo) đã có trên trang chủ và /khi-hau-nam-ban từ 3/12/2026 — đừng dựng lại.

### Mục lục "Trong bài này" — bản C, MỌI BÀI ≥ 4 MỤC (Chú chốt 29/12/2026: "Làm c cho tất cả")
- Vị trí (điện thoại là chuẩn): DƯỚI tiêu đề, ngay sau nút "Nghe bài", TRƯỚC ô Trả lời nhanh. KHÔNG đặt trên H1 (đã nghiên cứu, Chú duyệt).
  Thẻ nền kem, vạch cam 44px, "Trong bài này · N mục · M phút đọc", hiện 3 mục đầu + nút "Xem đủ N mục" (bài ≤ 4 mục hiện đủ, không nút).
  Cuộn qua thẻ: dưới 1280px có dải "mục đang đọc" + vạch tiến độ, chạm mở bảng trượt; từ 1280px có mục lục bên lề.
- HTML do `tools/add-toc.py --all` viết (`<nav class="pm-toc">` là phần tử đầu `.art-body`, id ASCII cho H2). **`site-sync.yml` chạy bước này sau
  mỗi push** → bài mới / sửa H2 tự có mục lục khớp, phiên Claude KHÔNG cần chạy tay. 29/12/2026: 181 bài (bài < 4 mục không có).
- Giọng đọc không đổi (khối không có p/h*; li có link bị bỏ; JS đọc trên máy cũng loại `.pm-toc`) — đã so `narration()` 175 bài, 0 khác.
  llms-full-refresh bỏ `<nav>`; gen-chat-index tách theo H2 nên nay có thêm neo #id; scan-faq-coverage bỏ khối mục lục.
- Trang tin `/nam-ban-co-gi-moi` (Chú hỏi 29/12/2026): không có H2 nên mục lục theo THÁNG — "Trong trang này · N tin · M tháng", mỗi dòng "Tháng 12/2026 · 8 tin",
  đặt trước dòng thời gian; `add-toc.py` gắn `id="thang-M-YYYY"` vào tin đầu mỗi tháng (tự viết lại sau mỗi push). Tin phải xếp mới → cũ; ngày ghi dạng `…M/YYYY` ở cuối.
- Bài mới: H2 hỏi–đáp cuối bài phải có `class="faq-h"` (mục lục ghi "Hỏi", số mục không đếm nó). CSS ở `panorama-article.css`, JS ở `panorama-utils.js`.
- **Tên file ảnh sai (Chú đính chính 31/12/2026):** `duong-nhua-trung-tam-nam-ha-tu-tren-cao.webp` là **một khu ở Nam Hà**, KHÔNG phải trung tâm xã Nam Hà. Giữ tên file (đổi thì mất URL ảnh đã lập chỉ mục); alt/caption ghi "một khu thuộc (xã) Nam Hà".
- **Chú thích ảnh: nói đúng cái trong hình, ở đâu, rồi dừng (Chú nhắc 31/12/2026: "quá xàm… coi có cái nào rất dở và xàm như vậy ko").** Mẫu: "Một điểm dừng chân trên đèo Đại Ninh, quốc lộ 28B." KHÔNG gắn thêm câu
  triết lý, câu văn vẻ, câu quảng cáo sau dấu "—" ("không phải con số trong Excel", "nhịp Nam Ban chậm", "quán xá giờ đã có gu"); không gọi tên vật vặt trong hình (trái chuối); không khẳng định giá/xếp hạng ("giá đi nhanh nhất").
  Chỉ thêm câu thứ hai khi nó giúp người đọc việc thật (xem ranh trên sổ, view có thể bị che). Đã sửa 155/443 câu, 102 trang.
- **`duong-len-nam-ban-thi-cong.webp` là đèo Đại Ninh, QL28B** (Chú xác nhận 31/12/2026), chụp lúc đường còn đang nâng cấp.
- **Video trong bài (31/12/2026, clip tua nhanh Chú gửi):** `video/<slug>.mp4` H.264, không tiếng, 1024 px, `+faststart`; ảnh poster `images/<slug>.webp`. Thẻ `<video muted loop playsinline preload="none">`
  trong `<figure>` + script nhỏ ngay sau: chỉ chạy khi cuộn tới (IntersectionObserver), máy bật "giảm chuyển động" thì hiện nút điều khiển, không tự chạy. Thêm `VideoObject` JSON-LD. Bản đầu: `/nam-ban-sau-6h-toi`.
  Clip tải từ app về hay bị xoay ngang trong khung dọc: xem khung hình trước, xoay lại bằng `transpose`. Ảnh chụp màn hình tin rao có logo/tên tài khoản bên khác: KHÔNG lên web, không vào kho ảnh.
- **`nha-vuon-den-day-hoang-hon.webp`** (Chú xác nhận 31/12/2026): nhà vườn ở Nam Ban, cũng là ảnh của một căn Villas đang bán. Trên Panorama chỉ ghi là nhà vườn, KHÔNG nói đang bán, giá, diện tích, KHÔNG link sang tin đó (Panorama → Villas đã đủ 5 link). Đang ở `/mua-nha-xay-san-nam-ban`, `/homestay-nam-ban-co-lai-khong` (đủ 2 bài).
- **Chú thích ảnh = MỘT câu ngắn: cái gì, ở đâu (Chú chốt lại 31/12/2026, mẫu: "Một căn nhà vườn ở Nam Ban lúc hoàng hôn.").** Không thêm câu thứ hai bình luận, dạy đời hay nối ý bài ("Đi xem đất thì xem luôn…", "Phần đẹp thấy ngay…"), không gạch ngang kéo dài. Chỉ giữ thêm khi bắt buộc: "ảnh minh họa" (ảnh không phải đúng đối tượng bài nói), nguồn nền bản đồ, ngày chụp của ảnh sự kiện. Ý phân tích để vào thân bài. Đã rút 195 chú thích / 132 trang ngày 31/12/2026.
- **KHÔNG dùng "ảnh minh họa" (Chú chốt 31/12/2026: "Hình ảnh hợp thì mới đăng").** Ảnh phải chụp đúng nơi/đúng thứ bài nói. Bài về dự án chưa có ranh, tuyến đường đề xuất, nhà máy, tài sản đấu giá… mà kho không có ảnh đúng thì để bài không ảnh, KHÔNG gắn ảnh vùng chung rồi chú thích "minh họa". Đã gỡ 5 ảnh (đấu giá, Đèo Cả, Novaland, tuyến động lực, Đạ Chomo), thay ảnh bài đường Phi Tô bằng `vuon-thanh-long-phi-to.webp` (chụp ở Phi Tô).
