# Google, AI và chỉ mục — nghiên cứu, số đo, các đợt rà (2026)

<!-- Tách nguyên văn từ CLAUDE.md ngày 17/12/2026 (Chú duyệt "Rút gọn CLAUDE.md"). Luật ở đây vẫn có hiệu lực như khi nằm trong CLAUDE.md; CLAUDE.md giữ bản tóm tắt + chỉ đường. -->

- **Hướng tối ưu AI 2026 (tra 25/9/2026, nguồn Google/Bing/Ahrefs):** Google tuyên bố AI Overviews/AI Mode
  KHÔNG cần llms.txt, markdown, schema đặc biệt, chia nhỏ đoạn; Ahrefs đo thêm schema KHÔNG tăng trích dẫn →
  đừng đổ công vào đó. Chỉ 38 % trang được AI Overviews trích nằm top 10 (AI tách câu hỏi thành nhiều câu nhỏ)
  → **mỗi câu hỏi nhỏ một trang trả lời gọn, nối về hub** là hướng ăn điểm nhất — **ĐÍNH CHÍNH 18/11/2026:** chỉ mở trang mới
  khi câu hỏi là câu người thật gõ, chưa có nhà trong site, và trang có dữ kiện gốc; trang theo từng biến thể câu hỏi / câu fan-out
  là scaled content abuse (hướng dẫn AI của Google, bản 10/7/2026). Theo dõi bằng Search Console
  (mục Search generative AI, giữ "Include") và Bing Webmaster Tools → AI Performance (câu hỏi thật khiến
  ChatGPT/Copilot trích mình).
  **Cập nhật 6/10/2026 (đã kiểm nguồn gốc):** Google có trang hướng dẫn chính thức "AI optimization guide" (15/5, sửa
  10/7/2026): AI Overviews + AI Mode chạy trên CÙNG hệ xếp hạng, điều kiện là trang được index + đủ điều kiện hiện snippet;
  llms.txt, chia nhỏ nội dung, "văn phong AI", schema đều KHÔNG cần — cái Google nhấn là **nội dung gốc, không đại trà**
  (Index, ảnh tự chụp, số có nguồn là đúng hướng). AI Overviews (10/2024) và AI Mode (7/10/2025) đều có tiếng Việt;
  I/O 20/5/2026 gộp hai thứ thành một trải nghiệm. Search Console có báo cáo AI riêng (toàn cầu từ 31/8/2026) — chỉ có lượt
  hiện theo trang/quốc gia/thiết bị, không có lượt bấm, không có từ khoá; site ít dữ liệu thì chưa hiện. 2026 đã có 2 core
  update (27/3–8/4, 21/5–2/6) và 4 spam update — đợt spam cuối 24/9–8/10/2026 đã xong; **core update tháng 11/2026 bắt đầu 10/11/2026 (18:06 UTC), XONG 24/11/2026 (13 ngày 20 giờ); cùng ngày Google báo trước core update tháng 12/2026, chưa có ngày** (status.search.google.com, đọc 26/11); luật spam mới 13/4/2026: cấm
  "back button hijacking" (đã kiểm: link "← Quay lại" chỉ chạy khi người đọc bấm, hợp lệ). Core Web Vitals giữ ngưỡng cũ
  (LCP ≤ 2,5 s · INP ≤ 200 ms · CLS ≤ 0,1). Bot cần mở để được trích: Googlebot, OAI-SearchBot (ChatGPT search), PerplexityBot,
  Claude-SearchBot + Claude-User (thêm vào robots.txt 6/10), Bingbot; GPTBot/ClaudeBot chỉ là bot huấn luyện. Google-Extended không
  ảnh hưởng Search nhưng điều khiển cả grounding trong Gemini (chặn là mất lượt hiện/bấm trong Gemini Apps) → giữ mở.
  IndexNow: Bing, Yandex, Seznam, Naver, Yep, Internet Archive, Amazon nhận (indexnow.org/searchengines.json, kiểm 17/11/2026);
  Google KHÔNG, Cốc Cốc KHÔNG (Cốc Cốc đọc sitemap qua robots.txt). Thị phần VN 9/2026: Google ~93 %, Cốc Cốc ~6 %, Bing <1 %.
  Nghiên cứu (tương quan, không phải nhân quả): nhắc thương hiệu ngoài site ~0,66–0,74 (YouTube cao nhất) so với backlink ~0,22.
  **Nút "nguồn ưu tiên" đã hỗ trợ tiếng Việt (30/4/2026)** — nhưng Chú đã gỡ dòng này 4/10/2026, giữ quyết định đó.
  **Rà site 6/10/2026:** 219 trang, 0 link gãy/tựa trùng/lỗi schema/lỗi hreflang; tươi trung vị 11 ngày. Vấn đề thật là
  **index**: 28/215 URL chưa vào (docs/gsc-status.md 5/10) — 4 trang "đã thu thập, chưa index" (`/thac-voi-nam-ban`,
  `/hoi-nhanh`, `/dac-san-nam-ban`, `/mot-ngay-o-nam-ban`, không trùng, không mỏng), 24 trang "đã phát hiện"/"chưa biết URL"
  có trung vị 2–4 trang link vào (trang đã index: 6); trang chủ không link tới trang nào trong số đó.
  **Đã làm 6/10:** khối "Mới cập nhật" trên trang chủ + 22 link trong câu từ bài đã index tới 13 trang chưa index (chỉ bọc chữ có
  sẵn, mỗi trang nguồn một link mỗi đích, lời đọc không đổi). Không ép link cho `/tuyen-tranh-nam-ban`, `/dau-gia-dat-nam-ban`,
  `/hoi-nhanh`, trang sự kiện (Trung thu, Vu Lan, pickleball) — chưa có câu nào tự nhiên dẫn sang. Đo lại `docs/gsc-status.md` khoảng 20/10.
  **Rà chỉ mục 13/11/2026 (workflow + phản biện, số đo ở scratchpad phiên):** số trang index đi 187/215 (5–7/10) → 160/218 (9/11);
  "đã thu thập – chưa lập chỉ mục" 6 → 37; 33 trang rớt. Kỹ thuật sạch (200, canonical tự trỏ, không noindex, sitemap khớp). Phần rớt dồn vào
  **cụm vườn – cây trồng** (cà phê, bơ, dâu tằm, rau hoa: còn 3/20 URL được index, 6 trang mới chưa hề được thu thập) và **lứa bài đăng tháng 7**
  (rớt 24/42; tháng 8 rớt 2/57; tháng 9–10 rớt 0/50); 32/33 trang rớt gần như không có lượt hiện. Tổng lượt hiện vẫn tăng (801 → 1.301 / 28 ngày).
  Link nội bộ KHÔNG cứu được (đợt 6/10: 10/12 đích vẫn ngoài index). Đợt đổi tựa 26/9 theo Luật 26c: 4/5 trang cũ nay ngoài index — mẫu nhỏ,
  lẫn yếu tố, chưa kết luận; xem lại đầu tháng 12 trước khi áp 26c cho bài khác. **Hoãn mọi gộp trang / 301 / noindex / đổi tựa tới ít nhất một
  tuần sau khi core update tháng 11 xong** (khoảng đầu tháng 12); báo cáo GSC 16/11 và 23/11 coi là nhiễu. Phương án chờ Chú (sau đợt đó): gom
  khối chữ lặp cụm bơ theo bản đồ nhà 26f (bảng ba thang giá chỉ giữ ở `/mua-bo-nam-ban`); nhà của chuyện giấy phép xây dựng là `/xay-nha-o-nam-ban`.
  Đã bỏ: gộp `/mua-dat-co-vuon-bo` với `/mua-dat-co-vuon-ca-phe` (hai câu tra khác nhau), gỡ câu FAQ "cách Đà Lạt bao xa" ở 8 trang.
  **Chẩn đoán "tìm không thấy web" 16–17/11/2026 (Chú hỏi "nam ban cách đà lạt bao xa", "di linh so với nam ban"; 7 góc rà, 5 xong):**
  KHÔNG có lỗi kỹ thuật (10 URL thật: 200, Googlebot = trình duyệt, canonical, robots, sitemap, JS, biến thể URL đều sạch). Nguyên nhân là
  phía Google: index 187 (7/10) → 140/218 (16/11); 41/56 trang "đã thu thập – chưa lập chỉ mục" Google đọc lần cuối tháng 7–8 (đánh giá
  trên bản cũ, không quay lại dù lastmod mới). Mueller 10/11/2026: tỉ lệ lớn trang loại này "usually" là hệ thống chất lượng chưa tin cả site;
  9/11: site mới "busy with content" → "quality over quantity". Tên miền đăng ký 9/6/2026; gần như 0 nhắc tên/link ngoài; kênh YouTube 8
  người đăng ký. Lượt hiện theo tuần đỉnh 447 (17–23/10) rồi tụt còn ~205 từ 31/10 (trước core update); cùng lúc Villas `/ve-nam-ban/`
  (hiện từ ~24/10) đứng trên Panorama ở cụm "nam ban ở đâu / cách Đà Lạt bao xa". 79 % lượt hiện từ Việt Nam; `/en` chủ yếu hiện cho
  người ở Mỹ (không phải lỗi). Câu "di linh so với nam ban", "đức trọng và nam ban": 0 lượt hiện có tên ở cả hai web (gần như không ai gõ);
  `/nam-ban-hay-di-linh`, `-lac-duong`, `-dran`, `/ta-nung-hay-me-linh` ngoài index (đọc lần cuối 31/7–5/9), `-duc-trong`, `-don-duong` còn
  (Google đọc lại 15–16/11) — khác nhau ở lần đọc cuối, không ở chữ (trùng cụm 8 chữ giữa các bài so sánh ≤ 3,2 %). Chưa rà xong: góc
  hướng dẫn mới nhất và góc so sánh sâu (hết hạn mức). Bộ đo mới: `scripts/gsc_sitemaps.py` → `docs/gsc-sitemaps.md` (sitemap Google tải
  lần cuối 13/11, 218 URL, 0 lỗi; 16 trang ưu tiên); dữ liệu mã hoá có thêm `daily`, `countries`, `devices`, `country_pages`.
  Đã chạy `indexnow-all.yml` 17/11 (Bing, Yandex, Naver, Seznam… — Cốc Cốc KHÔNG nhận IndexNow, xem mục 18/11). Việc Chú tự làm + đề xuất chờ duyệt: xem báo cáo lượt 17/11 trong phiên.
  **Soi datnenlamdong.com.vn 17/11/2026 (Chú: "tham khảo cách lên top search của web datnenlamdong của tôi"; 3 góc rà có đối chiếu tài liệu
  Google).** Web tin rao kiểu cũ: 1.490 tin rao, 144 trang danh mục theo từng xã cũ, 52 bài "đất X là gì"; tựa tự gắn "11/2026", H1 tự gắn ngày
  hôm nay, sitemap ghi `lastmod` hôm nay cho mọi trang. **KHÔNG HỌC chiêu nào**: danh mục theo xã làm theo khuôn = doorway; tin rao hàng loạt
  = scaled content; đổi ngày cho trông mới = câu tự kiểm "helpful content"; hồ sơ zotero lấy link = link spam; tên miền trùng từ khoá "hardly
  any effect". Phần dùng được Panorama đã có bản làm thật (nhãn kỳ `data-idx-period`, `pm-updated` khớp `dateModified`, tên cũ kèm mốc
  1/7/2025, bốn bài khu). Chưa đo được web đó đứng top ở câu nào (công cụ tìm của Claude chạy từ Mỹ, không thấy nó ở 4 câu thử) →
  `gsc_queries.py` đã thêm property `sc-domain:datnenlamdong.com.vn` (tự bỏ qua khi chưa cấp quyền; ra `gsc-datnen.md` đã mã hoá).
  Web đó ghi sai: độ cao Nam Ban 1.500 m, cao tốc Tân Phú – Bảo Lộc "hoàn thành năm 2025", "chuẩn bị sát nhập vào Đà Lạt", toạ độ schema
  lệch khoảng 109 km — đã báo Chú, Panorama không sửa, không link sang. Bản yêu cầu "master plan datnenlamdong.vn" (17/11) là việc của
  web khác, làm ở ô riêng.
  **Hẹn đầu tháng 12 (sau khi core update xong ≥ 1 tuần):** (1) thêm vế "tính từ trung tâm Nam Ban (khu thị trấn Nam Ban cũ, từ 1/7/2025 là
  trung tâm xã Nam Ban Lâm Hà) lên trung tâm Đà Lạt" vào câu đáp khoảng cách ở `/dat-gan-da-lat` (hiển thị + schema) — GSC có câu "thị trấn
  nam ban cách đà lạt bao nhiêu km" (Panorama vị trí 10,3 ở trang này; Villas 6,8); không đổi câu hỏi, không thêm FAQ; (2) mô tả + câu thân
  bài `/dat-nam-ban-gia-re`, `/dat-gan-da-lat`, `/mua-dat-nam-ban-500-trieu-1-ty` còn ghi số tháng 10 (3,43 / 1,47) trong khi kỳ chính đã
  sang tháng 11 (đủ 4/4 ô) — cập nhật một lượt, quét cả llms/feed (Luật 11); (3) đưa `/do-cao-nam-ban`, `/nam-ban-co-sap-nhap-da-lat`,
  `/duong-di-nam-ban` (ba trang sửa đúng các số sai đang lan trên mạng, đều ngoài chỉ mục) vào danh sách Chú bấm "Yêu cầu lập chỉ mục";
  (4) xem GSC có câu "xã Đông Thanh / Mê Linh / Gia Lâm" không — có lượt hiện mà vị trí trên 10 thì thêm tên đủ "xã Đông Thanh (huyện
  Lâm Hà cũ)" vào câu đáp FAQ "… có thuộc xã Nam Ban Lâm Hà không?" sẵn có; không có số thì thôi. Khoá tựa 12 trang hết hạn (Index, cụm
  26c, ven Đà Lạt, cần kiểm tra gì) đã gia hạn tới 15/12/2026, tựa lưu đã đổi sang "Nam Ban Panorama" (chỉ khác tên, H1 giữ nguyên).
  **Chờ Chú — Index đếm tin cũ của datnenlamdong:** mốc nền "648 tin còn đang rao" (15/11) có 217 tin (33 %) từ web này; đối chiếu sitemap của
  nó, 85 % tin trên bốn trang danh mục Nam Ban/Đông Thanh/Mê Linh/Gia Lâm đăng từ trước 11/2025 (95 % trước 5/2026). Bảng tháng KHÔNG
  dính (tin không ngày không vào bảng tháng); dính: số tin còn đang rao, khoảng p10–p90 mục 03, câu "phần mười rẻ nhất" ở `/dat-nam-ban-gia-re`.
  Đề xuất: `aggregate.py` đọc tháng đăng từ sitemap của nguồn này, bỏ tin quá 12 tháng khỏi mốc nền (không đụng `crawl.py`).
  **Đo truy xuất AI + rà "trả lời ngay" 17–18/11/2026 (Chú: "tối ưu aeo seo geo theo các cách mới nhất", "coi chừng lan man").**
  (1) **Đo truy xuất:** 25 câu người ta thật sự gõ (từ GSC) chạy qua công cụ tìm của trợ lý AI (máy ở Mỹ, không phải Google VN): Panorama
  có trong kết quả tự nhiên 0/25. Lọc theo tên miền thì chỉ mục của công cụ đó chỉ giữ 6/218 trang (`/nam-ban`, `/namban-index`,
  `/ca-phe-nam-ban`, `/living-in-nam-ban`, `/en`, `/en/long-term-rental-nam-ban`), bản cũ (Index còn số tháng 9). 20/25 câu vắng vì trang nhà
  chưa vào chỉ mục (lỗi truy xuất), 5/25 trang nhà có trong chỉ mục mà không được chọn. Khi lọc tên miền, công cụ trích Panorama ĐÚNG (25 km,
  45 phút, 19–21°C, 800–1.000 m) → chữ đọc được, thua ở bước vào chỉ mục, cùng gốc với chuyện Google (site mới, ít được nhắc tên ngoài).
  Thứ đang được trả thay chỗ Panorama: "thị trấn Nam Ban thuộc huyện Lâm Hà" (thì hiện tại), khoảng cách đoán "30–40 km", chùa Linh Ẩn
  "ở Đà Lạt", "lên Văn phòng đăng ký đất đai huyện Lâm Hà". **Hệ quả: hub `/nam-ban` là trang AI đang đọc thay cho cả site** — mỗi dòng mô tả
  trên hub phải tự đứng được khi bị trích rời. Đã sửa dòng "Chưa. Hai xã riêng từ 1/7/2025…" (bị trích nhầm hai lần, một lần đem đáp câu
  "sáp nhập Đà Lạt") thành "Nam Hà chưa sáp nhập vào Nam Ban: hai xã riêng…"; quét 5 hub: còn 0 dòng mở đầu bằng đáp trần ("Chưa.", "Có."…).
  Dòng mô tả mới trên hub: luôn có chủ ngữ.
  (2) **Rà trả lời ngay 21 trang nhiều lượt hiện nhất:** 15 đạt, 4 bỏ qua (đang thắng / bài kể chuyện / đã hẹn tháng 12), 2 đề xuất thêm một
  câu (`/len-lam-dong-nen-song-o-dau`, `/nen-xem-khu-nao-o-nam-ban`) — cả hai BỊ BÁC ở vòng kiểm chéo (lặp ý ngay câu sau, trang ngoài chỉ
  mục nên không đo được, câu "Tà Nung, Lạc Dương, Lâm Hà" viết ở thì hiện tại). KHÔNG sửa. Đừng mở lại đợt "thêm câu trả lời đầu trang".
  Để ngỏ: FAQ #1 của `/len-lam-dong-nen-song-o-dau` còn gọi "vùng ven như Tà Nung, Lạc Dương, Đức Trọng, Lâm Hà" theo tên trước 1/7/2025.
  (3) **Sửa dữ kiện:** "khu bảo tồn rừng … không xây được nhà / không được xây nhà" (câu tuyệt đối, đã bị gỡ ở `/len-tho-cu` 13/10) còn sót ở
  TLDR `/quy-hoach-2050` và og/twitter description `/ban-do-quy-hoach-nam-ban` → "khu bảo tồn và kinh tế dưới tán rừng … về nguyên tắc không
  phát triển đất ở". (4) **IndexNow:** `indexnow.yml` giờ báo cả trang đã xoá, bỏ khuôn `_*.html` + trang noindex, `en/index.html` báo đúng
  `/en` (trước báo nhầm `/en/index`); `site-sync.yml` (trước là `home-latest.yml` + `hub-news-sync.yml`) tự báo IndexNow sau khi bot đẩy (commit của bot không kích
  `indexnow.yml`). `indexnow-all.yml` chỉ chạy tay sau thay đổi lớn toàn site. (5) **Số đo mới:** `gsc_queries.py` đọc thêm lượt hiện theo
  trang ở tab Hình ảnh, tìm kiếm đa phương thức (`type: webMultimodal` — Lens, Circle to Search) và tách câu có / không có tên thương hiệu
  (`brandedClassification`; property nhỏ có thể chưa có dòng) — đều trong JSON mã hoá. (6) **Chú tự làm (đã gửi từng bước):** Bing Webmaster
  Tools nhập từ GSC + xem AI Performance / Topics (Copilot neo vào chỉ mục Bing — đây là cửa truy xuất AI lớn nhất còn bỏ ngỏ); công tắc
  Search generative AI = Include; thêm "platform property" YouTube + Instagram trong Search Console (có từ 29/7/2026). Không làm: token từ
  chối huấn luyện AI, llms mới, schema thêm, trang theo biến thể câu hỏi.
  **Rà 7/10/2026 (đã đọc nguồn gốc):** (1) Google sửa trang "Using generative AI content" 1/10/2026: phải tự kiểm từng
  dữ kiện kể cả title, description, schema, alt; nên cho người đọc biết bài được làm thế nào; rater chấm thấp nội dung "ít công,
  ít mới, ít giá trị" (QRG 4.6.5–4.6.6). Site CHƯA có trang "Về Panorama" công khai (`demo-ve-panorama` noindex, chưa duyệt) —
  đề xuất chờ Chú. (2) Mueller 7/9/2026: Google có thể "mất niềm tin" cả site vì nhiều trang ít giá trị, hồi lại mất nhiều tháng →
  ưu tiên làm dày bài đang có (ảnh tự chụp, số có nguồn) hơn đẻ trang mới. (3) Spam update 24/9 vẫn chạy (Google hẹn ≤ 2 tuần);
  Gemini 3.8 vào AI Mode; Search Console có báo cáo AI toàn cầu + thử "AI Contribution" trả tiền nhà báo (chọn lọc). (4) Search
  Profiles (Discover) chỉ ở Mỹ, ngưỡng 10.000 người theo dõi (Google hạ từ 100.000 ngày 16/9/2026) — chưa áp. (5) Copilot neo vào chỉ mục Bing (câu "ChatGPT tìm nguồn
  qua Bing" chưa có nguồn gốc: OpenAI chỉ nói ChatGPT search dùng "nhà cung cấp tìm kiếm bên thứ ba") → Bing Webmaster Tools
  (có báo cáo AI Performance từ 2/2026) đáng làm; site chưa có meta/file xác minh Bing trong repo (có thể Chú xác minh bằng
  nhập từ GSC). (6) Cốc Cốc nhận sitemap qua dòng `Sitemap:` trong robots.txt — đã có, không cần console. (7) Kỹ thuật đo 7/10:
  215/215 URL sitemap trả 200 trên web thật; LCP lab 0,3–2,0 s (điện thoại chậm), CLS ~0; favicon Google đã nhận; prefetch
  (speculationrules) đã có trong `panorama-utils.js`; schema Article bổ sung `image` (24 bài) + `mainEntityOfPage` (12 bài);
  ảnh/audio/video được lưu đệm 1 ngày (`vercel.json`); chữ ký chân trang đạt WCAG. Nút VI/EN trang chủ tương phản 1,79 — chờ Chú.
  **Phiếu Villas "Chuẩn Google & AI 2026" (5/11/2026) — đã rà trên repo, Chú giao "đọc kỹ, học hỏi, rà lại để làm":**
  (1) AI Overviews/AI Mode đòi thêm công tắc Search Console → Settings → **Search generative AI** ở Include/Inherit (mặc định Include;
  để Exclude thì biến mất khỏi AI mà web không báo gì) — Chú kiểm. Trang riêng cho từng biến thể câu hỏi / truy vấn fan-out để thao
  túng = scaled content abuse → dòng "mỗi câu hỏi nhỏ một trang" ở trên chỉ áp khi câu đó là câu thật, chưa có nhà; không đẻ biến thể.
  (2) **Ngày:** `gen_feed.py` lấy `pubDate` = `datePublished` (trước 5/11 lấy ngày commit git → 110 bài cùng 12/10/2026), bỏ trang
  noindex khỏi feed; sitemap mỗi URL đúng MỘT `lastmod` (đã gỡ 8 dòng thừa), `lastmod` = ngày `dateModified` (đo 5/11: 0 lệch).
  **Chỉ đổi `dateModified` khi sửa thân bài, dữ liệu, schema hoặc link** — không đổi khi chỉ sửa CSS, khuôn, chân trang. Đợt 3/11
  (59 trang cùng `dateModified` 10:00) phiếu nghi nâng ngày giả — đã so từng trang với bản trước đợt: cả 59 đều có sửa dữ kiện thật
  (1–1.282 chữ) → GIỮ, đừng trả ngày. (3) Trang chủ từng có hai khối Organization cùng `@id` — đã gộp làm một (5/11).
  (4) IndexNow đã có (file khoá ở gốc + `indexnow.yml`); phiếu báo "không thấy" vì không biết tên file. Bing: repo chưa có
  `msvalidate.01` / `BingSiteAuth.xml` — Chú kiểm Bing Webmaster (nhập từ Search Console). (5) Googlebot đọc tối đa 2 MB HTML chưa
  nén mỗi URL (trang nặng nhất 84,6 KB). "Read more" nhảy đoạn cần nội dung mở sẵn: câu trả lời, bảng số, FAQ không đặt trong
  `<details>` đóng (đo 5/11: chỉ 3 hub dùng `<details>` cho danh sách link — đúng). (6) Tín hiệu từ chối huấn luyện AI (Google hỗ
  trợ 2027): KHÔNG đặt. (7) **KHÔNG làm** P-3 nút/link "nguồn ưu tiên". 5/11/2026 em vẽ thử một dòng chữ trầm (dưới câu dẫn
  `/nam-ban-co-gi-moi`, dưới dòng ký tên `/namban-index`) — Chú xem: **"người đọc thấy cái này như spam"** → không gắn ở bất cứ
  dạng nào (dòng chữ, nút Google, link sâu). Đừng đề xuất lại, kể cả khi ô khác gửi phiếu.
  (8) **P-1 tác giả — Chú chốt 5/11/2026: KHÔNG ghi "tôi viết"/tên tác giả dưới mỗi bài ("phèn quá").** Làm ngầm đúng luật:
  mọi đối tượng Person `#founder` trong JSON-LD (608 chỗ, 212 trang) có thêm `"url"` trỏ về trang có tên + ảnh Chú —
  `/trao-doi` (trang vi) hoặc `/en/trao-doi` (trang ngoại ngữ); `@id #founder` GIỮ NGUYÊN (Villas, GreenSpacers `sameAs` tới
  chuỗi này). Không đổi `dateModified` vì đổi này không phải sửa nội dung. **CẤM** giấu chữ bằng CSS/JS để chỉ máy thấy (hidden
  text / cloaking — vi phạm chính sách spam). Bài mới: khuôn `_mau-bai-viet.html` đã có `url`, chép theo. Muốn hiện tên kiểu báo
  (ký tên cuối bài) thì hỏi Chú trước.
