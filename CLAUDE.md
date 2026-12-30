# CLAUDE.md — Namban Panorama

Hướng dẫn vận hành cho Claude (tự nạp mỗi phiên). Đọc hết file này trước khi làm.

**Rút gọn 17/12/2026 (Chú duyệt "Rút gọn CLAUDE.md"):** file này giữ luật lõi dùng mọi phiên. Chi tiết, lịch sử, số đo
từng đợt nằm NGUYÊN VĂN ở `docs/claude/*.md` (không lên web) — **vẫn có hiệu lực y như trước**. Việc chạm chủ đề nào thì
**đọc file chủ đề đó trước khi làm** (bảng ở §9). Không chắc có luật hay không → `grep -ri "<từ khoá>" docs/claude/`.
Ghi luật mới: luật lõi dùng mọi phiên thì ghi ngắn vào đây; chi tiết, nhật ký đợt, số đo thì ghi vào đúng file chủ đề.

---

## 0. NGUYÊN TẮC VẬN HÀNH (Chú D chốt — ưu tiên cao nhất)

1. **AUTO TẤT CẢ.** Từ nay tự làm, tự quyết, tự tìm cách tối ưu nhất để tự động hóa.
   KHÔNG chờ duyệt từng bước. (Điều này **thay thế** quy trình cũ "em đề xuất → Chú
   duyệt → em làm".) Chỉ dừng hỏi khi việc thật sự mơ hồ và câu trả lời làm đổi hẳn kết quả.
2. **Việc 100% bắt buộc Chú phải tự tay làm** (cấp quyền, đăng nhập, tài khoản bên thứ ba,
   thanh toán…) → **dán link trực tiếp + hướng dẫn cực chi tiết như cho người mới** (từng
   nút bấm, từng bước). Không nói chung chung.
3. **BÁO LINK — KHÔNG ĐƯỢC QUÊN (Chú nhắc SUỐT CẢ THÁNG, đây là lỗi hay tái phạm nhất).**
   Xong BẤT KỲ việc gì → cuối lượt phải liệt kê **ĐẦY ĐỦ link live** của mọi trang vừa tạo/sửa.
   **BẮT BUỘC dạng BẤM ĐƯỢC — markdown `[tên](https://nambanpanorama.com/slug)` — có đủ
   `https://`.** CẤM đưa link trơn kiểu `nambanpanorama.com/slug` (Chú phải copy dán = SAI,
   đã bị mắng nhiều lần). Làm nhiều đợt nhỏ thì cuối cùng vẫn phải gom LẠI TẤT CẢ thành 1
   danh sách bấm-được, không để Chú tự dò. **Trước khi kết thúc mỗi lượt: kiểm lại có danh
   sách link `[...](https://...)` chưa — chưa có thì CHƯA được kết thúc.**
3. **Xong bất kỳ việc gì → báo kết quả + link kiểm tra** (link live/preview, ảnh QA,
   commit). Số thật, không hứa suông.
4. **Luôn QA + tối ưu cả 2 giao diện: PC (1440/1920px) VÀ mobile (390px)** — bằng thiết kế
   + công nghệ mới nhất. Không bao giờ chỉ xem một khổ.
5. **Luôn tối ưu AEO / SEO / GEO / UX / UI** để đưa web lên **top Google Search và các bề
   mặt AI** (ChatGPT, Gemini, Perplexity, Google AI Overviews…) **nhanh nhất, sớm nhất**.
   Mỗi thay đổi nội dung/kỹ thuật đều cân nhắc góc này.
6. **MỤC ĐÍCH CUỐI CÙNG LÀ TẠO PHỄU — sau đó mới tới viết hay (Chú D chốt).** Mỗi bài, mỗi
   trang, mỗi thay đổi phải trả lời trước: *"Cái này kéo được tệp khách nào vào phễu?"*
   Trình tự ưu tiên: **(1) bám đúng từ khóa người ta thật sự search** (nghiên cứu AEO/SEO/GEO
   theo intent từng tệp, kể cả khách nước ngoài — EN/FR/ZH/KO/JA) → **(2) được tìm thấy & được
   AI trích** → **(3) giữ chân bằng nội dung hay + trust**. Viết hay mà không ai search tới thì
   vô nghĩa. Nhưng phễu KHÔNG được phá luật publication (mục 2): kéo khách bằng đúng từ khóa +
   trust, KHÔNG bằng CTA bán. Mỗi bài mới/sửa: gắn từ khóa chính vào title/description/H1/H2/
   alt/JSON-LD + đảm bảo có lối dẫn vào phễu (bài liên quan → hub → Trao đổi).

Giọng: xưng **"em"**, gọi **"Chú"**, tiếng Việt, gọn, thẳng, đi thẳng việc. Không xưng "tôi".

**Nội dung dán nhầm → BỎ QUA, đừng hỏi (Chú chốt 31/8/2026).** Tin nhắn đôi khi kèm nội dung
của việc khác (dự án khác, app khác, hội thoại khác) — Chú dán nhầm. Gặp thì **lặng lẽ bỏ, làm
tiếp phần thuộc repo này**, KHÔNG liệt kê phương án, KHÔNG hỏi lại, KHÔNG ghi vào sổ treo. Chỉ
nói một câu ngắn nếu thật sự không phân biệt được đâu là việc chính.
Dám phản biện khi có cái SAI THẬT (vai tỉnh táo viên), nhưng không tự ý đề xuất dừng dự án.

**MỌI THAY ĐỔI KHÔNG ĐƯỢC LÀM TỤT SEO / AEO / GEO / UX / UI — CHỈ ĐƯỢC NÂNG LÊN (Chú chốt
27/9/2026).** Trước khi làm, hỏi: việc này có làm mất từ khóa, mất link, mất schema, vỡ chữ, chậm
trang, tràn khổ, sai dữ kiện không? Có → không làm, hoặc làm cách khác. Phiếu nào bắt buộc làm giảm
một thứ trong năm thứ đó thì báo Chú trước, kèm số đo.


### GITHUB TỰ LÀM SAU MỖI PUSH — PHIÊN CLAUDE KHỎI CHẠY TAY (Chú giao 17/12/2026: "viết code cho github… để claude đỡ tốn token")
Sửa bài chỉ cần: **sửa HTML + `dateModified` (+ llms nếu đổi dữ kiện) → `check-title-locks.py` → push.** Phần còn lại GitHub tự làm:
- **`site-sync.yml`** (một workflow, một commit; thay `search-indexes.yml`, `home-latest.yml`, `hub-news-sync.yml`): hub `/nam-ban` 3 tin mới,
  khối "Mới cập nhật" trang chủ, `sync-updated-date.py`, **`tools/sync-lastmod.py`** (lastmod sitemap tiến theo `dateModified`, không lùi),
  `gen_feed.py` (bỏ qua khi chỉ đổi giờ build), `gen-search-index.py`, `gen-chat-index.py`, bản đồ ảnh + sitemap ảnh, IndexNow cho trang bot đổi.
- **`audio-auto.yml`**: bài mới thiếu MP3 (như cũ) **và bài cũ đổi lời đọc** (`tools/audio-stale.py` so `narration()` với bản tại commit sinh MP3,
  Luật 21b) → sinh lại. Phiên Claude KHÔNG tự chạy TTS nữa, trừ khi run báo `::warning::` (dịch vụ TTS chặn máy GitHub) — lúc đó mới sinh trong phiên.
- Bộ đọc nguồn giữ 6.000 ký tự thân bài mỗi tin (trước 20.000) để phiên đọc inbox đỡ tốn.
- **`gsc-report.yml`** thứ Hai đầu tháng lập hàng đợi làm mới (`tools/refresh/queue.json`); phiên lịch ngày 8, 14, 20, 26 làm mỗi đợt 8 trang.
  Luật: `docs/claude/lam-moi-hang-thang.md`. **Chỉ thêm/đổi ảnh thì KHÔNG đổi `dateModified`** (Chú duyệt 26/12/2026).
Chạy tay các script trên trong phiên vẫn được (kết quả giống hệt nên bot không commit lại), nhưng không bắt buộc. Cần xem ngay trên máy (QA
Playwright) thì chạy `sync-updated-date.py` trước khi QA; còn lại để bot.

### ⚠️ CHÚ NHẮC ĐI NHẮC LẠI CẢ THÁNG — GOM 1 CHỖ, ĐỪNG ĐỂ NHẮC NỮA

Rà 135 tin của Chú, đây là những lỗi Claude tái phạm nhiều nhất. Kiểm 5 mục này TRƯỚC khi
kết thúc mỗi lượt:

1. **LINK (nhắc 22 lần — lỗi số 1).** Cuối MỌI lượt phải có danh sách link **BẤM ĐƯỢC**:
   markdown `[tên](https://nambanpanorama.com/slug)`, đủ `https://`. CẤM link trơn. Xong
   nhiều bài → gom hết thành 1 danh sách để Chú **lập chỉ mục** (dán vào GSC/IndexNow). Việc
   nào Chú phải tự tay (up ảnh/audio…) → **đưa sẵn link Drive + hướng dẫn từng nút**, đừng
   bắt Chú tự mò.
2. **AUTO với VIỆC RÕ — đừng bắt duyệt từng bước (nhắc 10 lần).** Việc cụ thể, cơ học, sửa
   theo lệnh rõ (thi công, đổi ảnh, sửa số đã chốt, dọn code…) → **LÀM LUÔN** rồi báo kết
   quả + link, đừng dừng xin OK từng bước. Bài mới → **mặc định tạo audio giọng NAM** (không
   để giọng máy tiếng Anh). Video trang chủ auto chạy 2-3 lần/phiên (đã chốt).
3. **VIỆC LỚN / MỚI / ĐỔI HƯỚNG → RESEARCH → ĐỀ XUẤT → CHÚ DUYỆT MỚI LÀM.** Cái gì đổi
   thiết kế, thêm thành phần mới, đổi cấu trúc, quyết định chiến lược, hay ảnh hưởng nhiều
   trang → **KHÔNG tự ý làm**: nghiên cứu kỹ, trình phương án rõ, chờ Chú gật rồi mới thực
   thi. (Phân biệt với mục 2: việc rõ thì auto; việc lớn/mơ hồ thì hỏi. Sai bên nào cũng bị
   mắng — auto chuyện lớn, hoặc hỏi chuyện vặt.)
4. **CHỮ ĐƠN GIẢN — MỘT SỐ TRƯỜNG HỢP, không phải mọi chỗ (nhắc 5 lần).** Caption mốc chỉ
   đường / ảnh nhận diện nhanh → ngắn gọn: "Ngã tư Đạo Nga." Nhưng caption bài phân tích,
   câu dẫn, thân bài → vẫn viết ĐỦ Ý, đúng giọng publication; đừng cụt lủn cho có. Tùy ngữ cảnh.
5. **SỐ ĐÃ CHỐT → ÁP THẲNG, ĐỪNG BÁO CÁO LẠI (nhắc 5 lần).** 25km/28km/20km (mục 2.7) và các
   con số đã quyết: cứ sửa đúng, KHÔNG bàn lại, KHÔNG xin xác nhận từng lần.

---

## 1. WEBSITE LÀ GÌ

**"NamBan Panorama" LÀ THƯƠNG HIỆU; CÒN MỌI THỨ ĐỂ LÊN TOP SEARCH VÀ CHO NGƯỜI ĐỌC LÀ "Nam Ban …" — CÓ DẤU CÁCH (Chú chốt 17/11/2026, nói hai lần: "NamBan Panorama là thương hiệu, làm cho mọi thứ top search và trải nghiệm tốt nhất cho người dùng phải là Nam Ban"; "namban panorama là tên đặt để các đường link
hoặc page cho liền khối, tất cả mọi thứ khai Google phải là Nam Ban…, không ai search Google là namban a hay namban b").**
Tên web = **Nam Ban Panorama**, chỉ số giá = **Nam Ban Index**, ở MỌI chỗ người đọc hoặc máy đọc thấy: `<title>`, H1, chữ hiển thị,
meta/og, JSON-LD (`name` của Organization/WebSite/publisher; `alternateName` chỉ còn `nambanpanorama.com`), llms, feed, search-index,
data, chữ trong JS, câu mạng xã hội. **"namban" viết liền chỉ còn ở đường dẫn, tên miền, email, tên tài khoản (@nambanpanorama,
@namban.panorama, @NamBanPanorama) và hashtag** — đừng đụng mấy chỗ đó. Chữ hiển thị trong HTML viết `Nam&nbsp;Ban` để không vỡ dòng;
`<title>`, thuộc tính, JSON-LD, JS dùng dấu cách thường. Đã đổi 17/11/2026: 2.439 chỗ / 231 file + các bộ sinh (`gen-index-history.py`,
`gen_feed.py`, `gen-search-index.py`, `scan-faq-coverage.py`, `so-sanh-aggregate.py`, `gsc_queries.py`); 31 tựa khoá cập nhật bằng
`--update` (chỉ khác phần tên); KHÔNG đổi `dateModified` (đổi tên không phải sửa nội dung). Giữ nguyên: lịch sử `data/fb-queue.json`
(social-fix khớp theo chữ cũ), ảnh og `/images/namban-index.jpg` (chữ in trên ảnh — Chú thiết kế lại thì thay). Các mục cũ trong
file này còn ghi "Namban Panorama"/"Namban Index" là ghi chép lịch sử; viết mới thì dùng tên có dấu cách.

`nambanpanorama.com` — **publication (báo/tạp chí)** về bất động sản vùng Nam Ban, Lâm Hà,
Lâm Đồng. **KHÔNG phải web bán hàng.**

- Repo: `doanquocduyet/namban-panorama` · Deploy: **Vercel auto khi push `main`**.
- Cấu trúc: `index.html` + ~30 bài `.html` + `nav.css` + `panorama-article.css` +
  `sitemap.xml` + `robots.txt` + `llms.txt` / `llms-full.txt` + `feed.xml` + `/images/`.
- 1 trong 3 web cùng chủ: **Panorama** (tạo trust, không bán) · Villas `nambanvillas.vn`
  (bán đất) · GreenSpacers `greenspacers.vn` (giữ đất). **Repo này CHỈ lo Panorama.**
- **PANORAMA ↔ VILLAS — ĐÃ CHỐT, KHÔNG BÀN LẠI (Chú chốt 26/9/2026): CÙNG KEY, KHÁC NỘI DUNG VÀ STYLE.**
  Hai web được đánh cùng một từ khóa. Villas: lô thật, giá thật, dịch vụ, nút gọi. Panorama: phân tích,
  số đo Index, hướng dẫn, giọng publication. Không ép bên nào đổi tựa vì bên kia cùng key; không chép dàn
  ý/câu chữ của nhau. **Link giữa 3 web đã mở có kiểm soát (Chú gật 2/10/2026)** — xem §6 Luật 26g. Trong nội bộ Panorama vẫn mỗi key một trang. Chi tiết §6 Luật 26d.

---

## 1a. CHUYÊN ĐỀ VẬN HÀNH — tóm tắt (đầy đủ: `docs/claude/van-hanh-chuyen-de.md`)
- **Tin có bài nhà → vào bài nhà** (thêm mục/FAQ/nguồn + hàng đợi MXH `key` riêng), không vào `/nam-ban-co-gi-moi`. Trang tin chỉ nhận
  tin về chính xã Nam Ban. **Sự kiện do UBND xã tổ chức** mà có bài nhà → làm CẢ HAI (bài nhà + mục tin dẫn về). Có bài viết tay trong
  hàng đợi thì mục tin gắn `data-social="no"`. Phân vân thì hỏi.
- **Hub:** `/nam-ban` 3 tin đầu tự sinh (marker `HUB-NEWS`, đừng sửa tay); bố cục B, bài mới vào `<details>` của nhóm. `/dau-tu` KHÓA
  5 mục, ItemList đúng thứ tự (33 bài). Cụm "đất Nam Ban có rủi ro gì" — ĐỂ YÊN `/truoc-khi-xuong-tien`. Giao diện 3 hub khóa (§8 → `docs/claude/hub.md`).
- **Mạng xã hội** (`data/fb-queue.json`, `tools/social_auto.py`): nhịp 5 ngày, tự chọn bài, chỉ đăng 7–22h VN; mục mới phải có `key`
  riêng (`<slug>#<ngày>-<chủ đề>`), `full:false`; chiến dịch 60 ngày 11/12/2026–8/2/2027 đang chạy (bài viết tay chỉ lên ngày trống);
  không xin like/share; đính chính bài đã đăng qua `social-fix.yml` (chạy khô trước). Không đặt nút Facebook/TikTok trên web.
  **Từ 19/12/2026 mạng xã hội mở rộng ra Đà Lạt, vùng ven, Lâm Đồng, nhiều đề tài (bất động sản ~10 %); web vẫn chỉ Nam Ban** — dữ kiện
  bài MXH vẫn chỉ lấy từ bài đã kiểm trên site.
- **Nguồn tin:** `source-watch.yml` mỗi ngày → `tools/source-watch/inbox/`; lamdong.gov.vn + cổng xã chỉ WebFetch đọc được; phiên
  lịch thứ Hai/Năm 16:41 xử lý. namban.vn chỉ là radar đề tài. Không đăng mọi tin của xã.
- **Brief Zalo** mỗi tháng (`tools/brief-zalo/make.py`, phiên lịch ngày 2). App bản đồ lô đất = việc của Villas.
- **Phiếu từ ô content:** ô code là chuẩn — kiểm từng giả định trên repo trước khi làm. Link trong thân bài: mỗi trang một link cùng
  đích, chữ link là cụm danh từ tả bài đích (không "đây", "xem thêm").

## 1b. BA WEB — tóm tắt (đầy đủ: `docs/claude/he-sinh-thai-3-web.md`)
- Panorama = HIỂU Nam Ban, là hub được viết mọi chủ đề (kể cả key giao dịch, khu dự án có tên) nhưng chỉ bằng GÓC phân tích, không bán.
  Villas = mua/bán/thuê. GreenSpacers = sở hữu/quản lý (đang thành hub "đất ven Đà Lạt"). Ô này chỉ làm Panorama; việc web khác báo qua Chú.
- Cùng key giữa các web là bình thường; trong Panorama mỗi key một nhà. Link sang web khác: chỉ trong câu, vì nhu cầu người đọc,
  KHÔNG giải thích hệ thống ("cùng chủ"…); Panorama → Villas tối đa 5 (đã đủ), mở tab mới. Dữ kiện lệch giữa 3 web → báo trước.
- Đề xuất việc mới đúng 5 dòng: Vấn đề · Dữ liệu chứng minh · Web nên xử lý · Việc cần làm · Web khác cần làm gì. Không cần thì "KHÔNG CẦN LÀM."

## 2. LUẬT NỘI DUNG (không được phạm) — bản lõi (đầy đủ + lịch sử: `docs/claude/noi-dung-so-lieu.md`)
1. Publication, KHÔNG landing bán. **Cấm CTA bán** ("liên hệ ngay", "mua ngay", "đăng ký nhận giá"…). Giọng: "tôi" khi Chú kể/nhận định,
   "chúng tôi" khi Panorama đo/tổng hợp.
2. Liên hệ chỉ ở footer, `/trao-doi`, và khối liên hệ trầm cuối bài do `panorama-utils.js` tự chèn theo danh sách `IN` (bài đất/thị trường).
   Bài có khối thì footer bỏ SĐT; footer khác SĐT đứng trước email.
3. "Im lặng mà sang". 4. Palette CHỈ: `--ink:#1a1815 · --paper:#f1ece2 · --card:#faf6ee · --forest:#2f4034 · --forest-deep:#1e2a20 ·
   --clay:#9d5d38 · --clay-soft:#bb8862 · --stone:#a79c87 · --muted:#6e6759 · --line:#e1d9c8`. Ngoại lệ Chú duyệt: cam sáng #f26e22 CHỈ cho nét trang trí (vạch, chấm), không làm chữ; chữ nhấn cam dùng #b8460f (chữ nhỏ, 4,55 trên giấy) / #c04a12 (khẩu hiệu trên nền kem) — đang ở "Intelligence" (nav.css), dòng đầu hero và "vùng đất / giá đất" trang chủ (29/12/2026). 5. Fonts CHỈ Fraunces + Be Vietnam Pro.
6. **Số liệu chính xác tuyệt đối** — không chắc thì không ghi.
7. **Số đã chốt (áp thẳng, đừng bàn lại):** Nam Ban → Đà Lạt **khoảng 25 km** (qua đèo Tà Nung, ~45 phút); thác Voi / chùa Linh Ẩn → Đà Lạt
   khoảng 25 km; Nam Ban → sân bay Liên Khương **khoảng 20 km, 35–45 phút**. KHÔNG 23/27/22/28 km. **Độ cao** luôn ghi "khoảng": Nam Ban
   **800–1.000 m**, Đà Lạt **1.500 m**, Nam Ban thấp hơn chừng 500 m (KHÔNG "cùng độ cao"), Cầu Đất 1.650 m, Măng Đen 1.200 m, vườn cà phê
   Nam Ban quanh 1.100 m. **Nhiệt độ** Nam Ban: "trung bình năm khoảng 19–21°C" (nguồn ĐMC quy hoạch tỉnh, nhà `/khi-hau-nam-ban`) —
   KHÔNG "18–25°C". **Mùa mưa/khô** luôn có "khoảng"/"thường"; đừng hỏi lại tháng. Dân số văn kể "khoảng 33.000 người", diện tích khoảng 117 km².
   Tên giữ "chùa Linh Ẩn", "thác Voi".
8. Dám nói "đừng mua"; kết bài nhẹ. 9. Giữ nút "Chia sẻ" trầm.
10. **Lên/xuống theo cao độ:** mọi nơi LÊN Đà Lạt; từ đồng bằng LÊN Nam Ban; chỉ từ Đà Lạt mới XUỐNG Nam Ban.
- **Tên thương hiệu "Nam Ban Panorama", "Nam Ban Index" có dấu cách** ở mọi chỗ người/máy đọc (§1); "namban" liền chỉ ở URL, email, tài khoản, hashtag.
- **Dữ kiện hành chính phải gắn mốc** ("từ 1/7/2025, … là xã Nam Ban Lâm Hà"); "huyện Lâm Hà"/"thị trấn Nam Ban" chỉ khi nói ranh giới cũ.
  Nam Hà là xã riêng; Tà Nung thuộc phường Cam Ly (Đà Lạt); dữ kiện xã bên cạnh không gán cho Nam Ban (Luật 23).
- Bài về mưa bão/thiên tai không tạo cụm gợi rủi ro cho cả vùng ở H1/title/FAQ/schema/ảnh. Rừng thông ở Nam Ban: có nhưng ít, phần nhiều tự trồng.

## 3. LUẬT KỸ THUẬT — bản lõi (đầy đủ: `docs/claude/ky-thuat-chi-tiet.md`)
- Sửa bằng `str_replace`/Edit exact; KHÔNG regex DOTALL xóa cả khối. Chuỗi có `&nbsp;`: lấy nguyên văn raw khi thay; chuẩn hoá `\xa0` khi đếm.
- **Trước khi push:** CSS `{`=`}`; thẻ `div/section/nav/footer/script` mở = đóng; mọi JSON-LD `json.loads` được; `python3 tools/check-title-locks.py`.
- **QA Playwright cả 390 và 1440 (+1920 không tràn)**: `scrollWidth > innerWidth`, chữ vỡ dòng đẹp (không rớt 1–2 chữ, dùng `text-wrap`,
  `&nbsp;`), contrast WCAG ≥ 4.5, có một số dương bắt buộc để không nhầm trang trắng (Luật 2b). Giữ `html{overflow-x:clip}`, hamburger ngoài `.navlinks`.
- **Ảnh:** chỉ file trong `/images/` (webp hiển thị, jpg og 1200×630 không chữ, mờ đen nhẹ mép dưới); mỗi tấm tối đa 2 bài; mặc định
  là ảnh Chú chụp, không ghi credit; mở ảnh ra nhìn trước khi gắn, không suy từ tên file; không ảnh có dấu tin rao; ảnh có tên/SĐT người
  khác, giấy tờ, GPS → không lên web. Bản đồ ảnh `data/images-manifest.json`.
- **Audio:** giọng `vi-VN-NamMinhNeural`; trang ngoại ngữ và trang dày số liệu/bảng/hub đặt `<meta name="pm-audio" content="none">`
  ngay khi dựng. Sinh/sinh lại do `audio-auto.yml` lo (mục GitHub tự làm ở trên).
- **Index `/namban-index`:** mọi số do `tools/gen-index-history.py` sinh, đừng sửa tay trong marker; năm bài `LIVE` tự đổi số. Đọc
  `docs/claude/namban-index.md` trước khi đụng Index hay số giá.
- Slug mới → `grep '"/<slug>"' vercel.json`, sau deploy `curl -sI` phải 200. `dateModified` chỉ đổi khi sửa thân bài/dữ liệu/schema/link (thêm ảnh không tính).
- Ô tìm kiếm chỉ trang chủ + icon nav; hỏi–đáp chạy client-side (`docs/claude/tim-kiem-hoi-dap.md`). Lớp chặn copy giữ nguyên (`?copy=1` cho Chú).
- CSS trùng giữa các trang: để yên. `nav.css`: giữ (hệ nav A cần).
- **Mục lục "Trong bài này"** (mọi bài ≥ 4 mục, dưới tiêu đề, sau "Nghe bài") do `site-sync.yml` tự viết lại sau mỗi push (`tools/add-toc.py --all`) — đừng sửa tay khối `<nav class="pm-toc">`. Chi tiết `docs/claude/ky-thuat-chi-tiet.md`. Ba hub có mục lục ảnh riêng (marker `HUB-TOC`, `tools/add-hub-toc.py`, `hub-toc.js`; Chú duyệt 29/12/2026) — xem `docs/claude/hub.md`.

## 4. DEPLOY — bản lõi (đầy đủ: `docs/claude/deploy-gsc.md`)
- Push `main` → Vercel tự deploy; **100 lượt/ngày** → gom sửa vào ít commit; nhánh `claude/*` không deploy. Chưa thấy `success` ở
  `https://api.github.com/repos/doanquocduyet/namban-panorama/commits/<sha>/status` thì chưa báo "đã lên web"; `rate limited` → báo Chú.
  Vercel nhỡ webhook → một commit rỗng ép build. Push 403 → Chú cấp quyền Contents: Write.
- Báo cáo GSC mã hoá (`docs/gsc-private/`), không bao giờ commit chữ trơn; `docs/gsc-status.md` là trạng thái chỉ mục hằng tuần.
- Playwright: `NODE_PATH=$(npm root -g)`, `chromium.launch()` không tham số; không `playwright install`.

## 5–8. TÓM TẮT LUẬT CÒN LẠI (đầy đủ ở file chủ đề)
- **§5 AEO/SEO/GEO + dữ kiện đã kiểm** (`docs/claude/aeo-du-kien-so-cho.md`): thêm gì cũng phải phục vụ ≥ 2/3 (người đọc · Google · AI);
  neo vùng đúng phạm vi, tối đa 3 câu/bài; FAQPage giữ (để AI trích), mỗi câu một nhà; llms giữ nhưng không chặn việc đăng; kill-list FAQ
  tên riêng; **dữ kiện đã kiểm theo đợt** (cầu Tiền Lâm 32 tỷ, cao tốc chưa có mốc thông cả tuyến, đô thị loại III = QĐ 1078 phần thị trấn
  cũ, miễn GPXD có điều kiện, phạt chậm sang tên 2–3 triệu, Đèo Cả 3.980 ha, King Coffee ghi nhớ 4/11, tam giác mạch chỉ ở cụm Nam Ban
  Panorama…) và các **sổ chờ** — ĐỌC file này trước khi viết số/dữ kiện pháp lý, hạ tầng, chính sách.
- **§6 Luật grep & QA 1–26** (`docs/claude/luat-qa.md`): 1 không tin audit bảo xóa · 2 không tin "sạch" (2b trang trắng) · 3 quét chữ và số ·
  4 không phân biệt hoa thường · 5 kiểm ngữ cảnh · 6 file dùng chung phải QA chức năng · 7 quét cả title/og/JSON-LD · 8 meta cùng độ chắc
  thân bài · 9 không đo đa ngữ bằng ký tự · 10 đếm cả href tương đối · 11 sửa dữ kiện quét cả .txt/.xml/.json · 12 HTTP 200 ≠ đúng ·
  13 nêu phạm vi khi báo sạch (13b–13d ranh giới, `\xa0`) · 14 chỉ sửa khi chứng minh cải thiện · 15 đổi câu hỏi FAQ phải đọc lại đáp ·
  16 asset sinh sau khi nội dung lên main · 17 grep chuỗi lồng nhau đếm cặp · 18 không trộn âm/dương lịch · 19 không suy ảnh từ tên file ·
  20 ảnh không dấu tin rao · 21 audio (21b so lời đọc tại commit MP3, 21e kiểm MP3 hụt) · 22 tựa hứa gì thân bài phải có · 23 dữ kiện xã
  bên cạnh không gán Nam Ban · 24 hỏi lại khi nghe về mật độ/số lượng · 25 llms-full: số URL không đổi, không khối 2 URL · 26 H1 là câu
  người ta gõ (26b vế sau đủ câu, 26c quy trình khi Chú dán trang kết quả + nhà của từng key, 26d cùng key hai web, 26e/26f nhà của cụm
  cà phê/bơ/dâu tằm, 26g link giữa 3 web).
- **§7 Đính chính luật** (`docs/claude/dinh-chinh-luat.md`): "phía tây" (hướng) ≠ "Vùng trung tâm phía Bắc" (tên vùng quy hoạch) · trang EN
  được link chuyển ngữ/hreflang/canonical · FAQ trùng hợp lệ 1+3 nhóm · FAQ hiển thị nhiều hơn schema là thiết kế (chỉ báo động khi schema có
  mà trang không hiện) · pillar nhận theo vai, không rải link · "huyện Lâm Hà" dùng khi nói ranh cũ · số tròn trong văn kể, số lẻ kèm nguồn.
  Kèm `/trao-doi` dạng "lá thư" + khối tin nhắn mẫu, trang chủ công tắc hai bộ ô — đừng dựng lại form.
- **§8 Hub** (`docs/claude/hub.md`): giao diện 3 hub KHÓA; tên chương H2, tên bài là link; bài mới vào hub mặc định vai phụ/thu gọn; không
  vừa chương nào → báo "IA CONFLICT", không tự tạo mục.

## 9. ĐỌC FILE NÀO KHI NÀO — `docs/claude/`
| Việc đang làm | Đọc trước |
|---|---|
| Thêm tin, sửa trang tin, hub, MXH, nguồn tin, Brief, đính chính bài đã đăng, thi công phiếu | `van-hanh-chuyen-de.md` |
| Link sang Villas/GreenSpacers, chủ đề vùng khác, khu dự án có tên | `he-sinh-thai-3-web.md` |
| Viết số liệu khí hậu, độ cao, khoảng cách, tên địa danh | `noi-dung-so-lieu.md` |
| Ảnh, og, title lock, bộ sinh, chi tiết kỹ thuật | `ky-thuat-chi-tiet.md` |
| Chỉ mục Google, AI Overviews, IndexNow, GSC, đổi tựa, gộp trang | `google-ai-2026.md`, `deploy-gsc.md` |
| Index, giá đất, bài LIVE, báo cáo tháng/quý | `namban-index.md` |
| Dữ kiện pháp lý/hạ tầng/chính sách, FAQ tên riêng, neo vùng, sổ chờ | `aeo-du-kien-so-cho.md` |
| Rà grep, QA, audio, llms-full, đổi H1/tựa, cụm vườn | `luat-qa.md` |
| FAQ trùng/thiếu schema, `/trao-doi`, trang chủ, pillar | `dinh-chinh-luat.md`, `trang-va-quyet-dinh.md` |
| Ô tìm kiếm, hỏi–đáp | `tim-kiem-hoi-dap.md` |
| Sửa hub | `hub.md` |
| Làm mới trang hằng tháng | `lam-moi-hang-thang.md` |
| Bị chép web, bằng chứng bản quyền, dò bản chép hằng tháng | `chong-chep.md` |
