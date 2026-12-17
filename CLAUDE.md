# CLAUDE.md — Namban Panorama

Hướng dẫn vận hành cho Claude (tự nạp mỗi phiên). Đọc hết trước khi làm.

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

**TIN CÓ BÀI NHÀ → VÀO BÀI NHÀ, KHÔNG VÀO `/nam-ban-co-gi-moi` (Chú chốt 2/10/2026).** Ca thật: thông báo sân bay
Liên Khương thôi đọc loa gọi khách (1/10–1/11/2026) — Chú: "đưa vào bài viết liên quan tới sân bay, không phải mục Nam Ban có
gì mới". Tin vận hành của một chủ đề đã có bài riêng (sân bay, cầu Tổng Đội, hồ Tròn…) thì thêm mục/FAQ/nguồn vào bài đó và
hàng đợi MXH (`key` riêng, `full:false`). `/nam-ban-co-gi-moi` chỉ nhận tin về chính xã Nam Ban (xã làm việc, dự án, quy hoạch,
đời sống trong xã). Phân vân thì hỏi.
**Bổ sung 14/12/2026 (Chú: "Nam Ban có gì mới phải cập nhật giải pick chứ"):** sự kiện do chính UBND xã tổ chức (giải thể thao, lễ, chương trình
của xã) mà chủ đề đã có bài nhà → làm CẢ HAI: mục/FAQ trong bài nhà + mục tin trên `/nam-ban-co-gi-moi` dẫn về bài nhà. Luật "không vào trang tin"
chỉ áp cho tin vận hành của một chủ đề (sân bay đổi lịch, cầu, hồ…), không áp cho việc của xã. Có bài viết tay trong hàng đợi thì mục tin gắn `data-social="no"`.

**KHỐI "NAM BAN CÓ GÌ MỚI" TRÊN HUB `/nam-ban` TỰ SINH (Chú gật 3/10/2026).** `/nam-ban-co-gi-moi` là nguồn,
`/nam-ban` hiện 3 mục đầu. `tools/sync-hub-news.py` ghi HTML tĩnh giữa marker `HUB-NEWS:START/END` (đừng sửa tay),
bump `dateModified` + `lastmod` sitemap của `/nam-ban`; workflow `site-sync.yml` tự chạy khi trang tin đổi trên `main`.
Mỗi mục hiện ngày + tiêu đề + link bài nhà (không có thì dẫn về trang tin); muốn thêm một dòng mô tả ngắn thì gắn
`data-hub-sum="…"` vào `.tl-item` đó. Bài rời khối tin mà hub không còn link nào khác → đưa vào nhóm cố định phù hợp
(đã làm 3/10 cho sân bay, cầu Tổng Đội, cà phê và AI) để hub không mất link.
**HUB `/nam-ban` BỐ CỤC B (Chú chốt 3/10/2026):** mỗi nhóm 3 bài lớn (flagship, chọn theo vai: hiểu → tự đặt mình vào →
góc nhìn riêng) + vài bài nhỏ + phần còn lại trong `<details class="more">` "Thêm N bài · …". Link trong `<details>` nằm sẵn
trong HTML (không JS) — đủ 88 link / 78 URL như trước. So sánh & câu hỏi hiện đủ 6. Ba bài hồ thuộc Vùng đất, không thuộc
Con người. Không bài nào hiện hai lần ở phần nhìn thấy (`/nam-ban-co-dang-song` đã là "Nên đọc trước"). Đổi bài lớn = quyết
định biên tập, hỏi Chú; thêm bài mới vào hub thì đưa vào `<details>` của nhóm, đừng đẩy lên hàng lớn.
**HUB `/dau-tu` — KHÓA 4/10/2026 (Chú gật live):** 5 mục theo thứ tự ra quyết định: 01 Thị trường & dữ liệu · 02 Quy hoạch &
không gian · 03 Hạ tầng & kết nối · 04 Giá vốn, pháp lý & dòng tiền · 05 Đọc một thương vụ (kết bằng dòng dẫn "Về Đất →").
Mục 04 đi **giá mua → chi phí (chi phí đất đai, chuyển mục đích, san lấp/hạ tầng) → "Sau giá vốn · khai thác và dòng tiền"**;
khối "Rủi ro không nằm ngoài bài toán giá vốn" nằm ngay sau 04. Không thêm mục, không thêm bài "rủi ro", không đặt form —
khối Trao đổi gửi thẳng Zalo; khối Brief giữ như `/nam-ban`, `/dat`. ItemList = các bài trong 5 mục, đúng thứ tự trên trang
(33 bài từ 14/12/2026: thêm `/kinh-doanh-bat-dong-san-nam-ban` vào `<details>` mục 04 ngày 20/10, `/deo-ca-nam-ban` vào `<details>` mục 03 ngày 14/12); link trong khối trả lời nhanh đầu trang KHÔNG tính.
**Khối trả lời nhanh (Chú duyệt 20/10/2026):** H2 "Đầu tư bất động sản ở Nam Ban là làm gì?" + "Nếu hỏi nhanh" + 5 bước, đặt giữa câu mở
đầu và "Đọc theo thứ tự"; không phải chương (không `.hgroup`, không `.heye`), CSS riêng trong `<style>` của trang. Đừng thêm khối thứ hai.
**Sổ chờ:** Luật Kinh doanh BĐS (sửa đổi) đang trình Quốc hội (NQ 184/NQ-CP 9/7/2026) — thông qua thì xem lại 3 câu về môi giới ở
`/kinh-doanh-bat-dong-san-nam-ban` (thân bài, mục "Mỗi cách cần gì", FAQ #2).
**Cụm "đất Nam Ban có rủi ro gì" — ĐỂ YÊN (Chú chốt 4/10/2026):** `/truoc-khi-xuong-tien` đứng đầu kết quả thường, AI Overview
trích nó và `/tiem-nang-dau-tu`. Không đổi tựa, không thêm FAQ, không mở `/dat-nam-ban-co-rui-ro-gi`. Đừng sửa thứ đang thắng
chỉ vì AI viết sai một câu (vd "thị trấn Nam Ban" là AI chép từ báo ngoài).

**MẠNG XÃ HỘI (Facebook / Instagram / Threads) — ƯU TIÊN TIN MỚI (Chú chốt 27/9/2026).** Hàng đợi
`data/fb-queue.json`, thang `priority`: **0 = sự kiện / tin mới trong tuần** (mỗi mục mới của
`/nam-ban-co-gi-moi`, bài sự kiện như Trung thu, mưa lũ, sân bay…) · 1 = tin cập nhật · 2 = bài nền
về Nam Ban · 5 = còn lại. **Mỗi lần thêm mục tin mới vào `/nam-ban-co-gi-moi` hoặc đăng bài sự kiện →
thêm luôn một mục `priority: 0` vào hàng đợi** trong cùng commit. Trang đã từng đăng (bài sân bay,
chính trang `/nam-ban-co-gi-moi`) mà có tin mới thì thêm **mục mới có `key` riêng** (`<slug>#<ngày>-<chủ đề>`),
`full: false`, câu mồi `message` + bản Threads `threads` viết tay (≤ ~440 ký tự, link tự nối). Không có
`key` thì bộ đánh dấu khớp theo slug, trúng mục cũ đã đăng → **mục mới đăng lặp mỗi ngày** (lỗi đã vá
27/9/2026 trong `fb-post.py` + `apply-mark.py` + `social-post.py`). Ảnh og của bài có chữ cũ/sai thì khai
`image` riêng cho mục đó. Chạy khô được: `FB_DRY_RUN=1 python3 tools/fb-post.py`,
`PLATFORM=threads SOCIAL_DRY_RUN=1 python3 tools/social-post.py`.
**NHỊP 5 NGÀY MỘT BÀI + TỰ CHỌN BÀI (Chú chốt 26/11/2026: "auto 5 ngày đăng 1 bài trên facebook, instagram và thread, ưu tiên các
bài có tính chất thời điểm mới nhất").** Lý do: 62 mục viết tay đăng hết 20/11 thì ba kênh đứng im. Luật ở `tools/social_auto.py`,
dùng chung cho ba kênh: (1) **bắt kịp** — bài đã lên kênh khác trong 5 ngày mà kênh này chưa có thì đăng luôn (ba kênh cùng bài, kênh
hỏng một hôm thì hôm sau tự bù); (2) **nhịp** — kênh đăng lần cuối chưa đủ 5 ngày (giờ VN) thì thôi, trừ mục viết tay có `"now": true`
(tin gấp) hoặc bấm chạy tay (workflow đặt `SOCIAL_FORCE=1` — bấm nút là đăng ngay); (3) mục viết tay trong hàng đợi đi trước theo
`priority`; (4) hết mục viết tay thì **tự chọn**: A tin xã ≤ 14 ngày trên `/nam-ban-co-gi-moi` (chưa lên mạng theo khoá tin) → B Index
sang kỳ tháng mới (số từ `tools/idx-live-state.json` + đoạn đầu khối "Tín hiệu thị trường … tháng M/YYYY") → C bài đăng ≤ 30 ngày chưa
lên mạng → D bài đúng mùa (dict `SEASON`; xen kẽ, không hai lượt liền) → E bài chưa từng đăng, mới sửa trước. Câu mồi tự chọn lấy ô
"Trả lời nhanh"/"Nếu hỏi nhanh" của bài (không thì mô tả trang), `full: false`, `key` `<slug>#auto` / `<slug>#mua-YYYY` / `<slug>#<ngày tin>-tin-…` / `namban-index#ky-YYYY-MM`.
Phiếu đánh dấu mang nguyên mục, `apply-mark.py` chèn vào hàng đợi lúc ghi dấu. Cron giữ hai lượt/ngày (Facebook 03:30 + 12:30 UTC,
Instagram + Threads 04:07 + 13:07 UTC) nhưng **GitHub chạy lịch repo này trễ 7–10 giờ** (đo 30 lượt 11–25/11: lượt 03:30 chạy 17:41–20:59
giờ VN, lượt 12:30 chạy 1:21–5:38 sáng) → bộ chọn chỉ đăng trong **7:00–22:00 giờ VN** (`POST_HOURS`), lượt đêm tự bỏ. Bài cố ý không tự đăng nằm ở `NO_AUTO` (báo cáo quý còn số cũ, bài nêu tên cơ sở kinh doanh, lô cụ thể giá cũ…) —
bài mới có vấn đề tương tự thì thêm vào đó. **Vá sau phản biện 27/11/2026** (3 góc soi, mô phỏng tới 12/2027, 0 bài trùng): mục tự chọn của kênh
khác KHÔNG bao giờ thành "mục viết tay" (quá 5 ngày thì bỏ, không đăng bù bài cũ) · khoá không gắn ngày chọn (`<slug>#auto`, mùa `<slug>#mua-YYYY`)
nên cron trễ qua nửa đêm không sinh hai khoá · hai workflow `checkout ref: main` (đọc hàng đợi mới nhất) · trang có mục viết tay đang chờ hẹn thì
bộ tự chọn bỏ qua · tin xã: đăng tin này không chặn tin khác, tin mời/dự báo chỉ trong 3 ngày, cửa sổ 14 ngày, `data-social="no"` trên `.tl-item`
để loại, câu nhắc sang bài khác bị bỏ · bài theo mùa chỉ đi nhóm D và năm sau chỉ đăng lại khi trang đã sửa · chốt câu mồi `good()`: bỏ "bài này",
câu mở bằng chữ thường, giá/m² ở trang không LIVE, mốc "tính tới / giá … ngày" cũ hơn 120 ngày · Threads có tựa, không cắt mất ý đã hứa ("bốn điểm")
· câu mồi Index không đưa số "tin còn đang rao" (đang lẫn tin cũ, chờ Chú), từ kỳ 2027 dùng ảnh không in năm. Xem trước bằng `python3 tools/social_auto.py [YYYY-MM-DD]`. Luật "thêm mục `priority: 0`
trong cùng commit" ở trên **không còn bắt buộc** (tin ≤ 14 ngày tự vào); vẫn viết tay khi muốn câu mồi riêng hoặc tin gấp (`now`).
**CHIẾN DỊCH MẠNG XÃ HỘI 60 NGÀY 11/12/2026 – 8/2/2027 (Chú giao 10/12/2026: "nghiên cứu và làm tất cả mọi cách để fb được viral,
chiến dịch 60 ngày, lâu lâu đăng xen kẽ"; Chú gật quán cà phê/món ăn và loạt "Nam Ban xưa và nay" bằng ảnh cũ của Chú).** Facebook là
kênh riêng, không chỉ đăng lại bài web. Lịch ở `tools/social-campaign/campaign.py` (PLAN + CARDS): 49 bài `camp: true` trong hàng đợi
(ảnh · câu hỏi thật cho cộng đồng · đời sống · 8 thẻ số 1080×1350 · 8 video dọc 9:16 từ ảnh), chữ ngắn, không link trên bài (thẻ số có link
nguồn ở comment); 11 ngày trống = ngày bài web tự chọn chen vào (trong khoảng chiến dịch nhịp bài web nới còn 3 ngày). Mỗi kênh tối đa
một bài/ngày, bài chiến dịch trễ quá 1 ngày thì bỏ. Ảnh chỉ dùng tấm đã biết chụp ở đâu; dữ kiện chỉ lấy từ bài đã kiểm; KHÔNG xin
like/share/tag (Meta hạ phân phối "engagement bait"), chỉ hỏi câu thật. Ảnh mạng xã hội là JPEG ở `images/social/` (Instagram không nhận
webp), video ở `video/social/` (Facebook `/videos` → Reels; Instagram REELS; Threads VIDEO; lỗi thì tự lùi về ảnh bìa). Sửa lịch: sửa PLAN →
`campaign.py assets` (cần Pillow, ffmpeg, Playwright; máy không tải được font thì đặt `FONT_ROUTE`) → `campaign.py queue` (mục đã lên một
kênh thì không đổi chữ). Số đo: `tools/social-stats.py` + workflow `social-stats.yml` mỗi thứ Hai ghi `docs/social-stats.md`.
Không xoá bài cũ trên Trang (xoá không làm tăng tiếp cận). Phần chỉ Chú làm được: chia sẻ về trang cá nhân + vào nhóm Lâm Hà/Đà Lạt,
trả lời bình luận trong giờ đầu, gửi ảnh cũ cho loạt "xưa và nay".
**THEO DÕI NGUỒN TIN LIÊN TỤC (Chú giao 2/12/2026: "cập nhật liên tục tất cả cho web theo các link này" — cổng xã, trang du lịch 360 của xã, namban.vn).**
`tools/source-watch.py` + workflow `source-watch.yml` (mỗi ngày, không tốn token): đọc trang danh sách, tin mới lưu vào `tools/source-watch/inbox/`
(không lên web). **Cổng xã và mọi trang `*.lamdong.gov.vn` (IP 14.225.40.38) chặn máy ở nước ngoài** — cả máy GitHub lẫn phiên Claude đều
"Network is unreachable" (đo 2/12/2026) — nên đọc thêm Báo Lâm Đồng (sitemap bài theo ngày, lọc đường dẫn có `nam-ban`, `thac-voi`…).
namban.vn là blog cá nhân, có lỗi dữ kiện (ghi "thác Voi Đà Lạt", có bài quảng cáo cửa hàng): chỉ là radar đề tài, KHÔNG chép, KHÔNG dẫn
làm nguồn. Phiên Claude theo lịch **"Cập nhật tin Nam Ban từ nguồn"** (thứ Hai + thứ Năm 16:41 giờ VN, mỗi lần một phiên mới) đọc inbox, lọc
theo luật ở đây, đưa tin vào bài nhà / `/nam-ban-co-gi-moi`, rồi `python3 tools/source-watch.py --done <file>`; đề tài chưa có nhà ghi vào
`docs/de-tai-tu-nguon.md`, không tự viết bài mới. Tin Chú dán tay vẫn làm như cũ. Đã bỏ 2/12 theo luật "không đăng mọi tin của xã":
ngày hội Đại đoàn kết thôn Chi Lăng 14/11, chuyến thăm của ActionAid + EAA 1/12 (chỉ là tham quan, chưa có dự án), tin tuyển dụng của
một quán cà phê ở Gia Lâm (quảng cáo cơ sở kinh doanh, có SĐT người khác).
**Nâng bộ đọc 16/12/2026 (Chú: "viết code lấy các thông tin mới nhất trên baolamdong.vn và lamdong.gov.vn liên quan đến web mình").** Báo Lâm Đồng
lọc hai tầng: (1) đường dẫn có địa danh trong vùng (`match`, chặn "viet-nam-ban…"); (2) đường dẫn có chủ đề Panorama theo dõi (`match_topic`: đất đai,
quy hoạch, cao tốc, sân bay, cà phê, EUDR, OCOP…). Cả hai tầng đều kiểm tựa + 6.000 ký tự đầu thân bài phải có địa danh trong vùng (`KEEP`), riêng tầng 2
được nhận thêm khi tựa có "Lâm Đồng" và chủ đề là đất đai/hạ tầng lớn/EUDR (`topic_core`); bỏ tin giá cà phê hằng ngày, thời tiết, quảng cáo nhà đất,
bô xít. Inbox ghi thêm dòng `match:` (tầng · địa danh khớp). Chạy tay đọc lùi: `--backfill N`. **lamdong.gov.vn và cổng xã: máy GitHub lẫn máy phiên Claude
vẫn "unreachable", nhưng công cụ WebFetch của phiên Claude đọc được (kiểm 16/12/2026)** → hai cổng này do phiên theo lịch đọc bằng WebFetch (`CLAUDE_ONLY`
trong script; prompt lịch đã ghi). Lượt 16/12 (14 ngày, 2.002 bài): đưa vào bài nhà tin 275 hồ sơ đất bị rút ở xã (`/thu-tuc-len-tho-cu-nam-ban` + trang tin),
tiến độ hai cao tốc tới 9–10/12 (`/duong-di-nam-ban`), hệ thống dữ liệu EUDR cà phê của tỉnh 15/12 (`/ca-phe-nam-ban-ai`); bỏ OCOP xã khác (Luật 23).
**BRIEF NAM BAN GỬI ZALO — MỖI THÁNG MỘT ẢNH (Chú giao 4/12/2026: "auto mỗi tháng thiết kế cái này để gửi zalo"; cùng ngày Chú chọn bản một trang: "dùng cái này").** `tools/brief-zalo/make.py <YYYY-MM>` ra `brief-zalo/<YYYY-MM>.png`, 1080×1920, nền giấy, Fraunces + Be Vietnam Pro: 01 lời đầu tháng · 02 mặt bằng giá · 03 quy hoạch, hạ tầng, pháp lý · 04 đáng chú ý. Bộ vẽ tự co chữ cho vừa (bản Chú chọn chạy ở khoảng ×0,8); dưới ×0,6 thì báo lỗi (bớt mục). Đừng tách lại hai ảnh, đừng phóng chữ. Số giá KHÔNG gõ tay: đọc `data/index/monthly.json`, so tháng trước theo luật Index (lệch dưới 3 % "đi ngang"); loại dưới 20 tin ở một trong hai tháng thì **để trống ô so sánh** (Chú bỏ chữ "ít tin, chưa so" 4/12/2026); luôn ghi "giá rao, chưa phải giá chốt". Loại nào Chú cấp khoảng giá thực địa thì ghi vào khoá `thuc_dia` của JSON tháng (vd tháng 11/2026: lô view hồ, đồi **3,5–3,9 triệu/m²**, Chú cấp 4/12) — dòng đó in khoảng giá ấy, ghi "ghi nhận thực địa" ở dòng phụ và chú thích, không gán cho Index. Chữ biên tập ở `tools/brief-zalo/<YYYY-MM>.json`: lời đầu tháng lấy từ khối "Tín hiệu thị trường … tháng M" của Index (ghi rõ là quan sát thực địa; câu "nhà xây sẵn đi nhanh hơn đất" Chú bỏ khỏi bản tháng 11), mục tin chỉ lấy dữ kiện đã kiểm trên site, mỗi mục một dòng có ngày; cụm hay vỡ dòng ("sân bay", "hoàn chỉnh", "cuối tháng") nối bằng `\u00a0`. Phiên Claude theo lịch **"Brief Nam Ban hằng tháng"** (9:23 ngày 2 mỗi tháng, giờ VN) viết JSON tháng trước, vẽ, kiểm ảnh, đẩy lên `main`, báo Chú link ảnh. Không CTA, không SĐT trong ảnh.
**FACEBOOK + TIKTOK TRÊN WEB — KHÔNG ĐẶT (Chú chốt 10/12/2026: "tôi quyết định không để fb và tiktok nữa, bỏ").** Đã thử nút ở chân trang chủ và hàng biểu tượng ở menu điện thoại (9–10/12), gỡ cả hai. Đừng đề xuất lại; liên kết các kênh chỉ còn trong `sameAs` của schema.
**APP BẢN ĐỒ LÔ ĐẤT + GIÁ — LÀM BÊN VILLAS (Chú chốt 9/12/2026: "đã chốt làm bên web villas").** Chú muốn một app bản đồ có vị trí, giá từng lô ở Nam Ban, tự nhập tay. Đây là công cụ mua bán nên thuộc vai Villas; ô Panorama KHÔNG dựng. Gợi ý đã trình: app web cài lên màn hình (PWA), nền OpenStreetMap, dữ liệu từ Google Sheet Chú nhập; lô người khác chỉ hiện vùng gần đúng, giá ghi "giá chào" + ngày, không gọi là giá thị trường (giá thị trường là Nam Ban Index). Panorama chỉ góp lớp "hiểu vùng" nếu ô Villas xin (ranh xã, địa danh, số Index).
**Đính chính bài ĐÃ ĐĂNG (thêm 10/10/2026, ca thật: xã sửa số thu ngân sách sau khi bài đã lên 3 kênh):** workflow
`social-fix.yml` (bấm tay; `tools/social-fix.py`). Facebook sửa thẳng đúng một câu (`fb_find` → `fb_replace`); không
đọc/sửa được thì trả lời dưới bài. Instagram, Threads: API không cho sửa chữ → trả lời dưới bài (`reply`). KHÔNG xoá bài,
KHÔNG đăng bài mới. Luôn chạy `dry_run=true` trước (đọc bài thật, báo câu cũ có mấy lần). Chống trả lời trùng hai lớp:
dấu `fix_fb/fix_ig/fix_threads` trong hàng đợi (workflow luôn đọc main mới nhất) + đọc trả lời đang có dưới bài. Kết quả
đọc qua annotation check-runs (`gh api repos/.../check-runs/<job>/annotations`) vì log thô không đọc được từ phiên Claude.
Instagram của Panorama là **@namban.panorama** (có dấu chấm); Threads và Trang Facebook là @nambanpanorama.
**Bài Facebook đăng `full` (nguyên bài) thì `fb_find` phải là câu trong THÂN BÀI tại commit lúc đăng, không phải câu mồi
`message` (vấp 4/11/2026: chạy khô báo "câu cũ 0 lần" vì tìm câu mồi; lấy câu từ `git show <commit lúc đăng>:<slug>.html`
mới ra "1 lần"). Mục trong hàng đợi phải có `key` thì workflow mới tìm được (mục cũ không `key` → thêm `key` = slug trước).
Đã đính chính 4/11/2026: bài `thi-truong-dat-nam-ban-2026` (số tháng 9 chưa lọc 4,06/2,33/1,37/3,16) trên cả 3 kênh.

**PHIẾU TỪ Ô CONTENT — Ô CODE LÀ CHUẨN (Chú chốt 27/9/2026: "ô này sửa hàng ngàn lần nên cứ ô
code này mà làm; bên ô kia góp ý đúng thì làm, không thì không sửa").** Ô content (các "cháu" viết
phiếu) không thấy hết hiện trạng repo. Trước khi thi công một phiếu: kiểm từng giả định trên repo
thật (link đã có chưa, chuỗi cũ còn không, số đếm có đúng không, nguồn có khớp không). Đúng → làm
nguyên văn. Sai → không làm, báo lại lý do bằng số đo. Ô content phải ghi **"hiện trạng đã kiểm tại
commit …"** ở dòng đầu phiếu, và **mỗi chủ đề chỉ một phiếu đã chốt** (không phiếu chồng phiếu).
**Link trong thân bài:** mỗi trang một link cùng đích, chữ trên link là cụm danh từ tả bài đích
(không "đây", "xem thêm", "tại đây" — rà 27/9: còn 0). **Trang sống** (`/nam-ban-co-gi-moi`, các hub)
được miễn luật một link: mỗi mục tin dẫn về bài nhà của nó, hai mục cùng nói một chuyện thì hai link.

### GITHUB TỰ LÀM SAU MỖI PUSH — PHIÊN CLAUDE KHỎI CHẠY TAY (Chú giao 17/12/2026: "viết code cho github… để claude đỡ tốn token")
Sửa bài chỉ cần: **sửa HTML + `dateModified` (+ llms nếu đổi dữ kiện) → `check-title-locks.py` → push.** Phần còn lại GitHub tự làm:
- **`site-sync.yml`** (một workflow, một commit; thay `search-indexes.yml`, `home-latest.yml`, `hub-news-sync.yml`): hub `/nam-ban` 3 tin mới,
  khối "Mới cập nhật" trang chủ, `sync-updated-date.py`, **`tools/sync-lastmod.py`** (lastmod sitemap tiến theo `dateModified`, không lùi),
  `gen_feed.py` (bỏ qua khi chỉ đổi giờ build), `gen-search-index.py`, `gen-chat-index.py`, bản đồ ảnh + sitemap ảnh, IndexNow cho trang bot đổi.
- **`audio-auto.yml`**: bài mới thiếu MP3 (như cũ) **và bài cũ đổi lời đọc** (`tools/audio-stale.py` so `narration()` với bản tại commit sinh MP3,
  Luật 21b) → sinh lại. Phiên Claude KHÔNG tự chạy TTS nữa, trừ khi run báo `::warning::` (dịch vụ TTS chặn máy GitHub) — lúc đó mới sinh trong phiên.
- Bộ đọc nguồn giữ 6.000 ký tự thân bài mỗi tin (trước 20.000) để phiên đọc inbox đỡ tốn.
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

## 1b. NAM BAN ECOSYSTEM — LUẬT VẬN HÀNH CHUNG 3 WEB (Chú chốt 4/10/2026)

**PANORAMA LÀ HUB CỦA NAM BAN — ĐƯỢC VIẾT MỌI CHỦ ĐỀ (Chú chốt 19/11/2026: "Panorama là hub của Nam Ban. Được quyền viết tất cả,
cùng key nhưng góc nhìn chứ không bán hàng").** Không còn chủ đề nào "để Villas lo" về mặt nội dung: kể cả key giao dịch ("bán đất Nam Ban",
"giá đất Nam Ban Lâm Hà"), khu dự án / khu biệt thự có tên (HT86, Thiên Vân Village, The Nest Village, Đà Lạt Tỉnh Thức…), cơ sở có tên mà
người ta tìm. Điều kiện duy nhất là GÓC: Panorama viết phân tích — ở đâu, thuộc xã nào, loại đất trên sổ, quy hoạch, đường vào, giá rao so với
Index, rủi ro, câu nên hỏi trước khi xuống tiền. KHÔNG bán: không giá chào của bên bán làm "giá", không nút gọi, không "liên hệ ngay", không lời
khen quảng cáo, không đăng lại tin rao. Khu nào Villas đang bán thì ghi câu công khai lợi ích (ngoại lệ disclosure §1b: "Panorama không bán lô
này và không đại diện cho bên bán"). Kill-list §5 luật 2 (tên cơ sở kinh doanh) từ nay chỉ còn cấm dùng tên làm mốc giới thiệu, quảng cáo;
không cấm bài phân tích về chính khu đó. Trong nội bộ Panorama vẫn mỗi key một nhà (Luật 26d).

**Ô này là WORKER CỦA PANORAMA.** Chỉ tự quyết trong phạm vi Panorama. Việc thuộc Villas hoặc GreenSpacers → báo sang
ô đó (qua Chú), không tự làm thay.

**Vai trò:**
- **Namban Panorama — HIỂU NAM BAN**, xây cộng đồng người chất ở Nam Ban. Vùng đất, con người, đời sống, quy hoạch, hạ tầng,
  thị trường, Namban Index, phân tích, rủi ro, quyết định. Không biến Panorama thành trang bán hàng.
- **Nam Ban Villas — MUA / BÁN / CHO THUÊ.** Tài sản thật, lô thật, giá đang bán, trạng thái tài sản. Không thành Panorama 2.
- **GreenSpacers — SỞ HỮU / QUẢN LÝ.** Trông đất, kiểm tra đất, chăm vườn, nhà vắng chủ, dịch vụ sau khi mua. Không bán đất.

**Luật chung:** ba web cùng phục vụ entity NAM BAN · không web nào độc quyền keyword — cùng key được xuất hiện nhiều web
nếu khác góc (Panorama phân tích · Villas tài sản/giao dịch · GreenSpacers sở hữu/vận hành; khớp Luật 26d) · không nội dung
trùng chỉ để SEO · không ép link khi người đọc không cần bước tiếp · không footer link hàng loạt, không trao đổi link cơ
học · không PBN, backlink rác, link ẩn, review giả, giao dịch giả, AI bơm bài hàng loạt, doorway · không sửa trang đang có
thứ hạng chỉ để "đồng bộ" khi chưa có dữ liệu chứng minh · không mở URL mới khi chưa kiểm ý định + cannibalization + IA ·
không mở section/hub để cân layout · không dùng dữ kiện chưa kiểm · **dữ kiện giữa 3 web lệch nhau → BÁO TRƯỚC, không tự
sửa theo suy đoán** · **không tự chấm điểm kiểu 8/10 khi không có số đo** · không đề xuất hàng loạt, chỉ chọn việc tác động rõ nhất.

**Nguyên tắc:** DATA → SEARCH INTENT → DECISION → EXECUTE → MEASURE. Trước khi sửa: xác định vấn đề → kiểm dữ liệu hiện có
→ kiểm URL liên quan → kiểm cannibalization → xác định web nào xử lý → chỉ sửa khi có lý do rõ → QA sau khi sửa.

**Đề xuất việc mới luôn đúng 5 dòng:** Vấn đề · Dữ liệu chứng minh · Web nên xử lý · Việc cần làm · Các web khác có cần làm gì.
Không cần làm thì nói thẳng: **"KHÔNG CẦN LÀM."**

**CROSS-SITE LINK UX (Chú chốt 4/10/2026) — LINK VÌ NHU CẦU NGƯỜI ĐỌC, KHÔNG VÌ GIỚI THIỆU HỆ SINH THÁI.**
- Câu dẫn sang web khác = bước tiếp theo của người đọc: *nhu cầu / câu hỏi thật → bước tiếp → trang phù hợp*. Mẫu: "Đã hiểu
  khu vực rồi thì có thể xem những lô đất đang bán ở trung tâm Nam Ban tại Nam Ban Villas." · "Ở xa mà cần người tại chỗ? Xem
  dịch vụ quản lý đất Nam Ban tại GreenSpacers."
- **Cấm trong câu cho khách:** "cùng chủ", "cùng người phụ trách", "cùng hệ/hệ sinh thái", "tôi còn có web…", "web này chỉ chia
  sẻ…", "web này không bán đất…", "bên kia là web bán đất…". Quan hệ giữa 3 web chỉ khai ở schema (`#founder` worksFor/sameAs),
  `llms.txt` và dữ liệu cho máy.
- Tên web chỉ nhắc khi giúp người đọc biết mình sẽ đi đâu; chữ trên link đã đủ rõ thì thôi.
- **Không sửa câu đang tốt chỉ để mọi câu cùng một khuôn.** Đồng bộ nằm ở nguyên tắc, không ở câu chữ. Câu đã đúng nhu cầu,
  đúng trang đích, tự nhiên, không giải thích hệ thống → GIỮ.
- **Ngoại lệ — GIỮ:** câu bảo vệ người đọc / công khai lợi ích ("Panorama không bán lô này và không đại diện cho bên bán"),
  phương pháp và nguồn dữ liệu, xung đột lợi ích, bên bán, phạm vi trách nhiệm. Đó là disclosure, không phải giải thích hệ thống.
- Trước khi sửa một câu cross-site, hỏi: người đọc đang ở đâu · cần gì tiếp · trang đích có giải quyết đúng không · câu có tự
  nhiên không · có đang giải thích hệ thống không · câu hiện tại đã tốt chưa (tốt rồi → KHÔNG SỬA).
- Vai Panorama: giúp HIỂU Nam Ban trước khi quyết định; khi người đọc đã chuyển sang nhu cầu xem tài sản cụ thể thì mới dẫn
  sang Villas, bằng ngôn ngữ nhu cầu thực tế. Ba web là ba cánh cửa: HIỂU → XEM/MUA/BÁN/THUÊ → SỞ HỮU/CHĂM/QUẢN LÝ.
- Rà 4/10/2026: 9 câu dẫn (5 sang Villas, 4 sang GreenSpacers) đã viết theo luật này — còn 0 câu "cùng chủ" trên trang tiếng Việt.

**Mục tiêu:** người tìm bất kỳ câu hỏi quan trọng nào về Nam Ban đều gặp đúng lớp thông tin của hệ thống —
HIỂU → ĐÁNH GIÁ → MUA → SỞ HỮU → QUẢN LÝ. Mỗi web mạnh trong vai của mình, đỡ hai web kia đúng lúc, không cạnh tranh máy móc.

**GREENSPACERS CHUYỂN THÀNH HUB "ĐẤT VEN ĐÀ LẠT" (Chú chốt 6/11/2026).** Giữ tên miền greenspacers.vn và repo `greenspace-website`
("vẫn giữ greenspacers, nâng cấp và thay đổi, không cần tạo repo khác"). Ô GreenSpacers có phiếu riêng `docs/V2-PHIEU.md` (Chú chốt cùng ngày):
web chuyên bất động sản vùng ven Đà Lạt, **5 hub** `/nam-ban` `/duc-trong` `/lac-duong` `/vung-da-lat` `/di-linh` + trụ `/ven-da-lat`; **trông coi đất
từ xa vẫn là dịch vụ cốt lõi**; giữ 34 URL cũ (kể cả `/quan-ly-dat-nam-ban`); tối đa 2 link sang hai web kia mỗi trang. Ô GreenSpacers tự dựng, tự viết.
Ô Panorama soạn bộ tài liệu tham khảo (dữ kiện đã kiểm Đức Trọng/Di Linh/Lạc Dương có nguồn, ma trận 197 bài × 3 vùng, 28 bài mỗi vùng, luật viết,
báo cáo nghiên cứu) — đã đẩy 6/11/2026 lên **nhánh `claude/hub-ven-da-lat-tai-lieu`** của `greenspace-website` (18 file `docs/HUB-VDL-*.md`, commit
`ab822f5`; repo đó riêng tư, `docs/` không lên web; bộ kiểm của repo chỉ cho tài liệu nằm thẳng trong `docs/` nên tên file dàn phẳng). Đầu README
có bảng chỗ lệch với V2 — **V2 thắng**. Gộp vào `main` bên đó là việc của ô GreenSpacers, theo quy trình duyệt của Chú. Repo đó cấm tên web
Panorama trong lời commit (gọi "web thứ ba").
Panorama GIỮ vai HIỂU NAM BAN, không đổi tựa trang nào vì hub. **Cùng chủ đề giữa các web là ĐƯỢC (Chú chốt 6/11/2026: "cùng 1 chủ đề
nhưng 3 web viết nội dung khác nhau vẫn được")** — hub viết về Nam Ban, Panorama viết về Đức Trọng/Di Linh/Lạc Dương, cả hai viết quy định
cấp tỉnh đều được; điều kiện duy nhất là nội dung khác thật (dàn ý, câu chữ, số, ảnh, góc riêng), không chép, không viết lại bài web kia. Khớp
Luật 26d. Trong CÙNG một web vẫn mỗi key một nhà, và hub không làm ba bài cùng khuôn cho ba vùng chỉ đổi tên. **Việc Panorama làm sau khi hub chạy** (chưa làm): sửa vai GreenSpacers ở `worksFor` (schema trang chủ, `/trao-doi`) và `llms.txt`;
4 link tới `greenspacers.vn/quan-ly-dat-nam-ban` (`/giu-dat-nam-ban-tu-xa`, `/dat-nam-ban-chua-xay`, `/mua-nha-nam-ban-khong-o`, `/vua-mua-dat-nam-ban-lam-gi`)
— V2 giữ URL và giữ dịch vụ nên 4 link còn đúng; nếu sau này URL đó đổi/thôi dịch vụ thì sửa câu; sửa lỗi dữ kiện về Đức Trọng/Di Linh trên 7 trang (chờ Chú chốt khoảng cách Liên Nghĩa – Đà Lạt,
đề xuất "khoảng 30 km"); khi trang vùng của hub đã index thì cân nhắc ≤ 5 link trong câu từ bài so sánh sang hub.
**Phần Lạc Dương ĐÃ SỬA 6/11/2026** (đối chiếu bản gốc QĐ 704/QĐ-TTg 12/5/2014 + NQ 1671): đô thị vệ tinh của Đà Lạt là **Lạc Dương, Nam Ban,
D'ran, Đại Ninh** (Liên Nghĩa – Liên Khương, Finôm – Thạnh Mỹ là đô thị chia sẻ chức năng; Di Linh không thuộc vùng phụ cận) — `/quy-hoach-2050`
+ nguồn; khu thị trấn Lạc Dương cũ **cao ngang Đà Lạt, khoảng 1.500 m** (không "cao hơn Cầu Đất", không "cao hơn Đà Lạt") — `/ca-phe-nam-ban`,
`/lam-dong-co-gi-de-lam-an`; mốc "xã Lát cũ, từ 1/7/2025 thuộc phường Lang Biang – Đà Lạt" — `/duong-ha-bac-nam-ban`, `/thuy-dien-da-chomo-phi-to`;
chú thích bảng "sát nhập" ở `/nam-ban-co-sap-nhap-da-lat`; "thành phố Đà Lạt" → "các phường Đà Lạt" ở `/quy-hoach-2050` + bản EN. Còn để ngỏ (ước tính
máy, chưa sửa): câu "xã Lạc Dương cao hơn" ở `/nam-ban-hay-lac-duong`.

---

## 2. LUẬT NỘI DUNG (không được phạm)

1. Publication, KHÔNG landing bán. **Cấm CTA bán**: "liên hệ ngay", "mua ngay", "đăng ký
   nhận giá", "trả lời trong ngày", "không cần đăng ký".
   **Giọng toàn site (chốt 27/9/2026, theo nếp thật đã đo):** **"tôi"** khi Chú kể, nhận định,
   chứng kiến; **"chúng tôi"** khi Panorama làm việc (theo dõi dữ liệu, tổng hợp, cập nhật, đo Index).
   Đo 27/9: 121 trang vi chỉ xưng "tôi", 12 trang chỉ "chúng tôi", 8 trang có cả hai. Dòng "thân bài
   chúng tôi" ở mục `/namban-index` chỉ áp cho trang đó. Đừng đi đổi giọng hàng loạt theo một chiều.
2. Không lôi tên/mặt/SĐT chủ ra giữa trang chủ hay chèn CTA bán giữa bài. Liên hệ nằm ở:
   (a) footer (chữ trầm) + trang `trao-doi`; (b) **một khối liên hệ trầm cuối bài** — CHỈ ở
   bài phân tích về đất/mua bán/thị trường/BĐS/index (không phải mọi bài). Khối đặt SAU
   nội dung/miễn trừ, chữ Fraunces màu forest, vạch mảnh, dạng "Có câu hỏi về một khu cụ
   thể? — 0978 758 788 · Zalo"; KHÔNG nút, KHÔNG "ngay", KHÔNG màu nóng. Khối này do
   `panorama-utils.js` tự chèn theo danh sách slug IN (sửa danh sách trong file đó, đừng
   dán tay từng bài). **Footer:** bài CÓ khối → footer bỏ SĐT (giữ mail + Trao đổi); mọi
   footer còn lại → **SĐT đứng trước** `nambanpanorama@gmail.com`.
3. **"Im lặng mà sang"** — thẩm mỹ Aesop/Monocle/Stratechery: khoảng trắng rộng, tiết chế,
   không lòe loẹt, không màu nóng, không nhấp nháy.
4. **Palette CHỈ các biến này** (không thêm màu thứ hai ngoài clay):
   `--ink:#1a1815 · --paper:#f1ece2 · --card:#faf6ee · --forest:#2f4034 ·
   --forest-deep:#1e2a20 · --clay:#9d5d38 · --clay-soft:#bb8862 · --stone:#a79c87 ·
   --muted:#6e6759 · --line:#e1d9c8`
5. **Fonts CHỈ**: Fraunces (serif) + Be Vietnam Pro (sans). Không thêm font.
6. **Số liệu chính xác tuyệt đối** — sai một số là sập uy tín. Không chắc thì KHÔNG ghi,
   không đoán. Cần thì web-search kiểm.
7. **Số đang dùng (Chú chốt lại 13/8/2026 — GỘP VỀ 25km)**: trung tâm Nam Ban → Đà Lạt
   **~25km** (qua đèo Tà Nung, ~45 phút); Thác Voi / chùa Linh Ẩn → Đà Lạt **~25km** (cùng
   khu Nam Ban); Nam Ban → sân bay Liên Khương **~20km, đi 35 – 45 phút** (lối ngã ba Cửa
   Rừng rồi vào ĐT.725 — KHÔNG dùng "30 – 40 phút", đã sửa 26/8/2026). KHÔNG dùng số cũ
   23km/27km/22km, và **KHÔNG dùng 28km cho Thác Voi nữa** (đã đổi 28→25 toàn site 13/8/2026)
   trừ khi Chú yêu cầu đổi lại. Cả Nam Ban lẫn Thác Voi giờ đều 25km — đừng tách 25/28 như bản cũ.
   **ĐỘ CAO — CHỐT 18/9/2026, ĐỪNG BÀN LẠI (Chú chốt: "độ cao một vùng là dải, ghi khoảng
   là được, chốt một số chính thức").** Độ cao của một vùng KHÔNG có một con số đúng — địa
   hình lên xuống, đo chỗ nào ra chỗ đó. Nên site luôn ghi **"khoảng"**, và dùng đúng bộ số
   dưới đây, không tự tra lại rồi đổi:
   - **Nam Ban: khoảng 800–1.000 m.** Số của CẢ VÙNG, không phải của một thửa. Kiểm ngoài
     khớp, kèm nguyên văn "thềm chuyển tiếp giữa cao nguyên với vùng bình nguyên", "đồi núi
     nhấp nhô", "dân cư tập trung ở khe núi, thung lũng", "đất feralit sắt, hay đất bazan".
   - **Đà Lạt: khoảng 1.500 m.** KHÔNG dùng 1.475 — số đó không tra được ở nguồn nào chắc.
   - **Chênh Nam Ban ↔ Đà Lạt: Nam Ban THẤP HƠN chừng 500 m.**
   - **Cầu Đất: khoảng 1.650 m.** Đã đổi từ 1.400 (18/9/2026) — mọi nguồn ghi 1.450–1.650,
     tên thương hiệu vùng cũng là "Cầu Đất 1650". 1.400 là dưới sàn của mọi nguồn.
   - **Măng Đen (Kon Tum): khoảng 1.200 m.** Nguồn ghi MỘT số, không phải khoảng 1.000–1.200.
   - **Vườn cà phê Nam Ban: quanh 1.100 m** — CAO HƠN khoảng 800–1.000 của vùng, không mâu
     thuẫn. Đây là ví dụ chuẩn cho "số của vùng khác số của một chỗ", xem `/do-cao-nam-ban`.
   **ĐÃ GỠ: "Nam Ban CÙNG ĐỘ CAO với Đà Lạt" — câu này SAI, đã dọn 18/9/2026.** Chênh 500 m
   thì không thể "cùng độ cao". Từng nằm ở 12 chỗ / 5 file, trong đó **3 chỗ nằm trong
   `FAQPage` schema** (`/so-sanh-nam-ban-bao-loc-da-lat`, `/hoi-nhanh`, `/rau-hoa-cay-do-la-nam-ban`)
   cộng `llms.txt` + `llms-full.txt`. Ý gốc muốn nói là "trồng được như nhau" — ý đó KHÔNG cần
   dựa vào độ cao bằng nhau, nên thay bằng **"cùng kiểu khí hậu cao nguyên, cùng nền đất đỏ
   bazan"** và nêu thẳng chênh lệch. Gặp lại câu cũ ở đâu thì sửa, đừng khôi phục.
   **Nhiệt độ 18–25°C: đang dùng khắp site (10 bài) NHƯNG KHÔNG CÓ NGUỒN.** Không có
   `citation`, không tên văn bản. Nguồn ngoài cho khoảng rộng hơn (11–25°C). Chưa đủ căn cứ
   để đổi, cũng chưa đủ để chắc — nên **bài MỚI đừng ghi số nhiệt độ** (`/do-cao-nam-ban` cố
   ý không có số nào). Muốn chốt thì phải tìm được văn bản khí tượng, không lấy từ bài du lịch.
   **ĐÃ TÌM ĐƯỢC NGUỒN (26/9/2026) — nhà là `/khi-hau-nam-ban`:** Báo cáo ĐMC Quy hoạch tỉnh Lâm Đồng
   2021–2030 (7/2022, lamdong.gov.vn): dải cao **800–1.100 m (Nam Ban) nhiệt độ trung bình năm khoảng
   19–21°C**, trên 1.500 m (Đà Lạt) khoảng 18°C; trạm Liên Khương (957 m) khoảng 21,4°C, mưa khoảng
   1.615 mm (1980–2017); mùa mưa tỉnh **tháng 5–11**, mùa khô 12–4. "18–25°C" là số **của cả tỉnh**
   (Niên giám thống kê), không phải của Nam Ban. Bài mới muốn ghi nhiệt độ thì dùng 19–21°C kèm nguồn.
   **ĐÃ DỌN 2/10/2026 (Chú gật "làm tất cả"):** mọi câu gán "18–25°C" cho Nam Ban (19 trang vi/en/fr + `llms.txt`,
   `llms-full.txt`, feed) đổi thành "nhiệt độ trung bình năm khoảng 19–21°C"; ô số hub `/nam-ban` ghi "19–21°C · Nhiệt độ TB năm";
   bảng so vùng `/tiem-nang-dau-tu` ghi Nam Ban "khoảng 19–21°C (TB năm)", Đà Lạt "khoảng 18°C (TB năm)". Quét lại phải = 0.
   **Lượt 2/10 SÓT 22 chỗ — vá 6/10/2026:** 9 trang vi (có câu viết bằng chữ "mười tám tới hai lăm độ", có câu viết
   "18-25" gạch thường) + FAQ ja/ko (cả schema, "18〜25度"/"18~25도") + `llms.txt` + `llms-full.txt` + `data/places.json`.
   Bộ quét đúng phải bắt cả chữ, gạch thường/dài, `~ 〜 至 đến tới`, °F 64–77; phạm vi 229 file (html mọi ngôn ngữ + txt + xml + json). Còn 0.
   **MÙA MƯA / MÙA KHÔ — ĐÃ CHỐT, ĐỪNG HỎI LẠI (Chú chốt 27/9/2026, đã nói nhiều lần): "mùa mưa
   không có năm nào giống năm nào, chỉ ghi KHOẢNG mà thôi — đó là thời tiết của cả thế giới".**
   Không chốt tháng bắt đầu, không hỏi Chú "tháng 4 hay tháng 5", không mở đợt đồng bộ số. Luật duy
   nhất: **mọi câu nói tháng mùa mưa / mùa khô phải có "khoảng"** (hoặc "chừng", "thường", "tùy năm").
   Hai cách ghi đang cùng đứng và đều đúng vì đều là khoảng: bài Nam Ban ghi *khoảng tháng 4 đến tháng 11*
   (31 file); số của cả tỉnh theo báo cáo quy hoạch là *khoảng tháng 5–11*, nhà ở `/khi-hau-nam-ban`.
   Quét 27/9/2026 (mọi trang vi + `llms.txt` + `llms-full.txt`, cả chữ lẫn số): đã thêm "khoảng" ở mọi câu
   còn ghi phẳng — `/khi-hau-nam-ban` (câu tóm tắt, description, schema), `/hoi-nhanh`, `/thac-voi-nam-ban`,
   `/vua-mua-dat-nam-ban-lam-gi`, và 9 câu cũ trong `llms-full.txt` (còn ghi "tháng 5–10", "tháng 5 đến 11"
   trong khi HTML đã sửa). Chỉ chừa câu **dẫn nguyên văn tài liệu** ("Theo tài liệu của tỉnh…") vì đoạn đó
   đã tự kết bằng "khoảng… tùy năm". **Quét số liệu luôn quét cả chữ lẫn số** (Luật 3).

   **Tên địa danh (đã research 7/2026)**: giữ **"Chùa Linh Ẩn" (Linh Ẩn Tự)** vì đây là tên
   MẠNH SEO — trang chính quyền lamdong.gov.vn + mọi trang du lịch lớn + 100% kết quả search
   đều dùng "Chùa Linh Ẩn"; "Thiền Viện Linh Ẩn" gần như 0 search, không phải tên chính thức.
   Nguyên tắc chung: tên nào MẠNH SEO thì giữ; chỉ đổi tên khi tên mới vừa đúng vừa được
   search nhiều hơn. Thác cạnh bên = **thác Voi** (25km — vị trí cụ thể). Bài ngoại ngữ giữ
   "Linh An Pagoda / 灵隐寺 / 린안 사원 / リンアン寺" (từ khóa khách nước ngoài search).
8. **Dám nói "đừng mua"**. Xây trust bằng đọc rủi ro, không bán giấc mơ. Kết bài nhẹ, an
   yên — không hô "mua ngay".
9. Nút **"Chia sẻ"** trầm cuối bài = GIỮ (chuẩn tờ báo). Khác với CTA bán.
10. **HƯỚNG LÊN / XUỐNG — theo cao độ, KHÔNG lẫn (Chú chốt).** Đà Lạt là điểm **CAO NHẤT**,
    **KHÔNG bao giờ "xuống Đà Lạt"** — mọi nơi đều **LÊN Đà Lạt**. Từ đồng bằng (Sài Gòn,
    Bình Dương, miền Tây…) đi tới vùng cao → **LÊN Nam Ban / LÊN Đà Lạt** (kể cả "lên thẳng
    Nam Ban", "xe khách lên Nam Ban"). Chỉ khi xuất phát **TỪ Đà Lạt** (cao hơn Nam Ban) mới
    được **XUỐNG Nam Ban** (đổ đèo Tà Nung). Mỗi bài: rà lại mọi câu "lên/xuống Nam Ban/Đà Lạt"
    cho đúng chiều cao độ trước khi đăng.

---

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
- **Slug mới → kiểm `vercel.json` trước (vấp thật 26/9/2026).** `/khi-hau-nam-ban` đăng xong vẫn bị một luật
  `redirects` cũ (25/8/2026, lúc slug này đã bị xóa) chuyển 308 sang `/nam-ban-co-dang-song` — trang có trong repo,
  sitemap, hub, mà người đọc và Google không bao giờ tới được. Đặt slug mới hoặc dựng lại slug cũ thì
  `grep '"/<slug>"' vercel.json`; có luật thì gỡ. Sau deploy, `curl -sI` từng link mới phải ra **200**, không phải 308.
- Xong: `git add -A && git commit && git push origin main` → chờ Vercel → **báo link**.

### Ô TÌM KIẾM — CHỈ TRANG CHỦ + THANH MENU (Chú chốt 9/9/2026)

Chạy hoàn toàn client-side, không backend, không dịch vụ ngoài. Ba mảnh:
`tools/gen-search-index.py` → `search-index.json` (163 trang, ~123KB, gzip ~35KB) ·
phần cuối `panorama-utils.js` dựng giao diện · `index.html` có slot `#pm-home-search`.

- **Ô mở sẵn CHỈ ở trang chủ** (slot đó). Mọi trang khác chỉ có **icon kính lúp trong nav
  + trong menu mobile** — bấm mới mở lớp phủ. Đừng thêm ô mở sẵn vào bài, sai chốt.
- `search-index.json` **tải lười** — chỉ `fetch` lần đầu người đọc mở ô, không nặng trang.
- **Hai nhánh, đừng gộp.** Gõ **một chữ** → `searchOne`, 5 bậc, khớp trọn một từ trong
  tiêu đề đứng đầu. Gõ **từ hai chữ trở lên** → `searchMany`, **mọi chữ phải có mặt,
  không cần dính liền**. Thiếu nhánh sau thì gõ "chi phí tách thửa" ra **0 kết quả** —
  đã vấp thật 9/9/2026, vì bản đầu chỉ dò nguyên cụm làm chuỗi con.
- Ba lỗi đã vá, đừng làm lại: gộp một chuỗi dò thì "ho bai cong" ra bài đường Hà Bắc
  trước; chỉ so tiền tố thì "ho" ra "**Hợp** tác" trước "**Hồ** Thanh Trì"; chỉ dò nguyên
  cụm thì truy vấn nhiều chữ trượt sạch. **Đừng gộp lại `ft`/`f` làm một.**
- **Index KHÔNG chứa thân bài** — chỉ tựa + description + keywords. Nên câu ghép một chữ
  ở thân bài với một chữ ở tựa sẽ không khớp. Đã cân nhắc nhét thêm H2+H3 (83KB thô toàn
  site) và **cố ý bỏ**: ca thúc đẩy ý đó là "chi phí tách thửa", mà `/tach-thua-dat-nam-ban`
  không hề có chữ "chi phí" ở bất cứ đâu — kể cả H2. Thêm index không cứu được nội dung
  chưa có. Đây là Luật 14: chưa chứng minh được cải thiện thì chưa thêm.
- Chỉ index trang `lang="vi"` — ô search nằm ở trang tiếng Việt, trộn trang ngoại ngữ vào
  là trả kết quả người đọc không mở được.
- Phím `/` mở, `Esc` đóng. Không kết quả → "Chưa có bài nào về chuyện này." (không CTA).

### HỎI–ĐÁP MIỄN PHÍ — THẺ "TRẢ LỜI NHANH" + Ô HỎI ĐẦU `/hoi-nhanh` (Chú gật 19/11/2026)

Không AI, không máy chủ, 0 đồng: `chat-bot.js` chạy nền (Web Worker) trong máy người đọc, so câu hỏi với
`chat-index.json` (FAQPage + mục H2 + 39 mục tin của `/nam-ban-co-gi-moi`) rồi trả **nguyên văn** câu trả lời có sẵn,
kèm link bài (FAQ dùng `#:~:text=` để trình duyệt cuộn tới câu). Hai cửa vào, **KHÔNG icon chat nổi** (Chú chốt: không
làm rối web): (1) ô tìm kiếm — gõ thành câu thì thẻ "Trả lời nhanh" đứng trên "Bài liên quan"; không đủ chắc thì không
hiện thẻ, chỉ còn danh sách bài; (2) `#pm-ask` đầu `/hoi-nhanh` (chiều cao giữ sẵn trong CSS trang, không xô trang).
Câu hỏi không gửi đi đâu; GA4 chỉ nhận sự kiện `hoi_dap` (có/chưa có, bấm thẻ), không có chữ khách gõ.
`/demo-hoi-dap` đã gỡ, 301 về `/hoi-nhanh`; `chat-index.json`, `search-index.json` gắn `X-Robots-Tag: noindex`.
- **Sinh kho:** `python3 tools/gen-chat-index.py` cùng lúc với `gen-search-index.py` sau khi sửa bài. Quên thì workflow
  `site-sync.yml` tự sinh lại và commit (đã chạy sẵn thì hai file khớp, không tốn lượt deploy). `index-weekly.yml`
  sinh lại mỗi tuần để FAQ giá của Index trong bot theo kịp số mới.
- **Chấm trước khi đẩy mỗi lần sửa `chat-bot.js` / `gen-chat-index.py`:** `node tools/chat-eval.js -v`. Mốc 19/11/2026:
  bộ chỉnh 93/100 đúng ngay câu đầu, 0 trả bừa; bộ giữ lại (chưa dùng để chỉnh) 35/44, 1 sai bài, 2/8 câu web không có
  bài bị trả bừa. Số tụt (nhất là "sai bài", "trả bừa") thì không đẩy.
- **Đã vấp, đừng làm lại:** gộp thống kê có dấu/không dấu thì "mùa mưa" ra "mùa bơ"; tách ý theo chữ "còn" cắt nhầm
  "giờ còn cho chuyển"; bỏ "dau/tam/chung/dang/bay" khỏi câu gõ không dấu là mất đầu tư, dâu tằm, sổ chung, đáng sống,
  sân bay; chạy bot ở luồng chính thì dựng kho khựng ~0,4 s (máy chủ) — trên điện thoại còn lâu hơn.

### NAMBAN INDEX `/namban-index` — TRANG HUB GIÁ ĐẤT (xếp lại 25/9/2026 theo mẫu Zillow/Nationwide, Chú duyệt)

Trang đỉnh nhất về giá đất của site. Đã soi 8 trang chỉ số giá (Zillow, Redfin, Rightmove, Zoopla,
CoreLogic, Domain, Batdongsan, FRED/Trading Economics — ghi chép ở scratchpad phiên 25/9) và chốt
nếp: **một câu đáp → bốn ô → bảng → bối cảnh → phương pháp**. Thứ tự mục: 01 Giá kỳ này · 02 Diễn
biến · 03 Về dữ liệu · 04 Tín hiệu (nhãn "phân tích của Panorama") · 05 Nhận định · 06 Bên trong
Index (hub: 18 ô bài liên quan) · 07 Trích dẫn · FAQ "Hỏi đáp nhanh giá đất Nam
Ban mới nhất". Đã bỏ: TL;DR, cta-strip 5 nút clay, hai mục trống "Tin rao đang được quan sát" và
"Báo cáo tháng".

- **Bộ sinh `tools/gen-index-history.py` là nguồn duy nhất của mọi con số trên trang.** Nó ghi vào
  6 cặp marker `IDX-LEAD / IDX-NOW / IDX-HIST / IDX-DATA / IDX-CITE / IDX-FAQ`, viết lại
  toàn bộ `FAQPage` JSON-LD, và CSS giữa `/* IDX-GEN:START */…END */`. **Đừng sửa tay bên trong
  marker** — sửa script rồi chạy `python3 tools/gen-index-history.py`. Workflow `index-weekly.yml`
  chạy script này sau mỗi lần đo (Chủ nhật 19:00 UTC). **Từ 25/9/2026 workflow chạy song song** (Chú gật):
  job `crawl` là ma trận 8 nguồn, mỗi nguồn một máy (mỗi máy chỉ gọi một host nên nhịp nghỉ với từng trang
  giữ nguyên), job `weekly` gộp artifact `raw-*` rồi aggregate → gen-index-history → **gen-llms-index-entry
  (tự đồng bộ `llms-full.txt`, không cần chạy tay nữa)** → commit. Một lượt từ ~60 phút còn ~25 phút.
  **NHÃN KỲ TỰ ĐỔI THEO THÁNG (Chú chốt 4/11/2026: "trang chủ vẫn ghi tháng 9, tìm cách auto, tôi không nhắc nữa").**
  Mọi chỗ ngoài trang Index cần ghi kỳ hiện tại thì bọc chữ tháng trong `<span data-idx-period>T10/2026</span>`
  (`data-idx-period="long"` → "tháng 10/2026"); bộ sinh quét mọi `*.html` và ghi lại theo **kỳ chính** (tháng mới chưa đủ
  3/4 ô thì vẫn là tháng trước). Đang dùng: thẻ "Namban Index · T…" ở trang chủ. Bộ sinh cũng dựng lại **dòng Index trong
  `llms.txt`** (số, chiều giá, lý do tháng trong `REASON`, khoảng nửa đầu năm) và nhãn "Namban Index · T…" trong bản chép
  trang chủ ở `llms-full.txt` — đừng sửa tay hai chỗ đó. Workflow tuần commit thêm `llms.txt` + mọi `.html` đã đổi.
  Thêm nhãn kỳ ở trang mới thì dùng span này, đừng gõ cứng tháng.
  **SỐ GIÁ Ở CÁC BÀI "GIÁ HIỆN TẠI" CŨNG TỰ ĐỔI (Chú chốt 19/11/2026: "luôn luôn phải cập nhật mới nhất").** Danh sách `LIVE`
  trong `gen-index-history.py`: `/hoi-nhanh`, `/dat-gan-da-lat`, `/dat-nam-ban-gia-re`, `/mua-dat-nam-ban-500-trieu-1-ty`,
  `/vung-ven-da-lat-nao-tot-nhat`. Mỗi lượt đo, bộ sinh lấy bộ số đã in lần trước (`tools/idx-live-state.json`) rồi thay bằng số kỳ
  chính mới ở mô tả trang, FAQ trong schema, thân bài, bảng, tiền cả lô ("chừng 535 triệu"), `llms.txt`, `llms-full.txt`; bài đổi số
  thì `dateModified`, ô "Cập nhật d/m/yyyy", `lastmod` sitemap theo hôm nay, báo IndexNow, và gọi `generate-audio-free` cho bài có
  nghe bài. Chỉ thay chuỗi đúng khuôn: số đứng liền "triệu/m²", "(N tin)", "đo tới d/m/yyyy", "chừng … triệu/tỷ", "tháng M/YYYY" gắn
  thẳng với "giá rao"/"Index"/"(đo tới". Câu kể chuyện của một tháng ("quan sát cung cầu tháng 10/2026") đứng yên. Viết câu mới trong
  năm bài này thì giữ đúng khuôn đó. KHÔNG đưa vào `LIVE` bài có số lịch sử theo tháng (báo cáo tháng/quý, `/dat-nen-nam-ban-ngang-5m`).
- **Một bộ phân loại 4 nhóm cho mọi khối** (Chú chốt 25/9): đất nền tách thửa 150–300 m² · lô
  khoảng 500 m² có thổ cư (ngang 10–18 m, tách từ thời luật chưa cho tách nhỏ) · đất trên 1.000 m²
  (nông nghiệp tách từ rẫy) · lô có view hồ, đồi, toàn cảnh. KHÔNG dùng lại tên cũ "nông nghiệp diện
  tích lớn / khu tách thửa nhỏ / đặc biệt view". KHÔNG có mốc 2.000 m².
- **MỖI THỨ CHỈ MỘT NHÀ (Chú chốt 25/9/2026: "rà trùng, rút gọn").** Header chỉ có H1 + một dòng kỳ,
  không câu số (số nằm ngay ở bốn ô). Mục 01 = **giá bao nhiêu** (trung vị + n + khoảng rao nửa đầu
  năm + ghi chú loại), KHÔNG có dòng so sánh. Mục 02 = **tăng hay giảm**: một câu kết luận (chỉ tính
  tăng/giảm khi lệch >8 %; "nhích" 3–8 % coi như chưa đổi chiều) + bốn dòng chiều giá có % và tháng
  so + bảng tháng. **Luật câu kết (sửa 3/11/2026, Chú duyệt):** loại "ít tin" (dưới 20 tin ở một trong hai
  tháng so) KHÔNG tự quyết câu kết chung — kỳ 10/2026 từng in "đang tăng" chỉ vì lô view +27 % trên nền tháng 9
  có 15 tin. Lệch rõ >8 % quyết trước; không có thì ≥2 loại cùng "nhích" một chiều → "nhích xuống/lên"; còn lại
  "gần như đứng yên". Loại ít tin vẫn hiện dòng riêng, FAQ ghi "(ít tin)". **Lý do tháng chỉ nằm ở mục 04** (dict `REASON` là ground truth Chú cấp — 9/2026:
  mưa bão, kinh tế, cung nhiều hơn cầu; 10/2026: cung nhiều cầu ít, nhiều người bán muốn giải quyết nhanh nên
  giảm giá sâu để bán nhanh). **Giá tháng = ghi chú trên Index, KHÔNG mở trang tháng (Chú chốt 3/11/2026):** mỗi
  tháng một khối "Tín hiệu thị trường đất Nam Ban tháng M/YYYY" đầu mục 04 (viết tay). **Báo cáo quý = bài riêng**
  (`/thi-truong-dat-nam-ban-quy-N-YYYY`), Index chỉ giữ khối `#bao-cao-quy` cuối mục 04: vài con số chính mỗi quý +
  link bài chi tiết. Quý 1/2026 không có số (Index chưa có tin tháng 1–3); quý 1–2 dẫn về bài 6 tháng đầu năm.
  Bài quý 4/2026 viết đầu tháng 1/2027. Mục 01 chỉ một câu nêu nhóm nào thấp hơn khoảng nửa đầu năm
  rồi dẫn `#tin-hieu`. Nguồn/cách tính chỉ ở mục 03. Mục 07 chỉ còn ô trích dẫn + một dòng "Mọi trích dẫn vui lòng ghi nguồn Namban Panorama." (Chú chốt 25/9: bỏ dòng link json/csv hiển thị; file dữ liệu vẫn khai trong Dataset schema). Thẻ "Đọc gì tiếp" cuối
  trang không lặp ô đã có trong hub mục 06. FAQ được phép nhắc số (AI trích FAQ độc lập), nhưng hai câu
  FAQ không dùng chung câu văn. Thêm khối mới thì quét lại cụm 6 chữ lặp trong thân trang.
- **"Kỳ này" chỉ đổi sang tháng mới khi tháng đó đủ 3/4 ô từ 10 tin (vá 5/10/2026).** Lượt đo 4/10 lấy tháng 10
  mới 4 ngày làm kỳ chính → mục 01 còn 1/4 ô, mục 02 kết luận "mềm đi −29 %" từ 20 tin. Giờ tháng đang đo chưa đủ thì
  giữ tháng trước làm kỳ chính; tháng mới vẫn hiện trong bảng là cột "đang đo". Bảng mobile dùng `minmax(0,1fr)` cho cả
  hàng tên tháng lẫn hàng số — bảng có 5 tháng thì hai hàng mới thẳng cột ở 360.
- **Mẫu hai kỳ khác hẳn (|Δ| > 40 %) → in "không so được — mẫu hai tháng khác nhau", KHÔNG in %.**
  Từng in "+154 % khác hẳn" cỡ 28px — số tự nói "đừng tin tôi" mà vẫn đứng hàng chính; đã bỏ.
- **Bảng diễn biến = cột cố định theo tháng, tên tháng ghi MỘT lần ở đầu cột (chốt 25/9/2026 sau hai
  vòng Chú báo khó đọc).** Hàng = bốn loại đất, cột = các tháng có ít nhất một loại đủ số, mới nhất
  trước; cột tháng hiện tại tô nền forest rất nhạt. **ĐỔI 26/9/2026 (Chú: "dưới 10 tin thì vẫn có số liệu
  cụ thể, ghi vậy nhìn không chuyên nghiệp"):** ô 5–9 tin **in trung vị thật** (`median_small_vnd_m2` do
  `aggregate.py` lưu riêng) kèm nhãn nhỏ "9 tin · mẫu nhỏ", chữ số màu muted; ô dưới 5 tin ghi "N tin, chưa đủ
  để tính". Kết luận tăng/giảm, % so tháng, bốn ô mục 01 VẪN chỉ dùng ô từ 10 tin — số mẫu nhỏ chỉ để tham
  khảo. KHÔNG dùng "—" (Chú: "nhìn cùi bắp"), KHÔNG điền số ước.
  **Khối "Tổng hợp N tin còn đang rao" ở mục 03 (Chú giao 25/9/2026):** số tin + khoảng giá phổ biến p10–p90
  theo 4 loại, số tin theo khu (không giá theo khu), tự sinh từ `baseline`. Cố ý KHÔNG in trung vị ở khối này
  để khỏi tranh với mục 01. Tên loại hai tầng (tên chính + chi tiết chữ nhỏ) để không rớt chữ ở 390. Tháng
  mà không loại nào đủ số (vd 8/2026) thì không có cột, ghi chú nêu tên tháng. Mobile: hàng tên tháng
  giữ trên đầu, mỗi loại đất một khối, ba ô số thẳng cột bên dưới. Hai bản đã thử và bỏ: ma trận có
  "—", và dạng mỗi dòng tự ghi tháng của nó (cột lệch tháng, đọc rối).
- **KHÔNG có bảng giá theo khu (Chú chốt 25/9/2026: "không thực tế").** Từng có bảng trung vị
  gộp mọi loại đất theo Đông Thanh / Mê Linh / Gia Lâm — bỏ vì gộp loại đất nên số không nói lên
  giá thật của khu, và 357/640 tin chỉ ghi "Nam Ban". Mục 06 giữ các ô dẫn sang bài từng khu, không
  có số. Đừng dựng lại bảng này, kể cả khi `baseline.by_khu` vẫn còn trong `monthly.json`.
- **Bố cục đã khóa thẳng hàng (25/9/2026, Chú báo PC và mobile lệch):** bốn ô mục 01 dùng
  `grid-template-rows:subgrid` nên tên loại, số to, dòng so sánh, khoảng nửa đầu năm, ghi chú luôn
  cùng hàng dù tên dài ngắn khác nhau; ô nào thiếu khoảng nửa đầu năm vẫn in một dòng giữ chỗ.
  Bảng diễn biến xếp **tháng mới nhất trước**, mỗi tháng một ô rộng bằng nhau, nên tháng hiện tại
  luôn ở cột đầu. Đổi bố cục thì đo lại bằng Playwright ở 390/768/1440/1920, không chỉ nhìn một khổ.
  Sau khi sửa trang Index, chạy `python3 tools/gen-llms-index-entry.py` để đồng bộ `llms-full.txt`.
- **HAI VAI, KHÔNG LẪN (Chú chốt 25/9/2026): Villas ĐỌC TIN + LỌC TIN ĐĂNG; Panorama LÀM BÁO CÁO INDEX.**
  Bộ đọc bên Villas kỹ hơn (mở lại nguồn gốc từng tin, gộp tin đăng lại, loại xã khác) → kết quả của nó là
  đầu vào chính cho bảng tháng. Panorama không đọc lại từng tin, chỉ gộp, tính trung vị, viết báo cáo. Bộ quét
  7 trang của Panorama giữ làm phần bổ sung (cho số "tin còn đang rao" mỗi tuần). Muốn đổi vai thì hỏi Chú.
  **Bộ quét Panorama: GIỮ CHẠY TỰ ĐỘNG, KHÔNG SỬA NỮA (Chú chọn 25/9/2026).** Chạy trên GitHub bằng Python nên
  không tốn token; mọi cải tiến đọc/lọc tin làm bên Villas. Tắt ngay thì tháng 9 chỉ còn 1/4 ô có số (tin Villas
  riêng: 2/10/6/1 tin) và mất số tin còn đang rao. Chỉ đụng vào `crawl.py` khi nó hỏng (luật dừng báo nguồn về 0).
  Trên trang ghi "tin còn đang rao", không ghi "tin đang treo" (chữ nghề, Chú hỏi "là sao").
- **KEY "GIÁ ĐẤT NAM BAN (HÔM NAY)" — NHÀ LÀ `/namban-index` (Chú giao 12/10/2026: "dùng tất cả mọi cách").** Tựa/H1/og/headline:
  *"Giá đất Nam Ban hôm nay: giá rao từng loại đất, đo mỗi tuần"* (bỏ chữ "bảng giá" — đó là key của `/bang-gia-dat-nam-ban`, giá nhà
  nước). **Khóa tựa tới hết 12/11/2026.** `gen-index-history.py` giờ sinh luôn meta/og/Article description có số + ngày đo, FAQ #1
  "Giá đất Nam Ban hôm nay bao nhiêu một mét vuông?" (đáp mở bằng "đo tới …"), FAQ "bao lâu cập nhật", FAQ "giá thị trấn Nam Ban
  trên tin rao là giá ở đâu" (sửa chỗ AI Overview còn gọi "thị trấn Nam Ban, huyện Lâm Hà"), và bump `lastmod` + `changefreq weekly`
  của `/namban-index` trong `sitemap.xml` (trước đó lastmod đứng yên dù trang đổi mỗi tuần). Workflow tuần commit thêm `sitemap.xml`
  và tự báo IndexNow (commit của bot không kích `indexnow.yml`). Câu "500 triệu mua được gì" đã rời FAQ Index (nhà: `/mua-dat-nam-ban-500-trieu-1-ty`);
  câu "giá bao nhiêu một mét" đã rời schema `/mua-dat-nam-ban` và `/mua-dat-nam-ban-500-trieu-1-ty` (vẫn hiện, dẫn về Index).
  Mục 03 có dòng phân biệt giá rao với bảng giá nhà nước + link `/bang-gia-dat-nam-ban`. Chữ trên link vào Index nên là
  "giá đất Nam Ban hôm nay", không dùng "bảng giá".
- **Số tháng 9 cũ (4,06/2,33/1,37/3,16, 656 tin ngày 4/10) đã thay ở mọi bài trích làm "giá hiện tại" (12/10/2026):** `/dat-nam-ban-gia-re`,
  `/mua-dat-nam-ban-500-trieu-1-ty`, `/dat-gan-da-lat`, `/vung-ven-da-lat-nao-tot-nhat`, `/dat-nen-nam-ban-ngang-5m` (khoảng giữa 3,5–3,7,
  bảng 5x20…5x40 tính lại), `/hoi-nhanh`, `llms.txt`, `llms-full.txt`, `feed.xml`. Hai báo cáo `/thi-truong-dat-nam-ban-2026` và
  `/thi-truong-dat-nam-ban-quy-3-2026` chỉ thêm ô **"Đính chính 12/10/2026"** đầu bài — thân bài (nhận định theo số cũ) chờ Chú quyết viết lại.
  Câu "131 tin ngày 2/10" trong mục tín hiệu của Index giữ nguyên (số đo có ngày, không tính lại được).
- **SỰ CỐ 12/10/2026 — TIN NƠI KHÁC LẪN VÀO NHÓM "ĐÔNG THANH" (đã vá, Chú xác nhận số sai).** Lượt W41 đổi kỳ chính
  sang tháng 10 với đất nền **9,15 tr/m²**. Nguyên nhân: trang danh sách "xã Đông Thanh" của guland/thuviennhadat cài
  tin nổi bật nơi khác (nhà phố TP.HCM, Hà Nội, Đà Nẵng, Bình Dương, Hóc Môn…); tin không có địa chỉ JSON-LD nên bộ
  quét gán khu theo trang danh sách. Tháng 9: 87/104 tin "Đông Thanh" là tin nơi khác; tháng 10: 72/75; tháng 8 sạch.
  Vá: `aggregate.py` `foreign()` — (1) đường dẫn có địa danh nơi khác (khớp TRỌN CỤM) mà không có dấu riêng của Nam Ban
  → bỏ; (2) guland/thuviennhadat mang nhãn "Đông Thanh" phải có dấu địa phương trong đường dẫn — và `crawl.py` (thành
  phố/tỉnh xa so trọn từ, chỉ loại khi tựa/địa chỉ không có địa danh Nam Ban; tên thôn trùng quận Hà Nội + chữ "Hà Nội"
  → ngoài xã). Đã tính lại tuần 41 và tháng 9–10 từ dòng thô 30 ngày bằng `index-rebuild.yml` (chạy khô trước, chỉ chạy
  lại lượt đo MỚI NHẤT): tháng 9 đất nền 4,06 → **3,67**, lô 500 m² 2,33 → 2,24, đất trên 1.000 m² 1,37 → 1,60, lô view
  3,16 → 2,32; tháng 10 sạch mới 12 tin nên kỳ chính vẫn là tháng 9. Chẩn đoán chỉ đọc: `index-diagnose.yml`
  (`diagnose.py tokens` liệt kê tin bị loại theo nguồn + token để soát loại oan).
  **Token cố ý KHÔNG dùng (đã loại oan tin Nam Ban khi thử):** tên thôn trùng Hà Nội (long-bien, dong-ha, ba-dinh,
  tu-liem, thanh-tri, gia-lam, me-linh…), `tp-da-lat`/`xuan-huong` (tin Nam Ban ghi "cách TP Đà Lạt 9 km", "23 km tới hồ
  Xuân Hương"), `cu-chi` ("thổ cư chỉ 1 tỷ"), `nha-trang` ("Đông Thanh nhà trắng"), `long-an` ("Thăng Long an ninh"),
  `hai-phong` ("hai phòng ngủ"), `da-nang` ("đã nâng"), `lam-dong` làm dấu riêng (cả tỉnh). Thêm token mới thì chạy
  `index-diagnose.yml` xem bước "Tin bị loại vì địa danh" trước khi tin số.
- **Nguồn thứ 8 — tin rao Villas tổng hợp (thêm 25/9/2026, Chú giao: "bên đó làm sâu và nhiều tin hơn",
  "Villas đã đối chiếu nguồn gốc, đáng tin").** `crawl.py villasdigest` đọc
  `nambanvillas.vn/thi-truong/tin-rao-dat-nam-ban-moi/` (video môi giới + sàn, mỗi tin có ngày, KHÔNG có link
  gốc), nhãn nguồn `video môi giới + sàn (tổng hợp)` — khác `nambanvillas.vn` (lô Villas tự bán).
  **KHÔNG ghi tên Villas là nguồn của nhóm này ở chỗ công khai (Chú chốt 25/9/2026: "không cần ghi nguồn là
  nambanvillas, bộ đọc tin bên đó xịn hơn, cứ lấy kết quả mà dùng")** — trang, Dataset schema, `monthly.json`
  chỉ tả đúng loại tin (video môi giới + sàn, có ngày đăng, đã đối chiếu nguồn gốc). Tên trang tổng hợp chỉ
  nằm trong `tools/` (không lên web, `.vercelignore`). Đừng thêm lại tên vào mục 03. `aggregate.py`
  dùng nhóm này **chỉ cho bảng tháng**: không vào mốc nền/tuần (không biết tin còn treo), không tính "tin
  mới", gộp trùng với tin tự đo KHÔNG xét khu (tin tự đo giữ trước vì có URL). Tin Nam Hà bị loại (xã
  khác). Có luật dừng riêng: nguồn này về 0 tin mà lần trước có → không sinh lại trang (bảng tháng sẽ tụt).
  **Tháng đã qua KHÔNG tụt mẫu (25/9/2026):** sàn gỡ tin sau 2–3 tháng (Chợ Tốt chỉ còn tin từ 27/8), nên
  `aggregate.py` chỉ ghi đè một tháng đã qua khi mẫu mới ≥ mẫu đã lưu — không thì tháng 6 sẽ tự rơi về "dưới
  10 tin". Tháng hiện tại vẫn tính lại mỗi lần. Bài học: tin phải được lưu lúc còn trên mạng, tìm lại sau là mất.
  Mục 03 tự in một câu nêu số tin và tháng bổ sung. Luật "ít hơn 15 tin mới" chỉ xét khi lần đo trước cách
  ≥6 ngày, để chạy lại trong tuần không bị chặn oan.
- **MỘT TRANG, KHÔNG TÁCH (nghiên cứu 26/11/2026, Chú hỏi "Index nên là 1 trang xuyên suốt hay tách"; 5 hướng + 2 phản biện):**
  mọi biến thể "giá đất Nam Ban / mới nhất / hôm nay / 2026 / bao nhiêu 1 m² / Lâm Hà Lâm Đồng / thị trấn Nam Ban / tăng hay giảm" về
  `/namban-index`. Đã tách đúng theo ý định, không theo kỳ: báo cáo quý là bài lưu trữ, giá nhà nước ở `/bang-gia-dat-nam-ban`, ngân sách / giá rẻ /
  ven Đà Lạt mỗi thứ một trang LIVE. KHÔNG mở trang tháng/biến thể, không tách theo loại đất/khu, không đổi slug, không gắn tháng vào tựa.
  Căn cứ: Google khuyên một URL lặp lại cho nội dung theo kỳ; chỉ mục đang nghẽn (142/219); mẫu mỗi loại mỗi tháng chỉ 10–49 tin.
  Sổ chờ (cần Chú duyệt, sau hạn khoá tựa): thử MỘT đổi tựa Index có "xã Nam Ban Lâm Hà, Lâm Đồng"; viết lại `/mua-dat-nam-ban-500-trieu-1-ty` theo tầm tiền.
  **Bộ sinh đã vá 26/11:** (1) dòng `llms.txt` dạng `- [tựa](url)` cũng được tự đổi số, số không đơn vị trong dòng llms LIVE cũng thay;
  (2) thay số MỘT LƯỢT bằng bảng tra (trước đây thay nối tiếp nên 2,4→2,3 rồi 2,3→2,1 dây chuyền) và cặp không đổi vẫn tính để bắt trùng;
  (3) "(mốc d/m/yyyy)" cũng đổi; (4) chỉ đổi `dateModified`/`lastmod` của Index khi khối số hay FAQ đổi thật.
  **Trang `/en/land-prices-nam-ban` sửa tay MỖI THÁNG** cùng lúc viết khối "Tín hiệu" (đoạn "November against October" là chữ kể, không tự đổi được);
  `tools/check-idx-stale.py` chạy trong lượt tuần, báo `::warning::` khi trang LIVE / trang EN / dòng llms còn ngày đo hay kỳ cũ.
- **batdongsanonline.vn DỪNG HOẠT ĐỘNG (~22/11/2026)** — trang chủ là thông báo dừng, mọi trang danh mục 404; lượt W48 (23/11)
  bị luật dừng chặn vì "nguồn về 0". Đã gỡ khỏi ma trận `index-weekly.yml` + `so-sanh-vung.yml`, thêm `RETIRED` trong `aggregate.py`
  (nguồn đóng cửa về 0 không tính là bị chặn), `n_src` 7 → 6, `meta.method` + Dataset ghi "batdongsanonline.vn tới 15/11/2026".
  Tin cũ của nguồn này vẫn nằm trong các tháng đã đo. Nguồn khác đóng cửa thì làm y vậy, đừng tắt luật dừng.
- **Nguồn ghi "7 trang"** (nay 6) = danh sách quét trong `meta.method`, không đếm theo tháng có tin (mogi
  tháng 9 = 0 tin nhưng vẫn là nguồn). Có `nambanvillas.vn` (web cùng chủ) trong danh sách — đã khử
  trùng với 6 nguồn còn lại; chưa ghi chú xung đột lợi ích trên trang, cân nhắc sau.
- **Index KHÔNG có nghe bài (Chú chốt 25/9/2026: "trang này index thì không cần có file đọc").**
  Trang có `<meta name="pm-audio" content="none">` → `panorama-utils.js` không chèn nút, và
  `scripts/gen_audio_edge.py` bỏ qua file (cả `audio-auto` lẫn `generate-audio-free`). MP3 cũ đã xóa.
  Đừng dispatch audio cho slug này; đừng đổi meta về đường dẫn mp3. Cơ chế `content="none"` dùng
  được cho mọi trang bảng số sau này.
  **Đã rà toàn site 25/9/2026 (164 trang vi có container):** chỉ thêm hai trang cùng loại — `/brief`
  (mục lục các số Brief, 63 từ đọc) và `/nam-ban-co-gi-moi` (danh sách cập nhật, 68 từ) — đều đổi
  sang `none`, MP3 xóa. Các hub `/dat` `/dau-tu` `/nam-ban` `/hoi-nhanh` `/trao-doi` `/doc-lo-dat`
  vốn không có container nên chưa bao giờ có audio. Bài ngắn nhưng là văn (`/dac-san-nam-ban` 279 từ,
  `/mot-ngay-o-nam-ban` 338 từ) GIỮ audio. Trang mới dạng danh sách/bảng/hub → đặt `none` ngay từ đầu.
  **MỞ RỘNG 27/9/2026 (Chú chốt: "bỏ hết audio ở các bài tiếng nước ngoài; các bài tiếng Việt như Index, báo cáo,
  nhiều số liệu và phức tạp cũng bỏ luôn"):** (1) **Mọi trang ngoại ngữ (en/fr/zh/ko/ja) KHÔNG có audio** — code đã
  chặn sẵn (`panorama-utils.js` bỏ qua khi `lang≠vi`, `gen_audio_edge.py` bỏ qua trang ngoại ngữ); đừng mở lại, đừng
  gắn MP3. Lý do: không giúp lên top/AI, giọng máy nước ngoài đọc sai tên tiếng Việt, tốn công bảo trì. (2) **24 bài
  tiếng Việt dày số liệu đổi sang `content="none"`, MP3 đã xóa** (thư mục audio 458 → 383 MB): bảng giá đất, khí hậu,
  chi phí trồng cà phê, chi phí san lấp, chi phí đất đai, lên thổ cư, xây nhà nhỏ bao nhiêu tiền, thuê người làm vườn,
  sào bơ lời bao nhiêu, mua vườn cà phê, đấu giá, đất giá rẻ, tuyến tránh, du lịch nông nghiệp, quy hoạch chung, bản đồ
  quy hoạch, quy hoạch 2050, chuyển mục đích, đất vườn xây được gì, tách thửa, đường Hà Bắc, Lâm Hà trước/sau sáp nhập,
  xã Nam Ban Lâm Hà, đọc tin rao. Cách chọn: lời đọc dày số (≥ ~50 con số/1.000 từ) hoặc có bảng giá/chi phí/số liệu/
  quy định. **GIỮ audio** cho bài văn có bảng so sánh bằng chữ ("Muốn gì / Nghiêng về", Nam Ban hay D'ran…), bài
  mùa vụ, bài chuyện. **Bài mới thuộc loại số liệu/chi phí/quy định/báo cáo → đặt `none` ngay khi dựng**, đừng để
  `audio-auto` sinh rồi mới gỡ.
  **Rà lại 5/11/2026 (Chú nhắc "không phải bài nào cũng có audio"):** 35 trang vi đặt `none`, 0 MP3 sót; 0 trang ngoại ngữ
  có audio; 153 trang vi có audio. Lượt sinh lại 33 bài ngày 4/11 chỉ đụng bài vốn đã có audio (script bỏ qua trang `none`).
  Bảy bài đăng sau 27/9 có audio do `audio-auto` tự sinh (`/nam-ban-chua-lanh`, `/trung-thu-nam-ban`, `/dat-phan-lo-nam-ban`,
  `/nam-ban-giong-vung-nao-tren-the-gioi`, `/vung-ven-da-lat-nao-tot-nhat`, `/mua-dat-nam-ban-can-kiem-tra-gi`,
  `/kinh-doanh-bat-dong-san-nam-ban`) — đã xét theo luật trên, có người phản biện: cả bảy là văn, sự kiện, so sánh bằng chữ,
  hướng dẫn (số và quy định chỉ một hai câu rồi dẫn sang bài `none`), nên **GIỮ audio cả bảy**. Đừng rà lại bảy bài này.
- **og:image của Index = ảnh Chú thiết kế** (`/images/namban-index.jpg`, 1200×630, có chữ trên hình —
  ngoại lệ Chú cấp 25/9/2026 cho riêng trang này, không áp cho bài thường). Ảnh cũ `namban-index-gia-dat.jpg` đã xóa.
- Giọng (CHỈ trang `/namban-index`, không phải luật toàn site — xem §2.1): thân bài "chúng tôi"; "tôi" chỉ trong khối trích có nút chép (`#khong-phai-da-lat-gia-re`)
  và **câu chốt founder ở cuối bài** (`figure.idx-coda`).
- **Câu chốt founder cuối bài — ĐÃ CHỐT 25/9/2026 sau 3 demo (Chú chọn bố cục B + kiểu chữ A, bỏ
  nhãn "Lời kết").** Sau FAQ, trước nút Chia sẻ. Dải rộng hết màn hình, nền forest 10 % pha lên
  `--paper` (xanh pha be, không thêm màu mới). Bên trong: cột 740px canh trái, một đường kẻ dọc 1px
  `--forest`; hai đoạn Fraunces 300 chữ đứng, màu ink; câu hỏi cuối tách dòng riêng, Fraunces 400 màu
  `--forest-deep` (không phóng to); vạch 36px clay-soft; tên Fraunces nghiêng; "Người sáng lập Namban
  Panorama" và "Tháng 9/2026" in hoa nhỏ giãn chữ, mỗi thứ một dòng. Đã thử và BỎ: dải xanh đậm + dấu
  ngoặc to + chữ phóng lớn (Chú: "quá lố"); một đoạn trơn không nền (Chú: "nhìn y chang ở trên").
  Giữ nguyên văn Chú, không nút, không thêm nhãn. Câu dẫn Chú viết ("Giá rao bán là thứ dễ nhìn thấy nhất…")
  nằm ở mục 03, không ở header.
- **Đường liên hệ & ký tên (25/9/2026, sau khi đóng vai 5 tệp khách):**
  (1) **Dòng ký tên đầu trang** dưới dòng kỳ: *"Đo và tổng hợp bởi Namban Panorama, tại Nam Ban · cách đo"*
  (dẫn `#du-lieu`). Đã tra: ký "team" / "đội ngũ" / "nhóm nội dung" bị người đọc và AI coi là vô danh,
  giảm tin; tin nhất là nói rõ **ai làm · làm cách nào · ở đâu** (đúng ba câu Google hỏi người chấm).
  KHÔNG dùng chữ "team", "đội ngũ". Tên Chú giữ ở câu chốt cuối bài.
  (2) **Khối liên hệ trầm nằm TRONG dải câu chốt founder**, ngay dưới ký tên — `panorama-utils.js` ưu
  tiên đặt vào `#pm-endcontact-slot` nếu trang có. Trang khác không có slot thì giữ chỗ cũ.
  (3) **Câu hỏi của khối liên hệ theo từng trang** — dict `QS` trong `panorama-utils.js`. Index:
  *"Muốn biết một lô cụ thể đang chốt quanh mức nào?"* (khớp câu người đọc tự nảy ra sau khi trang nhắc
  "giá rao chưa phải giá chốt"). Trang không có trong `QS` giữ câu mặc định. Vẫn không nút, không "ngay".
  (4) **Giải nghĩa "trung vị"** một dòng dưới H2 mục 01. Neo `#du-lieu #tin-hieu #hub` có
  `scroll-margin-top:96px` để không bị thanh menu che khi bấm.
- **Sổ chờ Index (mở khi đủ dữ liệu, Luật 14):** mục "Kỳ trước" mỗi tháng một trang khi bảng có ≥3
  tháng liền · sparkline SVG khi ≥4 kỳ · bảng so Nam Ban / Nam Hà / Tà Nung khi tự đo được cả ba với
  ngưỡng 10 tin (không lấy số trang khác điền vào, Luật 23). Cố ý KHÔNG làm dù trang xịn có: chỉ số
  điểm chuẩn hoá, dự báo 1 năm, thang nóng/nguội, màu xanh/đỏ tăng giảm, chart JS, PDF, paywall.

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

## 4. DEPLOY & MÔI TRƯỜNG

- Push `main` → Vercel tự build production `nambanpanorama.com`.
- **VERCEL ĐÔI KHI NHỠ WEBHOOK — không tự deploy commit (gặp thật 26/7/2026).** Dấu hiệu: sửa/thêm
  ảnh rồi mà web không đổi, ảnh mới báo 404 dù đã commit+push đúng (ảnh cũ vẫn sống). Cách chữa:
  **đẩy 1 commit rỗng ép build** — `git commit --allow-empty -m "ép deploy" && git push origin main`.
  Vercel nhận commit mới → build lại → mọi thay đổi tồn đọng lên hết. Đây KHÔNG phải lỗi repo,
  đừng đi sửa code. (Hôm đó Chú test nhiều lần thấy "chưa sửa" thực ra là đang xem bản cũ do nhỡ deploy.)
- **VERCEL CHỈ CHO 100 LƯỢT DEPLOY/NGÀY (kinh nghiệm Villas 25/9/2026 — Villas đã dùng hết).** Dấu hiệu:
  đã lên `main` mà web vẫn bản cũ, status commit ghi `Deployment rate limited — retry in 24 hours`.
  Panorama ngày 25/9 có 49 commit lên `main` (bot fb/social/audio/index cũng tính). Luật:
  (1) `vercel.json` tắt deploy cho mọi nhánh `claude/*` (đã có) — đồng bộ nhánh trợ lý không tốn lượt;
  (2) **gom nhiều sửa nhỏ vào một commit**, đừng đẩy lẻ từng chữ; (3) **chưa thấy `success` ở
  `https://api.github.com/repos/doanquocduyet/namban-panorama/commits/<sha>/status` thì chưa được báo
  "đã lên web"**; thấy `rate limited` thì báo Chú, không đẩy thêm commit rỗng (commit rỗng cũng tốn lượt).
- **Nếu push bị `403` / "Resource not accessible by integration"**: GitHub App của Claude
  **chưa có quyền Contents: Write** trên repo (không liên quan public/private). Đây là việc
  Chú phải tự cấp — dán link + hướng dẫn từng bước, rồi chờ Chú xác nhận mới push lại.

### Báo cáo từ khoá GSC Panorama + Villas — MÃ HOÁ, KHÔNG ĐỂ CHỮ TRƠN (4/10/2026)
- Repo này **công khai**. Chú cấp service account Panorama quyền đọc `sc-domain:nambanvillas.vn` và chọn giữ số riêng
  tư → `scripts/gsc_queries.py` ghi báo cáo Panorama, Villas và bảng so 2 web vào thư mục tạm, `tools/gsc-encrypt.sh`
  mã hoá (AES-256 + RSA-OAEP, khoá công khai `scripts/gsc-public.pem`) rồi mới commit `docs/gsc-private/latest.*` và
  `<ngày>.*`. Workflow `gsc-report.yml`, thứ Hai hằng tuần. **Không bao giờ commit báo cáo từ khoá dạng chữ trơn.**
- **Khoá mở:** Google Doc "namban-panorama — khoá mở báo cáo GSC (đừng xoá, đừng chia sẻ)" trong Drive
  nambanpanorama@gmail.com (id `1SRBcAKlaUR_8LEdzB_8iHz36P4n351pqIHvsIh3jJZs`). Mở: đọc Doc bằng Drive MCP → lưu vào
  scratchpad → `tools/gsc-decrypt.sh <file> latest <scratchpad>/gsc`. Khoá và bản giải mã chỉ ở scratchpad, không vào repo.
- Không tạo được repo riêng (GitHub App 403), không đọc được artifact — nên chọn cách này. Bản Panorama 1/10/2026 từng
  commit chữ trơn (`d2cc69c`), đã gỡ khỏi cây; lịch sử git vẫn còn, chỉ số của Panorama.

### Chạy Playwright QA (môi trường web session)
- Môi trường 11/2026: Playwright và Chromium cài sẵn — `require('playwright')` (chạy với `NODE_PATH=$(npm root -g)`)
  và `chromium.launch()` không tham số. Đường dẫn cũ `/opt/pw-browsers/chromium-1194/...` đã không còn (vấp 5/11/2026).
  Máy nào báo thiếu trình duyệt thì dùng `executablePath: '/opt/pw-browsers/chromium'`. KHÔNG chạy `playwright install`.

---

## 5. AEO / SEO / GEO — hướng tối ưu thường trực

**NEO VÙNG — ĐÃ CHẠY HẾT MỘT LƯỢT, ĐÓNG SỔ (Chú chốt 2/9/2026).** Quét toàn bộ H2 và
FAQ trang `lang="vi"`: **638 ca thiếu neo**, lọc theo bốn luật dưới còn **20 ca đáng
neo**, đã làm. 618 ca còn lại **cố ý bỏ** — không phải quên, không rà lại. Ba nhóm bỏ
lớn nhất: **291 ca là H2 tu từ hoặc nhãn mục** (không phải câu hỏi, neo vào là giết
câu); **150 ca không nói về vật thể trong vùng**; **116 ca không thuộc ba nhóm ưu tiên**.
Bốn luật lọc (dùng lại cho mọi đợt sau, và cho bài mới):

1. **Không neo khi sai phạm vi.** Nam Hà là xã riêng. Tà Nung thuộc phường Cam Ly,
   Đà Lạt. Bảo Lộc, Di Linh, D'ran, Đơn Dương, Đức Trọng, Lạc Dương là vùng khác.
   Quy định pháp lý cấp tỉnh → neo **"Lâm Đồng"**, không neo "Nam Ban" (neo hẹp lại
   vừa sai vừa đẩy người Bảo Lộc, Di Linh ra khỏi kết quả). Câu so sánh hai vùng →
   không neo bên nào. Khái niệm toàn quốc (sổ chung, vi bằng, công chứng, thuế, "một
   sào là bao nhiêu mét vuông") → không neo.
2. **Không neo khi câu đã có neo khác** — tên riêng đủ mạnh (thác Voi, chùa Linh Ẩn,
   Liên Khương, ĐT.725, hồ Bãi Công, cầu Tổng Đội) hoặc đã có địa danh vùng.
3. **Không neo khi giết câu.** Câu đang chủ động sửa hiểu nhầm (*"Chùa Linh Ẩn ở
   đâu?"* — người cần đọc chính là người gõ câu chưa có "Nam Ban"). Nhãn khu có mô tả
   thơ. Câu hỏi mà đáp án chính là tên vùng (*"Mê Linh thuộc xã nào?"*). H2 tu từ,
   không phải câu hỏi. Câu dài sẵn, thêm vào vượt hai dòng ở 360.
4. **Mỗi bài tối đa 3 câu** (hub `/hoi-nhanh` tối đa 5), chọn theo thứ tự: câu định vị
   → câu về giá hoặc tiền → câu quyết định mua. Cách viết: **"ở Nam Ban"**, không ghép
   liền, cho khớp nếp site.

**NGOẠI LỆ HUB `/hoi-nhanh` (Chú chốt 24/9/2026: "quá nhiều câu thiếu chữ Nam Ban"):**
trần "hub tối đa 5" ở luật 4 KHÔNG áp cho hub này nữa — đã neo 22/22 câu còn thiếu, 50/50
câu có "Nam Ban". Cách neo vẫn theo luật 1–3: khái niệm toàn quốc thì neo qua **đối tượng**
("Sổ riêng khi mua đất Nam Ban là gì?", "Sang tên sổ đỏ đất Nam Ban mất bao lâu?"), không
biến khái niệm thành thứ riêng của Nam Ban; câu đón người chưa biết Nam Ban thì thêm vế
("…gần Đà Lạt, Nam Ban có hợp không?") thay vì thay hẳn. Đổi câu hỏi thì đọc lại đáp (Luật 15)
— 22 câu đã đọc từng cặp. Sửa cả `.qa-q` lẫn `FAQPage`. Đừng "sửa lại" về 5.

**Bài MỚI viết đúng neo ngay từ đầu** (một dòng kiểm trong phiếu content), không đi vá
bài cũ. Cùng nguyên tắc này áp cho mọi sổ rà tương tự — 52 ca contrast màu cứng, 34 màu
ngoài palette, entity graph, card title dài: đã cân nhắc và **cố ý bỏ**.

**Neo bằng tên vùng ĐÚNG PHẠM VI, không mặc định "Nam Ban".** Ba bẫy đã vấp thật:
Nam Hà là **xã riêng** (Nam Hà + Phi Tô), cạnh Nam Ban chứ không thuộc — neo vào là tạo
lỗi địa lý. Tà Nung thuộc **phường Cam Ly, Đà Lạt** — câu so sánh Tà Nung ↔ Mê Linh mà
neo "ở Nam Ban" là gán nhầm. Câu về **quy định tách thửa** áp cho cả tỉnh nên phải neo
"ở Lâm Đồng" — neo "ở Nam Ban" vừa sai vừa đẩy người Bảo Lộc, Di Linh ra khỏi kết quả.

**KHÔNG neo khi câu đang chủ động sửa hiểu nhầm.** Ví dụ thật: *"Chùa Linh Ẩn ở đâu?"* —
đáp giải thích "nhiều người gọi là chùa Linh Ẩn Đà Lạt, nhưng chùa không nằm trong thành
phố Đà Lạt". Nhét "Nam Ban" vào câu hỏi là giết đúng công dụng của nó, vì người cần đọc
chính là người gõ câu chưa có "Nam Ban".

**Nguyên tắc lọc (thước đo trước khi thêm bất cứ thứ gì):** KHÔNG thêm thành phần nào
nếu nó không phục vụ **đồng thời ít nhất 2 trong 3**: *người đọc · Google · AI*. Cái chỉ
để "chiều Google" mà không giúp người đọc, cũng không tạo tài sản dữ liệu lâu dài → bỏ.
Lợi thế của Panorama là **kho dữ liệu gốc đáng tin** (ảnh tự chụp, số từ văn bản, tọa độ,
là nguồn đầu tiên), không phải mẹo SEO. Mọi tối ưu phải phục vụ mục tiêu đó.
Quy trình xuất bản đầy đủ + checklist: xem `docs/quy-trinh-xuat-ban.md`.

### HAI THỨ ĐÃ ĐỔI Ở PHÍA GOOGLE — GHI ĐỂ KHỎI TỐI ƯU THEO CHUẨN CŨ (tra 22/9/2026)

**1. FAQ rich results đã CHẾT.** Google gắn thông báo khai tử lên tài liệu FAQPage ngày
7/5/2026, tháng 6/2026 gỡ luôn báo cáo và công cụ kiểm (trước đó từ 8/2023 đã thu về chỉ
trang chính phủ/y tế). Site đang có 153 khối `FAQPage`, 1.038 câu.
- **KHÔNG gỡ `FAQPage`.** Google nói rõ để nguyên không sao, và structured data vẫn là thứ
  AI đọc để trích (nghiên cứu 2026: +73% khả năng được chọn). Câu hỏi–đáp ngắn, trực tiếp
  vẫn là dạng nội dung AI thích nhất.
- **Nhưng LÝ DO của §7.3 / §7.3b đã đổi.** Hai mục đó được viết để *tranh ô FAQ trên Google*
  — ô đó không còn. Luật "mỗi câu một nhà, bỏ câu khỏi schema bài khác" **vẫn giữ nguyên**,
  vì nó vẫn đúng cho mục tiêu mới: **AI trích đúng bài nhà**, không trích lung tung hai bài
  cùng câu. Đọc §7.3/§7.3b với mục tiêu đó, đừng đọc là "để hiện rich result".

**2. `llms.txt` gần như không ai đọc.** Gary Illyes xác nhận Google không hỗ trợ, không có
kế hoạch; Mueller ví với thẻ keywords. Ahrefs quét 137.000 site: **97% file `llms.txt`
không hề được đọc** (5/2026); 500 triệu lượt bot AI chỉ 408 lượt chạm `llms.txt`.
- **GIỮ cả `llms.txt` lẫn `llms-full.txt`** — không hại, đã có sẵn, nếu chuẩn này sống lại
  thì mình đi trước.
- **Nhưng đừng để nó CHẶN việc đăng.** Thứ tự ưu tiên khi thêm/sửa bài: HTML đúng → sitemap
  → feed → search-index → *rồi mới* llms. Luật 11 (sửa dữ kiện phải quét cả `.txt`) **vẫn
  giữ** — số sai trong `llms-full.txt` vẫn là số sai. Chỉ là: đồng bộ *entry mới* vào
  `llms-full.txt` được phép làm theo đợt, không bắt buộc ngay trong commit đăng bài.
- Đây là chi phí bảo trì thật với lợi ích chưa chứng minh. Luật 25 (nuốt mất 5 bài) sinh ra
  từ chính việc đồng bộ file này. Cân nhắc lại khi có bằng chứng bot đọc.

**3. Cái thật sự ăn điểm với AI (2026), và site đang ở đâu:** độ tươi (bài được trích tươi
hơn ~26% — site: trung vị 18 ngày, cũ nhất 26, **giữ nếp này**) · entity graph 15+ thực thể
nối (đã có `@id` cố định) · structured data (đủ) · **brand mentions mạnh gấp ~3 lần backlink**
(việc ngoài repo — Facebook/IG/Threads đang chạy là đúng hướng). Ưu tiên tối ưu theo bốn
thứ này, không theo mẹo cũ.

### PANORAMA KHÔNG ĐĂNG MỌI TIN CỦA XÃ (Chú chốt 18/9/2026)

**Chỉ đăng tin giải thích được nó đổi gì trong đời sống thật.** Đăng hết mọi buổi họp thì
authority loãng, và site thành trang tin địa phương thay vì nơi hiểu vùng. Trước khi nhận một
bản tin của xã, hỏi: *người đọc của mình đổi được việc gì sau khi đọc?* Không trả lời được thì
không đăng — kể cả tin đúng, kể cả tin mới.

**Tin đã nhận thì là fresh-news node, KHÔNG phải bài evergreen.** Đừng viết dài thêm cho "đủ
bài", đừng biến nó thành trang giải thích khái niệm — khái niệm đã có nhà riêng thì để nhà đó
giữ. Ghi đúng điều đã công bố, nói rõ chỗ bản tin KHÔNG nói, rồi dẫn sang bài chuyên sâu.

**Ba slug đã cân nhắc và KHÓA — đừng đề xuất lại:** `/chuyen-doi-so-nam-ban` (chưa đủ dữ liệu,
mở ra là trang mỏng — `/so-hoa-nam-ban` đang giữ vai này) · `/dich-vu-cong-truc-tuyen-nam-ban`
(Panorama không hướng dẫn thủ tục) · `/to-cong-nghe-so-cong-dong-nam-ban` (bản tin không có dữ
liệu về mô hình tại Nam Ban).

**Ngoại lệ chú chốt 5/10/2026:** `/thu-tuc-len-tho-cu-nam-ban` được viết thủ tục chi tiết theo hồ sơ thực tế chú làm. Không áp
ngoại lệ này cho bài khác khi chưa có chú duyệt. Vai 3 bài: `/chuyen-muc-dich` = có chuyển được không · `/thu-tuc-len-tho-cu`
= làm thế nào · `/len-tho-cu-het-bao-nhieu-tien` = tốn bao nhiêu.

**Luật viết kèm:** mô hình chung ≠ sự thật về Nam Ban. Ca thật 18/9/2026 ở
`/nam-ban-tap-huan-chuyen-doi-so-2026`: bản đầu tả Tổ công nghệ số cộng đồng là "người quen mặt
trong thôn, được tập huấn rồi về chỉ lại" — đó là mô tả mô hình nói chung, còn bản tin của xã
**không hề nói thành phần tổ**. Đã sửa thành "mô hình này nói chung hoạt động ở cấp thôn" kèm
một câu nói thẳng là bản tin không mô tả. Cùng họ với Luật 23.

### FAQ CHO TÊN RIÊNG — KILL LIST, ĐÃ CÂN NHẮC VÀ CỐ Ý BỎ (Chú chốt 7/9/2026)

Có một lỗi hệ thống đáng bắt: **bài liệt kê tên riêng mà không có FAQ cho từng
tên**. Bài kể tám cái hồ, hai chục tên thôn, rồi chỉ ba FAQ chung — người ta gõ
TỪNG tên một, mình chỉ mở cửa cho câu tổng. Mất long-tail ở chỗ dễ thắng nhất,
vì tên riêng địa phương gần như không ai cạnh tranh. Rà bằng
`python3 tools/scan-faq-coverage.py`.

**Nhưng ba nhóm dưới đây ĐÃ QUYẾT BỎ. Đợt rà sau gặp lại thì đừng quyết lại từ đầu.**

1. **Tên đã có bài riêng → KHÔNG thêm FAQ ở bài khác.** Đây là chống
   cannibalization đúng chỗ. Mỗi tên chỉ có MỘT nhà. Đã đóng: `hồ Bãi Công` ở
   `/ho-tron-nam-ban` và `/dat-trung-tam-nam-ban` · `hồ Từ Liêm` ở
   `/ho-bai-cong-nam-ban` · `hồ Đông Thanh` · `thác Voi` · `chùa Linh Ẩn` ·
   `cầu Tổng Đội` và `cầu Tiền Lâm` ở mọi bài không phải `/cau-tong-doi-nam-ban`
   (bài đó đã có 7 FAQ phủ cả hai tên, kể cả tên trên giấy tờ).
   **Cách nhận ra nhà của một tên:** vai trò nội dung thắng số đếm — bài *về* cái
   đó là nhà, không phải bài nhắc nó nhiều nhất. Ví dụ `chợ Thăng Long` được
   `/ho-bai-cong-nam-ban` nhắc 5 lần, `/cho-nam-ban` nhắc 4 — nhà vẫn là
   `/cho-nam-ban`, vì bài kia chỉ dùng chợ làm mốc chỉ đường (§7.4).

2. **Mốc là cơ sở kinh doanh → KHÔNG FAQ, KHÔNG link, KHÔNG đứng tên giới thiệu.** *(Thu hẹp 19/11/2026 — Chú: "Panorama là hub
   của Nam Ban, được quyền viết tất cả, cùng key nhưng góc nhìn chứ không bán hàng": luật này chỉ áp khi tên đứng làm mốc giới thiệu/quảng
   cáo trong bài khác. Một khu dự án hay khu biệt thự có tên mà người ta tìm thì ĐƯỢC có bài phân tích riêng, xem §1b.)*
   `Nacasoo Hill` · `Phương Minh Farm` · `HT86` · `Hualong` · `King Coffee` và mọi
   tên cùng loại. Chỉ được nhắc tên làm mốc chỉ đường. Bộ quét cố ý không bắt
   nhóm này (nó không có danh từ chỉ loại đứng trước) — **đừng đi đọc tay để bù**.

3. **Mốc nằm ngoài vùng → KHÔNG neo FAQ vào bài Nam Ban.** Ca thật đã loại:
   `Suối Vàng` (ở Đà Lạt), `đèo Bảo Lộc`, `đèo Gia Bắc`, `đèo Đa Mi`,
   `đèo Ngoạn Mục`, `QL55`, `QL27` — mấy cái này xuất hiện ở `/duong-di-nam-ban`
   và `/dat-gan-da-lat` như chặng đường, không phải thực thể của vùng. Neo vào là
   kéo bài lệch vùng, sai §5 luật lọc 1.

### GROUND TRUTH — RỪNG THÔNG Ở NAM BAN (Chú chốt 9/9/2026)

**Rừng thông ở Nam Ban: CÓ nhưng ÍT.** Và cái có thì **phần nhiều là đồi thông người dân
tự trồng trên đất của họ, KHÔNG phải rừng nhà nước**. Người ta trồng để giữ đất, lấy gỗ,
hoặc đơn giản là thích.

**Hai hệ quả, cả hai đều đảo trục bài:**

1. **Lô giáp thông là lô HIẾM**, không phải chuyện gặp thường. Cấm viết kiểu "ai đi xem
   đất vài lần cũng gặp" — đó là viết bài trụ cho tình huống hiếm.
2. **Tầm nhìn ra thông KHÔNG mặc định ổn định.** Vạt thông bền hay không **tùy chủ vạt
   thông** — họ có quyền làm gì với đất của mình. Cấm câu "rừng do nhà nước quản lý thì
   ổn định hơn" đứng làm vế chính; vẫn có vạt nhà nước, nhưng đó là thiểu số ở đây.
   Câu hỏi thực tế không phải *"rừng loại gì"* mà là **"thông của nhà ai"**.

Viết **"phần nhiều"**, không viết "tất cả". Và **cấm cấu trúc câu `phần nhiều rừng thông
ở Nam Ban là…`** — nó ngầm nói rừng thông nhiều. Quét `phần nhiều rừng thông` phải = 0.
Đã áp cho `/dat-giap-rung-thong-nam-ban`, `/xay-nha-giap-rung-thong-nam-ban`,
`/view-panorama-nam-ban`, `llms.txt`, `llms-full.txt`.

### PHÍ 0 ĐỒNG KHI LÀM THỦ TỤC TRỰC TUYẾN — KHÔNG ĐƯA VÀO BÀI (đóng sổ 9/9/2026)

Có phiếu nhắc **Nghị quyết 51/2025/NQ-HĐND Lâm Đồng** quy định mức thu 0 đồng với phí,
lệ phí khi làm dịch vụ công trực tuyến. **Tra hai lần, không xác minh được văn bản của
Lâm Đồng.** Cái tra ra là nghị quyết CÙNG LOẠI của tỉnh khác: An Giang 14/2025, Bà Rịa –
Vũng Tàu 08/2025, Quảng Ngãi 05/2025, TP.HCM 411. Đây đúng kiểu lấy số hiệu của tỉnh này
gán cho tỉnh kia — cùng họ với Luật 23.

**Chưa có văn bản Lâm Đồng thì KHÔNG ghi con số nào**, §2.6. Muốn mở lại thì phải có số
hiệu tra được trên cổng HĐND tỉnh Lâm Đồng, không lấy từ bài báo tổng hợp nhiều tỉnh.

### SỔ CHỜ — `/mua-lon-nam-ban` CÓ HẠN DÙNG (mở 24/9/2026)

Bài đăng 24/9/2026, ngày cuối đợt mưa dự báo 21–24/9. **Sau 25/9: thêm một dòng cập nhật
đầu bài** ghi đợt mưa theo dự báo đã qua (chỉ ghi điều có nguồn, không tự kết luận thiệt hại),
giữ nguyên phần cách nhìn lô đất khi mưa lớn — đó là phần sống lâu, cụm evergreen
*nhìn đất mùa mưa · xem đất ngày mưa Nam Ban · đất Nam Ban mùa mưa cần nhìn gì*. Slug cố ý không có năm.
**Sửa khung 24/9/2026 (Chú chốt): Panorama KHÔNG gán rủi ro thiên tai cho vùng mình.** Bản đầu có H1
"dấu hiệu sạt lở…", keyword `Nam Ban có sạt lở không` / `sạt lở đất Nam Ban`, FAQ mở đầu "Đất ở Nam Ban
có dễ sạt lở không?", `about` schema "Mưa lớn và sạt lở đất ở Nam Ban", ảnh sườn đồi trọc dưới trời mưa —
tất cả cùng đẩy về một ý "Nam Ban mưa là sạt". Đã gỡ hết, đổi khung sang *cách nhìn một lô đất trong mùa
mưa*. **Luật cho mọi bài sau:** bài về mưa bão, thiên tai, rủi ro môi trường thì H1, title, meta, keyword,
FAQ, schema và ảnh **không tự tạo cụm khẳng định hay gợi rủi ro cho cả vùng** (không "sạt lở đất
Nam Ban", "Nam Ban có dễ sạt lở không", ảnh đồi trọc dưới mưa). **Phân biệt:** câu hỏi có sẵn người ta
thật sự gõ ("Mùa mưa Nam Ban có ngập không?" ở `/mua-mua-nam-ban`) mà đáp thẳng bằng dữ kiện thì GIỮ —
đó là nhà của truy vấn, thường chính là chỗ gỡ nỗi sợ. Đừng đi quét gỡ các câu đó (Luật 14).
Rủi ro nằm ở **từng lô**, nói trong thân bài; dấu hiệu chung thì dẫn nguồn cơ quan chức năng, không
neo "Nam Ban". Thân bài đọc rủi ro trung dung vẫn giữ — cái sai là khung ngoài.
**H1 giữ "mấy ngày này" (Chú chốt 24/9/2026):** bài có ngày đăng và dòng ghi chú ngày, người đọc tự
biết bài viết vào đợt mưa nào — KHÔNG đổi H1 khi thêm dòng cập nhật sau 25/9, đừng đề xuất lại.
Hai số bị gỡ vì không kiểm được nguồn: lượng mưa Sơn Điền 112mm / Đơn Dương 66mm / Lạc Dương
55mm, và chữ "phối hợp UNICEF". Có văn bản gốc thì mới được thêm lại (§2.6).

### ĐỢT 2/10/2026 — DỮ KIỆN ĐÃ KIỂM, ĐỪNG VIẾT NGƯỢC

- **Cầu Tiền Lâm (cầu Tổng Đội): tổng mức đầu tư 32 tỷ đồng.** 26,76 tỷ chỉ là giá trúng thầu gói xây lắp số 07 —
  bản cũ ghi "vốn/tổng vốn 26,75 tỷ" là sai chữ, đã sửa toàn site. Hợp đồng xong 10/11/2027; tới 19/9/2026 đã xong cọc
  khoan nhồi + bệ mố, dự kiến xong **trước tháng 6/2027** (Báo Xây dựng 19/9/2026). Câu viết: "hợp đồng ghi 11/2027,
  dự kiến trước 6/2027" — đừng xóa mốc hợp đồng.
- **Cao tốc Dầu Giây – Liên Khương:** chưa có mốc thông xe cả tuyến. Dầu Giây – Tân Phú mục tiêu cuối 2026 nhưng 4/2026
  bị nhắc chậm (Báo Chính phủ 21/4/2026); Tân Phú – Bảo Lộc tỉnh yêu cầu cơ bản xong mặt bằng 15/10/2026 (Báo Lâm Đồng
  29/9/2026). KHÔNG ghi "Dầu Giây – Tân Phú xong 2027". Nhà: FAQ ở `/duong-di-nam-ban`.
- **Thuế giữ đất:** đất nông nghiệp hộ gia đình, cá nhân miễn thuế SDĐNN tới hết 31/12/2030 (NQ 216/2025/QH15); đất ở
  0,03% phần trong hạn mức (Luật Thuế SDĐ phi nông nghiệp, Điều 7). Nhà: FAQ ở `/chi-phi-dat-dai-nam-ban`.
- **Visa (trang EN `/en/vietnam-visa-long-stay-da-lat`):** miễn 45 ngày cho 24 nước (NQ 44 + NQ 229), e-visa 90 ngày
  25/50 USD (TT 28/2026/TT-BTC, từ 1/4/2026), phạt chủ nhà không khai báo 1–3 khách 3–5 triệu (NĐ 282/2025, từ 15/12/2025).
- **Trang mới đợt này:** `/thue-nha-nam-ban` (nhà của key "thuê nhà Nam Ban"; `/o-thu-…` giữ góc "ở thử trước khi mua"),
  `/en/cost-of-living-nam-ban-da-lat`, `/en/linh-an-pagoda-nam-ban` (cặp hreflang với `/chua-linh-an-nam-ban`).
- **T-20 (đường Hà Bắc) — Chú chốt 2/10/2026:** "chưa có mốc nào được công bố, nhưng đơn vị thi công cố gắng hoàn thiện
  xong trước Tết 2027". Câu cũ "dự kiến xong tháng 11/2026" ở `/nam-ban-co-gi-moi` + `llms` là SAI, đã gỡ. Viết luôn hai vế:
  không có mốc văn bản · mục tiêu của bên thi công là trước Tết 2027. Nhà: `/duong-ha-bac-nam-ban` (H2 + FAQ "khi nào xong").

### ĐỢT 13–14/10/2026 — ÁP BÀI HỌC LÊN TOP CỦA VILLAS (Chú: "làm gì tốt nhất thì làm, không ảnh hưởng top hiện tại")

5 lăng kính rà + 5 người phản biện; chỉ áp sửa đã qua phản biện; KHÔNG đổi title/H1 nào (bộ kiểm 42 trang báo OK).
- **LỆ PHÍ TRƯỚC BẠ ĐẤT TÍNH THEO BẢNG GIÁ — ĐÚNG, ĐỪNG "SỬA" THEO VILLAS.** Bài học số 5 của Villas ("trước bạ tính theo giá
  hợp đồng nếu cao hơn bảng giá, NĐ 10/2022") là quy định CŨ. Từ 1/7/2025: Thông tư 67/2025/TT-BTC Điều 2 bãi bỏ quy định "giá đất
  tại hợp đồng chuyển quyền sử dụng đất cao hơn giá UBND tỉnh ban hành thì tính theo giá hợp đồng" (điểm a k1 Đ3 TT 13/2022), để
  khớp Điều 159 Luật Đất đai 2024. Nghị định 175/2025 chỉ giữ giá hợp đồng cho **hợp đồng mua bán nhà, đất** (đất gắn nhà, không tách
  giá đất) khi cao hơn. Đất vườn, đất nền chuyển nhượng → trước bạ theo bảng giá. Đã bỏ 6 đề xuất sửa phần này; đã báo Chú để Villas kiểm.
- **Thuế TNCN 2% tính trên giá hợp đồng**; hợp đồng không ghi giá hoặc ghi thấp hơn bảng giá (× hệ số, nếu có) thì tính theo mức đó —
  không phải "điểm mới 2026", có từ TT 92/2015, NĐ 253/2026 giữ lại. **Miễn thuế** chỉ cho nhà ở, đất ở DUY NHẤT tại Việt Nam, có quyền
  ≥ 183 ngày, bán trọn; đất nông nghiệp thuần không được miễn (đã sửa câu "bất động sản duy nhất" ở `/ban-dat-nam-ban`, `/nam-ban-thuoc-xa-nao`).
- Đã sửa: "chiều dài" → "chiều sâu" 10 m (`/tach-thua`) · "khu bảo tồn không xây được nhà" → "về nguyên tắc không phát triển đất ở"
  (`/len-tho-cu`) · "thị trấn Nam Ban" thể hiện tại → "thị trấn Nam Ban cũ" (`/cay-xang`, `/chua-linh-an`, `/nam-ban-co-gi`) · QĐ 2786
  "xếp vào nhóm đô thị loại III", không phải "công nhận" · "đã ai cọc chưa" → không tra được, ghi thành cam kết trong giấy cọc
  (`/quy-trinh`) · sổ chung: giấy tay/vi bằng không xác lập quyền, sổ chung chỉ khi tên mình có trên sổ (`/mua-dat-nam-ban`) · câu "giá
  rao và giá chốt chênh đáng kể" (không số đo) → "chưa nguồn nào đo" (Index qua bộ sinh, `/hoi-nhanh`) · 19 chỗ 72 m² cũ trong `llms-full.txt`.
- Link: 12 chữ neo về đúng nhà ("xã Nam Ban Lâm Hà" → `/xa-nam-ban-lam-ha`, "chợ Nam Ban/chợ Thăng Long" → `/cho-nam-ban`, "đèo Tà Nung"
  → `/da-lat-di-nam-ban`, bỏ chữ neo "ở đây/bài này"). Schema: 24 bài nối tác giả `#founder`, 11 bài sửa `image` khớp og, trang chủ
  `dateModified` khớp sitemap (`sync-home-latest.py` giờ bump cả hai). FAQ: gỡ khỏi schema 7 câu có nhà khác (vẫn hiện trên trang); thêm FAQ đúng key "Nam Ban có đáng sống không?" ở nhà của nó.
- **KHÔNG làm, cố ý:** sửa `/truoc-khi-xuong-tien` (để yên dù Villas gợi ý thêm mục "lưu ý") · đổi tựa trang lệch Luật 22 đang có hạng
  (102 trang lệch title/H1, đa số là tựa = H1 + phụ đề) · rải chữ neo "kiểm tra" sang trang mới (đo lại sau 3–4 tuần) · thêm FAQ "cọc bao
  nhiêu" (đã có H2 đúng câu) · số "15 ngày" thủ tục (chưa kiểm được sau NĐ 49/2026).
- **Đã chốt, đừng hỏi lại (Chú 3/11/2026):** giờ chợ đã thống nhất ở bài nhà `/cho-nam-ban` ("họp cả ngày, đông nhất buổi sáng") —
  không mở đợt đồng bộ giờ chợ. Y tế trong xã: "trạm y tế và phòng khám đa khoa Nam Ban" (Chú đã viết); tuyến trên ở Đinh Văn gọi
  "Trung tâm Y tế khu vực Lâm Hà" (Báo Lâm Đồng 28/10/2026), không ghi "Bệnh viện Đa khoa Lâm Hà".
- **Chờ Chú:** lập trường sổ chung ở `/hoi-nhanh` #19 vs #41 · mô tả
  `/chi-phi-dat-dai-nam-ban` "tất cả neo vào bảng giá" (thuế 2% tính theo giá hợp đồng) · "mức 20% trên lãi đã chính thức bỏ" (chỉ là dự
  thảo) · "người thân trực hệ" hẹp hơn luật · trang công khai "Panorama làm nội dung thế nào" · `data/prices.json` dùng tên phân khúc cũ.

### ĐỢT 2–3/11/2026 — RÀ TIN MỚI (176 tin, 2 đợt, có kiểm chéo) — DỮ KIỆN ĐÃ KIỂM, ĐỪNG VIẾT NGƯỢC
Báo cáo đầy đủ nằm ở scratchpad phiên 2/11 (không vào repo). Chú gật "làm nhóm I + II" ngày 3/11/2026.
- **Đô thị loại III:** văn bản công bố là **QĐ 1078/QĐ-UBND ngày 30/3/2026** (hiệu lực từ ngày ký), phạm vi "một phần xã Nam Ban
  Lâm Hà (thị trấn Nam Ban trước sắp xếp)", **20,47 km²**, trước đó loại V (QĐ 2739/QĐ-UBND 21/12/2015). QĐ 2786 (6/6/2026, quy hoạch
  tỉnh) chỉ giữ Nam Ban ở loại III. KHÔNG viết "xã Nam Ban Lâm Hà là đô thị loại III" hay "từ 6/6/2026".
- **Miễn giấy phép xây dựng:** điểm g khoản 2 Điều 43 Luật Xây dựng 2025 — nhà dưới 7 tầng, dưới 500 m² sàn chỉ được miễn khi KHÔNG
  nằm trong khu vực xây dựng của quy hoạch chung xã / khu vực có quy chế quản lý kiến trúc. Nam Ban có quy hoạch chung xã (30/6/2026)
  → nhiều khu phải xin phép. Cấm câu "nhà ở thông thường ở Nam Ban gần như không phải xin phép". QĐ 89/2026/QĐ-UBND (hiệu lực
  28/10/2026): giấy phép xây dựng CÓ THỜI HẠN, nhà ở riêng lẻ tối đa 2 tầng, 8 m, 500 m² sàn, tồn tại tối đa 5 năm.
- **Chậm đăng ký biến động (sang tên):** quá 30 ngày phạt 2–3 triệu đồng (khoản 2 Điều 16 NĐ 123/2024, sửa bởi NĐ 281/2026). Câu cũ
  "phạt tới 25 triệu (NĐ 125/2020)" là SAI — NĐ 125/2020 là nghị định phạt về thuế.
- **Hồ Ba Đình:** sáng 25/10/2026 chỉ là trồng cây và **gắn biển** công trình "Công viên cảnh quan Hồ Ba Đình"; giai đoạn 2 phấn đấu
  2027. KHÔNG viết "khánh thành", "đã xong giai đoạn 1".
- **Hà Nội – Lâm Đồng:** chiều 24/10/2026 ký biên bản ghi nhớ hợp tác 8 lĩnh vực, cấp tỉnh – thành phố, không có số tiền. Không viết
  "hợp tác toàn diện", không gán thành chương trình riêng của xã.
- **Cao tốc:** Tân Phú – Bảo Lộc (HĐND 28/10) và Bảo Lộc – Liên Khương (HĐND 8/10) đều mục tiêu thông xe kỹ thuật quý III/2028, khai
  thác quý IV/2028; Dầu Giây – Tân Phú (Đồng Nai) chưa có mốc → vẫn "chưa có mốc thông cả tuyến".
- **Liên Khương:** dừng hẳn phát thanh thường lệ từ 5 giờ 1/11/2026. Từ 14/10/2026 một phần xã Nam Ban nằm trong vùng cấm, hạn chế
  bay flycam quanh sân bay (VB 18597/UBND-NC 27/10/2026). Scoot Đà Lạt – Singapore tới 2/11/2026 chưa xác nhận đôn lịch.
- **Giá kén:** "240.000–245.000đ/kg đầu 2026" là số của 4 xã ở Đắk Lắk (Luật 23) — đã gỡ. Giá kén chỉ ghi kèm nguồn Lâm Đồng + ngày.
- **Thác Voi:** di tích thắng cảnh quốc gia 2001; đóng hoàn toàn từ 2021 sau hai lần thu hồi dự án (2008, 2021); tỉnh đang chọn nhà
  đầu tư (Báo Lâm Đồng 11/9/2026). Tháng 7/2026 xã yêu cầu một hộ dừng thu 60.000 đồng/khách xuống chân thác — không phải vé chính
  thức. Không nêu tên hộ.
- **Số Index tháng 9 cũ (4,06 / 2,33 / 1,37 / 3,16)** đã gỡ khỏi `/en/land-prices-nam-ban` và hai bài thị trường; bài MXH 1/10 đính chính
  qua `social-fix.yml` (mục hàng đợi được gắn `key: thi-truong-dat-nam-ban-2026` ngày 3/11).
- **Kiểm 20/11/2026:** Luật Đất đai (sửa đổi) và Luật KDBĐS (sửa đổi) mới qua UBTVQH 17/11, CHƯA thấy nguồn xác nhận Quốc hội biểu quyết
  (lịch dự kiến 21/11 trở đi). Luật Đấu giá tài sản (sửa đổi, bổ sung): MỘT bài báo (Người Đưa Tin 20/11) ghi Quốc hội thông qua sáng 20/11,
  475/482 phiếu, hiệu lực 1/7/2027; tiền đặt trước đấu giá QSDĐ giao đất ở cho cá nhân 20–50 % giá khởi điểm (dự án 10–20 %); trúng rồi từ
  chối/không nộp tiền có thể bị cấm đấu giá loại tài sản đó 6 tháng – 5 năm. Chưa có nguồn thứ hai/văn bản → CHƯA sửa `/dau-gia-dat-nam-ban`
  (bài ghi mức 5–20 % của luật 2024; các phiên ở Nam Ban tới nay là tài sản thi hành án, ngân hàng — không thuộc nhóm 20–50 %). Có văn bản thì
  thêm một câu có mốc hiệu lực vào mục tiền đặt trước, không đổi số các phiên đã ghi.
- **Chờ văn bản:** kỳ họp Quốc hội thứ 2 khóa XVI (bế mạc khoảng 21/11/2026) — Luật Đất đai sửa đổi (ĐÃ THÔNG QUA 21/11/2026, hiệu lực 1/7/2027 — xem đợt 27/11), Luật
  KDBĐS sửa đổi (dự thảo bỏ yêu cầu môi giới phải lập doanh nghiệp), thuế 0,2 % đất bỏ hoang (đề xuất từ 1/1/2027) · dự thảo bổ sung
  bảng giá đất Lâm Đồng · 3 phường mới (Đức Trọng, Hàm Thuận Nam, Cư Jút; Nam Ban không có) · kết quả đấu giá 13/11/2026.
- **Không dùng:** tin chỉ có ở Dân Việt (trang chặn máy đọc — đường Buôn Chuối "đã thảm nhựa", 34,5 tỷ đầu tư công, đề án 1.000 ha rau
  hoa, nhà đầu tư thuê đất thác Voi) cho tới khi đọc được bản gốc · diện tích cây trồng "tại Nam Ban" trong Báo Lâm Đồng 25/10 (vô lý về
  số học) · thu ngân sách 195 tỷ / 187 tỷ (giữ số xã sửa 10/10: 192 tỷ, 159 %) · 5.500 ha cà phê (chưa gom số).

### ĐÈO CẢ – 3.980 HA — NHÀ LÀ `/deo-ca-nam-ban` (phiếu ô content, Chú duyệt 14/12/2026)
- Đã đối chiếu 4 báo (Báo Lâm Đồng 11/12, Báo Đầu tư, Người Quan sát, 1Thegioi 12/12/2026): chiều 11/12/2026 liên danh CTCP Tập đoàn Đèo Cả + Công ty
  TNHH MTV Thương mại Đầu tư Trí Tín đề xuất hai tuyến BT, tổng mức sơ bộ khoảng 19.427 tỷ cho CẢ HAI tuyến (chưa tách): Liên Khương – Đà Lạt (xã Hiệp Thạnh →
  phường Cam Ly, khoảng 23 km, đường đô thị 4 làn) + tuyến nối Lâm Hà với cao tốc Liên Khương – Prenn (khoảng 9 km, giao tuyến kia tại Km9+00). Quỹ đất đề xuất
  thanh toán: khu đô thị du lịch, nghỉ dưỡng Nam Ban khoảng 3.980 ha (khoảng 34 % của 11.753,83 ha), 9 ha đường Trần Quốc Toản (phường Xuân Hương), chợ cũ Bảo Lộc
  10.470 m². Tỉnh giao Sở Xây dựng khảo sát tuyến, Sở Tài chính + Sở Nông nghiệp và Môi trường rà soát quỹ đất, đặc biệt đất rừng; ưu tiên tuyến số 1.
  Con số "40.000 tỉ" ở tựa 1Thegioi là CỘNG thêm dự án đường ven biển của liên danh CII (20.790 tỷ) — KHÔNG phải của Đèo Cả. Chưa có ranh, bản đồ, thôn,
  chủ trương đầu tư; không báo nào nối với Novaland hay tuyến đường động lực. Có bản đồ/chủ trương thì cập nhật bài nhà + mục tin + hàng đợi `key` riêng.
- Ảnh `nam-ban-toan-canh-nong-nghiep-flycam.webp` (đang ở `/brief-01`) có vạch đỏ khoanh lô kiểu tin rao — trái Luật 20; chưa gỡ, chờ Chú.

### KING COFFEE Ở NAM BAN — NHÀ LÀ `/ca-phe-nam-ban-ai` (phiếu ô content, Chú duyệt 5/11/2026)
- Ba mốc, đừng viết ngược: tháng 7/2026 khảo sát (thí điểm khoảng 10 ha) · 29/9/2026 đề xuất (tối thiểu 300 ha, 150–200 hộ, nhà máy
  sơ chế 3–5 ha, IoT 20–30 ha) · **4/11/2026 ký biên bản ghi nhớ ba bên** UBND xã + Công ty TNHH AI Coffee Academy (thuộc TNI King
  Coffee) + Hợp tác xã Cà phê Nam Ban: vùng nguyên liệu khoảng 300 ha, vườn mẫu khoảng 50 ha (thí điểm tháng 1–6/2027), bản đồ số +
  hồ sơ EUDR cho cả 300 ha từ tháng 7/2027. **Nhà máy sơ chế KHÔNG có trong bản tin ký kết**; chưa có giá thu mua, mức đầu tư, vị trí
  thôn. Đây là ghi nhớ, không viết "dự án đã triển khai".
- Bài cũ được nâng thành bài chuyên (giữ slug, giữ ảnh), không mở URL mới — tránh hai trang tranh cụm "King Coffee Nam Ban". Tin mới
  về chương trình này thì thêm mục vào bài nhà + mục `/nam-ban-co-gi-moi` + mục hàng đợi `key` riêng.
- Kill-list §5 luật 2 ghi King Coffee là "mốc cơ sở kinh doanh": luật đó áp khi tên chỉ là mốc chỉ đường; ở đây công ty là một bên
  ký với chính quyền xã nên được làm chủ thể tin, có FAQ.
- **Chưa đối chiếu được bản gốc:** ngày 5/11/2026 cổng thông tin xã (nambanlamha.lamdong.gov.vn) trả 503 và ngắt kết nối từ phiên Claude,
  báo chí chưa có bài; số liệu lấy theo phiếu Chú đã duyệt. Mở được cổng thì đối chiếu lại tên hợp tác xã (Tuổi Trẻ 24/10/2026 gọi
  "HTX Nam Ban", 25 thành viên, khoảng 50 ha ở thôn Chi Lăng), 300 ha, 50 ha và các mốc tháng.

### TAM GIÁC MẠCH — NHÀ LÀ `/tam-giac-mach-nam-ban` (Chú chốt 19/11/2026)
- Ground truth của Chú: ở Nam Ban, tam giác mạch **chỉ có ở cụm Nam Ban Panorama** (khu view gần hồ Bãi Công); Google Maps tên
  "Nam Ban Panorama" (https://maps.app.goo.gl/qYrv7Eq7nfxW8Xrx7, 11.8545029, 108.3181479 — cũng là đường dẫn đang nằm trong `sameAs`
  của Organization). Câu viết luôn gắn mốc "tới tháng 11/2026" (luật viết dữ kiện cho bền). Không viết "duy nhất ở Lâm Đồng": các
  đồi Tà Nung, Tu Tra mà bài du lịch cũ nhắc chưa kiểm được năm 2026.
- Ba key: "tam giác mạch nam ban", "tam giác mạch lâm đồng", "hoa tam giác mạch nam ban ở đâu" + biến thể "tam giác mạch Đà Lạt / gần Đà Lạt".
  Câu "Ở Nam Ban có hoa tam giác mạch không?" ở `/hoa-o-nam-ban` chỉ còn hiển thị (đã rời schema). `/hoi-nhanh` có câu hiển thị dẫn về.
  Schema: `TouristAttraction` `@id` `/tam-giac-mach-nam-ban#doi-tam-giac-mach`, `hasMap` = link Maps; `data/places.json` id `doi-tam-giac-mach`.
- KHÔNG có mùa nở cố định, giá vé, giờ mở cửa: chưa có dữ kiện, đừng điền. Chú cấp mùa hoa/ảnh đợt mới thì thêm vào bài nhà.
  Khóa tựa tới 20/12/2026.

### KHO ẢNH ĐỢT 22/11/2026 — 128 FILE CHÚ UP VÀO GỐC REPO (xử lý 25/11/2026)
- File gốc nằm công khai trên web 3 ngày, **EXIF có toạ độ GPS** (nhiều tấm chụp buổi tối ở cùng một điểm — đừng ghi toạ độ đó ra đâu).
  Đã chặn bằng `.vercelignore` (`/IMG_*`, `/temp_image_*`… ở gốc — lần sau Chú up vào gốc cũng bị chặn sẵn) rồi gỡ khỏi cây; lịch sử git
  công khai vẫn còn file gốc (xoá khỏi lịch sử phải viết lại `main` — chỉ làm khi Chú yêu cầu).
- **85 tấm vào `/images/`** (webp ≤ 300 KB, đã bỏ metadata), tên theo đúng thứ thấy trong ảnh; chỉ ghi "nam-ban" khi GPS nằm trong xã.
  Đáng dùng: `tam-giac-mach-cum-nam-ban-panorama-thung-lung` (GPS trùng điểm Maps của cụm), `bien-chao-mung-50-nam-…` (đã gắn
  `/50-nam-vung-kinh-te-moi-nam-ban`), `tay-gang-hai-ca-phe-xanh`, `may-xuc-san-lap-mat-bang`, `cong-thon-gan-thi-nam-ban-ngay-mua`,
  `xe-cau-trong-cay-thong-lon-tren-lo-dat` (cẩu thông bứng bầu, KHÔNG phải khoan giếng), flycam thác Voi / chùa Linh Ẩn ngày và đêm,
  biển mây, đêm thung lũng. Ảnh biệt thự/nội thất kiểu quảng cáo (`biet-thu-*`, `noi-that-*`, `flycam-biet-thu-*`) = lệch làn, để dành.
- **43 tấm KHÔNG đưa lên web:** 16 ảnh chụp màn hình (TikTok/YouTube của người khác có tên, SĐT; app thời tiết; Guland; Street View),
  10 giấy tờ đất có tên người/số CCCD/con dấu và sơ đồ phân lô của dự án cụ thể, 10 ảnh người/đời tư (họp, chân dung, nhậu, cổng nhà,
  ổ khoá có mã số, trẻ con lội suối), 1 ảnh tư liệu đen trắng (không phải ảnh Chú), 6 tấm "Giá đất Nam Ban tháng 11/2026" có chữ trên ảnh.
- **26/11/2026 (Chú: "chọn lọc và ưu tiên đưa vào các bài viết chưa có hình"):** 47 ảnh vào 33 bài trước đó 0 ảnh (mỗi tấm ≤ 2 bài,
  chú thích chỉ nói thứ thấy trong ảnh, có phản biện từng cặp); 8 bài thôi mượn `nam-ban-toan-canh-og.jpg`/`thac-voi-og.jpg` (ảnh chia sẻ cắt riêng).
  Còn 23 bài 0 ảnh **cố ý** (bài thủ tục/pháp lý/bảng số; Mê Linh, Nam Hà, Phi Tô, đường Phi Tô, nhà gỗ thông, pickleball: kho không có tấm đúng nơi).
  **Bài học: kho mới phải so điểm ảnh (dhash) với `/images/` trước khi nhận** — 6 tấm đợt 22/11 là ảnh cũ chụp lại/cắt khác (vd cổng thôn Gan Thi
  = `cong-thon-gan-thi-gia-lam`, đã đủ 2 bài), đã gỡ. Ảnh có ô tô thì làm mờ biển số; khung cắt từ video thì cắt dải đen mép.
- 6 tấm chữ đó là **ghi nhận thị trường tháng 11/2026 của Chú** — đã dùng làm nguồn cho khối tín hiệu tháng 11 trên Index và giá thuê
  ở `/thue-nha-nam-ban`, `/en/long-term-rental-nam-ban`. Tấm "250–450 m² … triệu/m²" thiếu con số trước chữ "TRIỆU/M²" (lỗi thiết kế).

### ĐỢT 27/11/2026 — 10 CHỖ SỬA TỪ NGHIÊN CỨU "KHÁCH HỎI GÌ" (GSC 23/11; mỗi chỗ một người soạn có kiểm nguồn + một người phản biện)
- 21 trang, 173 chỗ, đều có nguồn: người nước ngoài không đứng tên sổ, mua trong hôn nhân sổ chỉ ghi tên người Việt (`/nam-ban-co-dang-song`) ·
  **đất ở trong địa giới xã là đất ở nông thôn** (k1 Đ13 NĐ 49/2026, hiệu lực 31/1/2026), FAQ mới ở `/nam-ban-thuoc-xa-nao`, câu "nộp hồ sơ ở đâu"
  rời schema `/so-hoa-nam-ban` · còn một số khu dân cư chưa có điện lưới (cử tri 17/12/2025, không nêu tên khu) ở `/chuyen-len-nam-ban-song`,
  `/vua-mua-dat-nam-ban-lam-gi` · **mức 30/50/100 % NQ 254 chỉ cho đất vườn, ao gắn liền đất ở: cùng thửa có đất ở, hoặc đã tách ra từ thửa đó**
  (CV 6546/BTC-QLCS 21/5/2026; mốc 1/7/2014 chỉ bắt buộc với nhóm 3) ở `/len-tho-cu-het-bao-nhieu-tien` (+1 FAQ), `/hoi-nhanh`, `/tiem-nang-dau-tu`,
  `/mua-dat-nam-ban`, `/dat-nam-ban-gia-re` · khoảng 1.400 ha đất gốc nông, lâm trường cũ ở xã chưa cấp sổ, ngưng cấp từ 2008, xã kiến nghị
  tỉnh gỡ (Báo Lâm Đồng 14/4/2026) ở `/nguoi-ngoai-tinh-mua-dat-nam-ban` · **thuế 0,2 % đất bỏ hoang: Quốc hội thông qua chiều 20/11/2026, áp
  từ 1/7/2027**, chưa có hướng dẫn lô đất ở để chưa xây có thuộc diện không (`/chi-phi-dat-dai-nam-ban`, `/dat-nam-ban-chua-xay`) · lên thổ cư một
  phần thửa không bắt buộc tách thửa (k3 Đ11 NQ 254) ở `/thu-tuc-len-tho-cu-nam-ban` · mục "thấy ranh bị lấn thì làm gì" + hòa giải bắt buộc ở
  UBND xã (k2 Đ235 Luật Đất đai 2024) ở `/giu-dat-nam-ban-tu-xa` · cọc hẹn ngày ra sổ: chỉ ghi điều khoản "tới hẹn không tách được thửa" (không
  khuyên "chỉ hoàn cọc" khi không sang tên được — trái cảnh báo của chính bài) ở `/coc-dat-nam-ban` · `/elephant-waterfall-nam-ban` (EN): chùa Linh Ẩn
  vào tự do, FAQ sân bay. Kèm 4 link chữ "bài này" đổi sang cụm danh từ (`/nguoi-ngoai-tinh…`, `/tiem-nang-dau-tu`, `/chuyen-muc-dich…`, `/lam-ha-truoc…`).
- **Luật Đất đai (sửa đổi) ĐÃ THÔNG QUA sáng 21/11/2026, 466/479 phiếu, hiệu lực 1/7/2027** (trừ k4, k5 Đ109) — xaydungchinhsach.chinhphu.vn,
  baotintuc.vn. Thay mốc "dự kiến 1/3/2027" ở mục chờ văn bản.
- **Chờ Chú:** (1) `/truoc-khi-xuong-tien` (cụm ĐỂ YÊN) còn hai câu cùng lỗi 30 % — thân bài "chỉ khi đất vườn/ao nằm cùng thửa có đất ở. Đất nông
  nghiệp tách rời không được ưu đãi" và FAQ "lời hứa sau này lên thổ cư" (hiển thị + schema); bản sửa đề xuất: "chỉ với đất vườn, ao gắn liền đất ở:
  nằm cùng thửa có đất ở, hoặc đã tách ra từ thửa đó thành thửa riêng"; sửa thì sinh lại MP3. (2) Giờ chùa Linh Ẩn "7:00–19:00" ở
  `/chua-linh-an-nam-ban` + `/en/linh-an-pagoda-nam-ban` chưa tra được nguồn (Vinpearl, Mia.vn, Mytour ghi mở từ 5 giờ). (3) Bài MXH đã đăng
  `len-tho-cu-het-bao-nhieu-tien#2026-11-12-ba-muc` có câu "thửa không có phần đất ở nào thì không được giảm" — có chạy `social-fix.yml` không.
  (4) NĐ 49/2026 và NĐ 50/2026 cùng ngày 31/1/2026, nguồn ghi lệch số hiệu nghị định hướng dẫn NQ 254 → bài không ghi số hiệu.

### SỔ CHỜ ẢNH — CÒN HAI BÀI TRỐNG, CHỜ CHÚ CHỤP (mở 8/9/2026, bài suối xong 24/9)

Hai bài còn lại dưới đây (`/nha-go-thong-nam-ban`, `/10-10-1975-nam-ban`) **cố ý không có ảnh trong thân bài** — kho không có tấm nào đúng chủ đề,
và Luật 19 cấm gắn tạm rồi chú thích chung chung. Không phải quên, đừng đi gắn bừa:

- `/xay-nha-giap-suoi-nam-ban` — **ĐÃ CÓ ẢNH 24/9/2026** (`suoi-sau-mua-nuoc-duc.webp`,
  dòng nước đục sau mưa nhìn từ thành cầu, bờ trái kè rọ đá; og `xay-nha-giap-suoi-nam-ban.jpg`).
  Cùng tấm cũng gắn `/dat-giap-suoi-nam-ban` → **đã đủ trần 2 bài, đừng dùng thêm**. Caption cố
  ý nói "dòng nước", không nói "suối" và không nêu địa điểm — chưa xác định đây là suối hay
  mương (bài phân biệt hai thứ này). Còn thiếu: tấm **mùa khô cùng khúc đó** để đặt cạnh.
- `/nha-go-thong-nam-ban` — cần cận cảnh **vách hoặc sàn gỗ thông** (thấy vân, thấy mắt
  gỗ), hoặc một căn đang lắp ghép. Ảnh nhà gỗ hiện có (`nha-go-farmstay-nam-ban.webp`)
  đã dùng cho bài mẹ `/nha-go-nam-ban`, dùng lại lần nữa là loãng.
- `/10-10-1975-nam-ban` — cần ảnh tư liệu hoặc dấu vết còn lại (bia, cổng chào, nhà cũ
  thời kinh tế mới). **Không lấy ảnh tư liệu trên mạng** — bản quyền, và Luật 19.

**Khi có ảnh:** thêm figure vào thân bài, cắt `og:image` mới theo `/images/<slug>.jpg`
1200×630, chạy lại `tools/gen-image-manifest.py` + `tools/gen-image-sitemap.py`. Ảnh không
đổi lời đọc (Luật 21) nên **không cần sinh lại MP3**.

### SỔ CHỜ — SỬA KHI CÓ VĂN BẢN TÁCH NAM HÀ KHỎI PHI TÔ (mở 7/9/2026)

Hiện Nam Hà và Phi Tô cùng một xã (xã Nam&nbsp;Hà Lâm&nbsp;Hà, từ 1/7/2025, Nghị quyết
1671). Có thông tin đợt sắp xếp tiếp theo sẽ đưa **phần Nam Hà vào Nam Ban, còn Phi Tô
thì không** — chưa có văn bản, nên site chưa sửa gì.

Quét toàn site ra **36 câu** ghép Nam Hà với Phi Tô. Nhưng **chỉ ba câu sẽ sai**, vì
chúng viết ở **thể vĩnh viễn, không có mốc thời gian**. Khi có quyết định thì sửa đúng
ba câu này trước, đừng đi rà lại 36 ca:

- `/xa-nam-ha-lam-ha` — *"nay là một xã riêng **gồm cả vùng Phi Tô**"*
- `/nam-ban-va-nam-ha` — *"Nam Hà là xã riêng (xã Nam Hà Lâm Hà, **gồm Nam Hà và Phi Tô cũ**)"*
- `/phi-to-nam-ha-lam-ha` — *"**Phi Tô thuộc xã Nam Hà Lâm Hà**, là một xã khác với Nam Ban"*
  (câu này còn là câu trả lời trong FAQPage, sửa cả hiển thị lẫn schema)

**Luật rút ra — CÁCH VIẾT DỮ KIỆN HÀNH CHÍNH CHO BỀN:** câu **có mốc thời gian** thì
không hỏng theo thời gian, vì nó mô tả một thời điểm ("từ 1/7/2025, Phi Tô nhập với
Nam Hà…" — sau này vẫn đúng). Câu viết ở **thể vĩnh viễn** mới hỏng ("Phi Tô thuộc xã
Nam Hà Lâm Hà"). Địa giới vùng này đã đổi tám lần trong năm mươi năm, nên mọi câu về
đơn vị hành chính **phải gắn mốc**. Áp cho bài mới ngay từ đầu, đừng đi vá sau.

**Trước khi thêm FAQ cho một tên, hỏi ba câu:** tên này đã có bài riêng chưa · nó
có phải cơ sở kinh doanh không · nó có nằm trong vùng không. Ba câu đó loại phần
lớn ứng viên. Còn lại mới đáng viết.

Đã có nền: `llms.txt`, `llms-full.txt`, `sitemap.xml`, `image-sitemap.xml`, `robots.txt`,
`feed.xml`, IndexNow, và tầng dữ liệu mở `/data/*.json` (prices/infrastructure/places/
timeline) + JSON-LD (Organization/Person/Place+GeoCoordinates/WebSite/WebPage/Dataset/
TouristAttraction/Airport/ImageObject/Speakable). Mỗi lần đụng nội dung, luôn cân nhắc:
- **AEO/GEO** (để AI trích dẫn): câu trả lời trực tiếp, dữ kiện rõ, JSON-LD đúng &
  `JSON.parse()` được, cập nhật `llms.txt`/`llms-full.txt` khi thêm bài, `dateModified` mới.
- **SEO**: title/description/canonical/OG/Twitter đủ; heading mạch lạc; internal link giữa
  các bài; ảnh có `alt` mô tả thật; `sitemap.xml` + `feed.xml` cập nhật khi thêm/xóa bài.
- **UX/UI**: tốc độ (ảnh optimize, `loading=lazy`), không CLS, không tràn ngang, chạm tốt
  trên mobile, contrast đạt. Ưu tiên trải nghiệm đọc "im lặng mà sang".

**Entity graph (stable @id):** mỗi thực thể chính có `@id` cố định KHÔNG BAO GIỜ đổi —
`#namban`, `#thac-voi`, `#cau-tong-doi`, `#san-bay-lien-khuong`, `#founder`, `#organization`,
`#website`. Bài về địa danh nối vào graph bằng `containedInPlace`/`about` trỏ `@id` (vd thác
Voi `containedInPlace` → `#namban`). `data/places.json` giữ `schema_id` map tới đúng @id đó.
Đây là "Knowledge Graph" làm đúng cách của site tĩnh — KHÔNG cần API/backend.

**Tách FACT với ANALYSIS (giữ trust, AI thích):** dữ kiện đã kiểm chứng (có văn bản/ảnh/
tọa độ) ghi thẳng; còn suy đoán/dự phóng của Panorama (giá sẽ tăng, tác động…) phải gắn
nhãn rõ "đây là phân tích của Panorama, không phải dữ kiện đã xác nhận". Trong `/data`,
mốc/dữ kiện ghi `status`/nguồn thật ("đã ký" · "đang thi công" · "dự thảo" · "dự kiến") —
KHÔNG bịa điểm tin cậy dạng số (vd "98/100") vì đó là số tự chấm, sai luật mục 6.

---

## 6. LUẬT GREP & QA — 23 điều (khóa 8/2026, bổ sung 9/2026 — rút từ lỗi thật)

Điều 1–17 là 17 lần **audit tự động báo SAI** trong đợt rà 8/2026; điều 18–23 bổ sung 9/2026.
Mỗi luật = một lỗi đã thật sự
xảy ra. Đọc trước khi tin bất kỳ con số nào do script sinh ra.

1. **Không tin audit khi nó bảo XÓA.** Mở file, đọc markup thật, rồi mới xóa.
2. **Không tin audit khi nó báo "SẠCH".** Kiểm chéo tay ít nhất 1 ca trước khi kết luận.
   **2b — TRANG TRẮNG ĐO RA Y HỆT TRANG SẠCH** (khóa 13/9/2026, vấp thật). Server test
   `python3 -m http.server` chết giữa phiên, `page.goto()` fail, `.catch(()=>{})` nuốt lỗi —
   script QA in ra `tràn=false · reveal ẩn=0 · lỗi JS=0`, đọc y như một trang hoàn hảo. Thật ra
   DOM rỗng. **Luật:** mọi script QA Playwright phải đo thêm **một con số dương bắt buộc**
   (số ảnh, số `<h2>`, độ dài `document.title`) và **báo đỏ khi số đó bằng 0**; đừng chỉ đếm
   thứ-không-được-có. Trước khi chạy, `curl -o /dev/null -w "%{http_code}"` một trang để chắc
   server còn sống.
3. **Quét cả chữ số VÀ chữ viết** — `tháng 4` và `tháng Tư` là hai chuỗi khác nhau.
4. **Case-insensitive.** `Bốn phân khu` ≠ `bốn phân khu` (đã sót thật ở `llms-full.txt`).
5. **Kiểm ngữ cảnh, không chỉ chuỗi.** Chuỗi khớp chưa chắc là ca cần sửa.
6. **File dùng chung → phải QA CHỨC NĂNG THẬT**, không chỉ kiểm cú pháp. (`panorama-utils.js`
   gọi `openMenu()` chưa hề định nghĩa → menu mobile CHẾT trên 18 trang, `try/catch` nuốt lỗi,
   cú pháp vẫn hợp lệ. Chỉ Playwright bấm thật mới bắt được.)
7. **Quét cả HOA lẫn thường** — kể cả trong `<title>`, `og:`, JSON-LD.
8. **Meta/og/JSON-LD phải cùng độ chắc với thân bài.** Thân bài ghi "nghe nói 80% thất bại"
   thì meta KHÔNG được ghi phẳng "80% thất bại". Sai luật §2.6.
9. **Không đo nội dung đa ngữ bằng số ký tự.** CJK ≠ Latin — `.split()` báo trang ZH/JA
   "mỏng 104 từ" trong khi thật ra 2.4–3.1k ký tự, đủ ý. **So theo Ý, không theo đếm.**
10. **Đếm inbound phải tính cả href tương đối** — site dùng cả `href="/slug"` lẫn `href="slug"`.
    Chỉ đếm dạng `/slug` → báo nhầm 3 trang mồ côi (thật ra 0).
11. **Sửa dữ kiện phải quét cả `.txt` `.xml` `.json`, không chỉ `.html`.** Tầng dữ liệu mở
    (`llms.txt` · `llms-full.txt` · `feed.xml` · `data/*.json`) là thứ AI đọc TRƯỚC. Đã có lần
    HTML đúng mà 4 file này vẫn ghi số cũ suốt nhiều ngày.
12. **File tồn tại (HTTP 200) KHÔNG chứng minh nội dung đúng.** Phải mở đọc.
13. **Mọi kết luận "sạch" phải nêu rõ PHẠM VI đã quét** (bao nhiêu file, đuôi gì, có
    case-insensitive không). "Sạch" không phạm vi = vô nghĩa.
    **13b — ranh giới "thân bài" (khóa 30/8/2026, lỗi thật khi kiểm `/ram-vu-lan-nam-ban`):**
    khi kiểm "thân bài", nhớ khối FAQ hiển thị nằm **trong** `.art-body` — cắt tới
    `<div class="source-box">` là tính nhầm cả FAQ vào thân bài. Ranh giới đúng: từ
    `<div class="art-body">` tới `<h2>Câu hỏi thường gặp</h2>`.
    **13c — ranh giới CHUỖI CẤM khác ranh giới "thân bài" (khóa 1/9/2026, vấp LẦN HAI
    cùng chỗ):** khi quét chuỗi cấm (`Panorama`, tên chuyên mục cũ, CTA bán…), cắt tới
    `<div class="source-box">` là **bỏ sót khối Nguồn & lưu ý và khối "Đọc gì tiếp"** —
    hai khối người đọc vẫn đọc, AI vẫn trích. Đã lọt thật: ba bài Brief 04–06 còn
    "loạt Selection" và "Panorama không đại diện bên bán" trong khối Nguồn sau khi
    grep báo sạch. **Ranh giới đúng cho chuỗi cấm: từ `<div class="art-body">` tới
    `<div class="share-row">`.** Nhớ phân biệt hai ranh giới: đo *độ dày thân bài* thì
    dừng ở FAQ (13b); quét *chuỗi cấm* thì chạy tới nút Chia sẻ (13c).
    **13d — CHUẨN HOÁ `\xa0` TRƯỚC KHI SO (khóa 1/9/2026, lệch grep 3 lần trong một
    phiên):** site chủ động chèn `&nbsp;` để chống rớt chữ và chống vỡ tên vùng
    (`Nam&nbsp;Ban`, `25–30&nbsp;km`). Chính nó làm mọi grep chuỗi thật trượt: đếm
    "Nam Ban" thiếu, `str_replace` không khớp, số cũ tưởng đã sạch. **Mọi checker phải
    `html.unescape()` rồi `.replace('\xa0',' ')` trước khi so.** Khi thay chuỗi bằng
    `str_replace` thì ngược lại — phải lấy **nguyên văn raw có `&nbsp;`** từ file, đừng
    gõ lại bản có dấu cách thường.
14. **KHÔNG sửa vì checker báo thiếu. Chỉ sửa khi chứng minh được nó cải thiện chuỗi:**
    *được tìm thấy → được hiểu → được trích dẫn → được dẫn sang bài tiếp.* Đây là bộ lọc
    tối thượng, đứng trên mọi gợi ý của công cụ.
15. **Đổi câu hỏi FAQ → PHẢI đọc lại câu trả lời có còn khớp không** (khóa 29/8/2026, lỗi thật
    ở cụm Living Intelligence: đổi câu hỏi để chống trùng FAQ nhưng giữ nguyên câu trả lời cũ
    — câu trả lời viết cho câu hỏi cũ nên lệch hẳn với câu hỏi mới). Kiểm bằng **dạng câu**:
    câu hỏi **có/không** thì đáp phải mở bằng có/chưa/không, không phải "Nếu…"/"Nên…" (đó là
    đáp cho câu **nên hay không**, khác câu có/không); câu hỏi **khác gì / bao lâu / có đủ
    không / thế nào** thì đáp **không được** mở bằng "Nếu…", "Nên…", "Đừng…" (dấu hiệu đáp
    đang trả lời một câu hỏi có/không hoặc lời khuyên, không phải câu hỏi đã đổi). Trùng chữ,
    đếm H2/FAQ đúng số, không chuỗi cấm — vẫn có thể "sạch" mà câu hỏi/câu trả lời lệch nhau;
    grep không bắt được lỗi này, phải đọc từng cặp Q↔A bằng mắt.
    **15b — đừng tự tay tạo báo động giả (khóa 29/8/2026, rút từ tổng rà 13 ca):** câu hỏi
    có/không mà bản chất phụ thuộc điều kiện thì đáp mở bằng "Nếu…"/"Nên…" là ĐÚNG, không
    phải lỗi — đó chính là cách trả lời một câu hỏi vốn không có đáp án có/không cứng (11/13
    ca máy gắn cờ đợt 29/8 là báo động giả kiểu này). **Chỉ tính lỗi khi đáp né chốt rồi trôi
    sang một chủ đề khác hẳn** (kiểu ca đã vá: hỏi "một năm có đủ" mà đáp kể "ai hợp Nam Ban").
    Phân biệt: đáp có điều kiện nhưng vẫn xoay quanh đúng câu hỏi → giữ; đáp bỏ qua câu hỏi,
    quay sang trả lời một câu khác → sửa.
16. **Audio/asset sinh từ nội dung chỉ được chạy SAU khi nội dung đã lên `main`** (khóa
    30/8/2026, lỗi thật: chạy workflow audio cùng lúc với push nên nó checkout bản cũ, sinh
    ra MP3 đọc đúng chỗ vừa sửa — mà không ai thấy vì file vẫn tồn tại, vẫn phát được).
    Workflow chạy trên GitHub, nó `checkout` `main` tại thời điểm nó khởi động, KHÔNG thấy
    commit còn nằm ở máy. Trình tự bắt buộc: **commit → push → xác nhận `git ls-remote origin
    main` đã đổi → mới trigger workflow**. Kiểm sau khi chạy: `git log -1 -- audio/<slug>.mp3`
    phải trỏ commit MỚI HƠN commit sửa nội dung; nếu trỏ commit cũ hơn thì MP3 đang lệch, chạy
    lại với `overwrite=true`. Cùng luật này áp cho mọi asset sinh từ nội dung (ảnh OG tự cắt,
    sitemap tự sinh…), không riêng audio.
17. **Grep chuỗi LỒNG NHAU không được đếm thô** (khóa 30/8/2026, rút từ ca đặt tên
    `Chùa Linh Ẩn (Thiền viện Linh Ẩn)`). Khi một chuỗi cấm nằm **bên trong** một chuỗi hợp lệ,
    grep thẳng sẽ báo đỏ giả — nó bắt trúng chính cụm đang đúng. Phải **đếm cặp**: tổng
    occurrence chuỗi con phải bằng tổng occurrence cụm hợp lệ chứa nó; **bằng nhau là pass**,
    lệch một là có chỗ đứng độc lập. Cùng họ với Luật 4 (case-insensitive) và bài học "44 ca
    đỏ chỉ 1 ca thật": trước khi tin một con số grep, hỏi xem chuỗi cấm có thể là một phần
    của chuỗi đúng không.

18. **KHÔNG TRỘN ÂM LỊCH VỚI DƯƠNG LỊCH TRONG MỘT CÂU** (khóa 6/9/2026, 24 ca thật, 8 file).
    "Tháng Chạp" là tháng 12 **âm**, rơi vào khoảng tháng 1–2 dương. "Tháng Giêng" là tháng 1
    **âm**, khoảng tháng 2 dương. Ghép chúng cạnh tên tháng dương ("tháng Mười Một tháng Chạp",
    "từ tháng Mười tới tháng Giêng") là trộn hai hệ lịch trong một câu, và lệch hẳn bài trụ.
    Đã sửa cả 24 ca về dương lịch, khớp `/mua-ca-phe-nam-ban` (thu tháng 10 → tháng 1 năm sau,
    rộ tháng 11 và 12) và `/mua-bo-nam-ban` (Booth tháng 8 → tháng 12).
    **Luật:** mùa vụ, thời tiết, tiến độ, giờ giấc → **luôn dương lịch**. Chỉ dùng tên tháng âm
    khi câu đang thật sự nói chuyện âm lịch — Tết, rằm, cúng, giỗ. Quét định kỳ `tháng Chạp` và
    `tháng Giêng`; ca nào đứng cạnh tên tháng dương là lỗi.

19. **KHÔNG SUY CHỦ ĐỀ ẢNH TỪ TÊN FILE** (khóa 6/9/2026). Ảnh og đặt theo quy ước `<slug>.jpg`,
    nên **tên file trùng slug KHÔNG chứng minh ảnh chụp ở đó**. Ca thật: `ho-tu-liem-nam-ban.jpg`
    từng là toàn cảnh trung tâm kèm thác Voi và tượng Quan Âm, không phải hồ Từ Liêm — **đã vá
    6/9/2026**, giờ cắt từ ảnh thật của Chú (`ho-tu-liem-nha-mai-do-nam-ban.webp`, nhận diện bằng
    căn nhà mái đỏ sát mép nước); `thuy-dien-da-chomo-phi-to.jpg` là đường bê tông qua rẫy, không
    phải nhà máy — **chưa vá**. Ca thứ ba, **đã vá 13/9/2026**:
    `ho-me-linh-nam-ban-cam-ly-thuong.jpg` nguyên là một đồi chè — không hồ, không đập, không cầu;
    giờ cắt từ ảnh Chú chụp cầu Cam Ly Thượng, nhận diện bằng **biển xanh ghi Km13+335 ĐT.725**.
    Ảnh đồi chè cũ giữ lại dưới tên `doi-che-chua-ro-vi-tri.jpg`, chưa xác định vị trí nên chưa dùng.
    Bài học chung của cả ba ca: **bài không có ảnh thân bài thì og dễ bị gán tạm nhất** — cả ba ca
    đều rơi đúng vào nhóm đó. Đã đếm 13/9/2026: **39 bài `lang="vi"` không có `<figure>` mà vẫn có
    og đặt theo slug riêng** — tức 39 ảnh chưa ai mở ra nhìn lại. **CHƯA mở đợt rà**, đừng tự mở khi
    chưa được giao; rà thì mở từng ảnh ra xem, không suy từ tên.
    **Luật:** trước khi gắn, **mở ảnh ra nhìn**. Không xác định được chụp ở đâu thì **để trống**,
    không gắn tạm rồi chú thích chung chung. Caption chỉ được nhận đúng thứ nhìn thấy trong ảnh.

20. **ẢNH PUBLICATION KHÔNG ĐƯỢC MANG DẤU TIN RAO** (khóa 6/9/2026). Không dùng ảnh có **vạch
    khoanh ranh**, mũi tên, chữ chèn, khung highlight, hay bất kỳ chú thích đồ họa nào của tin
    rao. Ca thật đã loại: `nam-ban-thung-lung-ao-ho.webp` — rất hợp đoạn "nhiều mặt nước không
    có tên" nhưng có vạch đỏ khoanh một lô bán, đặt vào bài là lệch lane.

21. **AUDIO: CHỜ `audio-auto` ĐÁP XUỐNG RỒI MỚI DISPATCH** (khóa 6/9/2026, fail 2 lần liên tiếp
    cùng một nguyên nhân). `audio-auto.yml` tự chạy khi push nội dung; nếu dispatch
    `generate-audio-free.yml` ngay sau push thì hai workflow đua nhau, `audio-auto` commit
    trước, `git push` của run dispatch bị **reject** — MP3 sinh ra rồi vứt, run báo failure mà
    không phải lỗi sinh audio. **Trình tự đúng:** commit → push → **chờ commit của `audio-auto`
    đáp xuống `main`** → xác nhận `git ls-remote origin main` đã đứng yên → mới dispatch
    `generate-audio-free` với `overwrite=true`. Làm đúng thứ tự thì xong ngay lần đầu.
    Hệ quả của Luật 16, không thay thế nó.
    **Ảnh không đổi lời đọc** — bộ trích bỏ qua `<figure>`, nên chỉ thêm/đổi ảnh thì **không cần**
    sinh lại MP3; kiểm bằng chính `scripts/gen_audio_edge.py` thay vì đoán.
    **21b — SO LỜI ĐỌC VỚI BẢN TẠI COMMIT SINH RA MP3, KHÔNG PHẢI VỚI MỘT MỐC GIỮA DÒNG**
    (khóa 6/9/2026, vấp ngay trong phiên đặt Luật 21). Câu hỏi đúng luôn là: *lời đọc trong MP3
    đang có còn khớp lời đọc hiện tại không?* Nên mốc so sánh **bắt buộc** là
    `git log -1 --format=%H -- audio/<slug>.mp3`, rồi `git show <mp3-commit>:<slug>.html` và đưa
    cả hai bản qua `narration()`. Lấy bất kỳ mốc nào khác — kể cả "trước loạt sửa lần này" — sẽ
    bỏ sót mọi lần sửa nội dung nằm giữa commit MP3 và mốc đó. Ca thật: so với mốc giữa dòng ra
    "3 bài cần sinh lại", so đúng mốc MP3 ra **6 bài**; ba bài lọt là ba bài đã sửa chữ từ đợt
    trước mà MP3 chưa theo kịp. **Ngược lại, đừng tin `git merge-base --is-ancestor` giữa commit
    nội dung và commit MP3** — nó báo đỏ cả bài chỉ thêm `<figure>` (báo động giả kiểu Luật 17).
    Ancestry chỉ để khoanh vùng; quyết định phải bằng so `narration()`.
    **21c — ĐÃ VÁ GỐC 6/9/2026: hai workflow audio giờ tự rebase rồi thử lại 5 lần.**
    Nguyên nhân thật của cả ba lần fail không phải "dispatch sai lúc" mà là `git push` TRẦN
    trong `audio-auto.yml` và `generate-audio-free.yml` — `main` nhích một commit bất kỳ (kể cả
    commit không liên quan nội dung, như sửa chính CLAUDE.md) là run bị `! [rejected] (fetch
    first)`, MP3 sinh xong rồi vứt. Đã thay bằng vòng `git push || git pull --rebase origin main`
    lặp 5 lần ở cả hai file. Từ nay **không cần canh me `main` đứng yên nữa**; Luật 21 và 21b
    vẫn giữ để hiểu vì sao, nhưng cách chữa là ở workflow chứ không phải ở người bấm nút.
    **21d — VÁ TIẾP 7/9/2026: rebase KHÔNG đủ khi hai run cùng sinh một file MP3.**
    Bài MỚI thì `audio-auto` tự sinh MP3 (vì bài chưa có `<meta name="pm-audio">`), rồi
    push trước. Run `generate-audio-free` dispatch sau cũng sinh đúng file đó, rebase lên
    thì gặp **CONFLICT (add/add) trên file nhị phân** — git không tự gộp được, rebase dừng,
    MP3 vẫn bị vứt. Vòng rebase ở 21c chỉ xử được xung đột văn bản.
    Đã thay bằng: `git fetch` → `git rebase origin/main` → nếu đụng độ thì
    `git checkout --theirs -- audio/` (trong rebase, "theirs" là bản của commit đang được
    áp lại, tức bản vừa sinh) → `git add -A` → `git rebase --continue`.
    **Hệ quả cho người bấm nút: với BÀI MỚI thì đừng dispatch `generate-audio-free` nữa** —
    `audio-auto` đã sinh sẵn rồi, dispatch thêm chỉ tạo ra đúng cái đụng độ này. Chỉ dispatch
    cho bài CŨ vừa sửa chữ.
    **21e — RUN "SUCCESS" VẪN CÓ THỂ RA MP3 THIẾU ĐOẠN (vá 4/11/2026, ca thật).** Lượt sinh lại 33 bài chạy 3 giờ,
    báo success, nhưng 7 MP3 hụt 1/3 tới gần hết lời đọc: khúc 4.000 chữ quá 90 giây, hỏng cả ba lần thì script cũ
    bỏ qua khúc đó và vẫn ghi file. Đã sửa `scripts/gen_audio_edge.py`: khúc 1.500 chữ, chờ 150 giây, thử 5 lần
    (nghỉ 3–24 giây), hỏng một khúc là không ghi file, giữ MP3 cũ. **Kiểm sau mỗi lượt sinh nhiều bài:** so dung
    lượng MP3 chia số chữ lời đọc (`narration()`) với trung vị các bài; bài nào dưới ~0,85 là hụt. Lượt nhiều bài mà
    runner GitHub bị chặn tốc độ thì sinh ngay trong phiên Claude được: chạy chính script qua proxy của phiên (bọc
    `certifi` trỏ CA bundle của proxy + `proxy=HTTPS_PROXY`, không tắt kiểm TLS), lớp bọc để ở scratchpad.

22. **TỰA HỨA GÌ THÌ THÂN BÀI PHẢI CÓ** (khóa 6/9/2026, ca thật `/duong-ha-bac-nam-ban`). Đổi tựa
    thành "Nam Ban – Mê Linh" trong khi **"Mê Linh" xuất hiện 0 lần** trong thân bài là tựa hứa
    suông — hại cả người đọc lẫn xếp hạng. **Luật:** tựa và H1 chỉ được chứa địa danh, cụm hoặc
    khái niệm mà thân bài có nói tới. Đổi tựa thì kiểm ngay: cụm mới vừa thêm xuất hiện mấy lần
    trong thân bài — **bằng 0 thì phải bổ sung nội dung**, không để tựa đứng một mình. Bổ sung
    bằng **dữ kiện chứng minh được** (ca này: Buôn Chuối thuộc Mê Linh theo `/nen-xem-khu-nao-o-nam-ban`,
    Chi Lăng thuộc trung tâm theo `/dat-gia-lam-nam-ban` — dữ liệu sẵn trong repo, không lấy nguồn ngoài).
    **Kèm:** `<title>`, H1 và `og:title` phải là **một chuỗi thống nhất**, không để ba kiểu như bài
    đó từng có. Và khi bài khó tìm, nhớ lý do lớn nhất thường không phải kỹ thuật: **tên riêng mới
    chưa ai biết thì tự nó không kéo được ai** — phải gắn vào cụm người ta đã gõ.

23. **DỮ KIỆN CỦA XÃ BÊN CẠNH KHÔNG ĐƯỢC GÁN CHO NAM BAN** (khóa 6/9/2026, ca thật đã sửa).
    `/rau-hoa-cay-do-la-nam-ban` và `/dat-nam-ban-trong-cay-gi` ghi "một hợp tác xã rau hoa lập năm
    2015" như của Nam Ban. Tra ra đó là **Hợp tác xã rau, hoa công nghệ cao Nam&nbsp;Hà** — lập 2015
    tại **xã Nam Hà**, huyện Lâm Hà, do ông Phương và 10 nông dân; câu "có hộ trước kia trồng cà phê
    chuyển sang làm hoa nhà kính" cũng chính là chuyện của hộ đó. Đã gỡ khỏi cả hai bài, `llms.txt`
    và `llms-full.txt`. **Luật:** bài báo về "Lâm Hà" có thể trộn nhiều xã trong một bài — trước khi
    lấy một mô hình, hợp tác xã, con số hay câu chuyện hộ dân, **phải xác định nó thuộc xã nào**.
    Cùng họ với §5 (Nam Hà là xã riêng, cạnh Nam Ban chứ không thuộc). Nghi ngờ thì mô tả bằng
    **quan sát tại chỗ** thay vì dẫn mô hình của ai.


24. **NGHE "CÓ NHIỀU X, X LÀ Y" THÌ HỎI LẠI: "NHIỀU" LÀ SỐ LƯỢNG HAY LÀ MỞ ĐẦU CÂU?**
    (khóa 9/9/2026, ca thật). Chú nói *"Nam Ban có nhiều rừng thông, đồi thông tự trồng"* —
    đọc thành **rừng thông NHIỀU**, trong khi ý là **"nhiều cái trong số đó là thông tự
    trồng"**, còn tổng thể thì **ÍT**. Một chữ đọc lệch làm cả cụm hai bài đặt sai chỗ:
    viết bài trụ cho một tình huống hiếm, mở bài bằng "ai đi xem đất vài lần cũng gặp",
    và ngầm hứa tầm nhìn ổn định.
    **Luật:** dữ kiện về **mật độ / số lượng** thì hỏi lại trước khi viết, đừng suy từ
    ngữ cảnh. Câu mở bài kiểu *"ai cũng gặp"*, *"bao giờ cũng"*, *"đi vài lần sẽ thấy"*
    là **câu khẳng định mật độ** — chỉ viết khi có ground truth, không viết cho đủ giọng.

25. **`llms-full.txt`: MỖI ENTRY PHẢI CÓ `\n\n---\n\n## ` ĐỨNG TRƯỚC** (khóa 9/9/2026,
    hệ quả của chính đợt vá 22 ca hôm 8/9). Đợt đó chèn dòng `## tiêu đề` nhưng **thiếu
    dấu `---` phân cách**, nên 11 bài dính vào khối của bài trước — checker "thiếu `##`"
    vẫn báo 0 vì `##` có thật. Hậu quả thật: lần sinh lại entry sau đó **nuốt mất 5 bài**
    (163 → 158 URL), bắt được nhờ đối chiếu số URL trước/sau.
    **Luật:** sau mọi thao tác trên `llms-full.txt`, kiểm ba số — **tổng URL không đổi** ·
    **`split('\n---\n')` không có khối nào chứa >1 URL** · **không có khối rỗng**. Và khi
    cắt entry theo `rindex('\n---\n', k, nx)`, nhớ `nx` là vị trí của `\n` trước `## `
    nên slice **không chứa** ký tự đó — phải nới biên trên, nếu không `rindex` ném
    `ValueError` giữa chừng.


26. **H1 PHẢI LÀ CÂU NGƯỜI ĐỌC CÓ KHẢ NĂNG GÕ, KHÔNG PHẢI CÂU VĂN HAY DO NGƯỜI VIẾT ĐẶT**
    (Chú chốt 12/9/2026, ca thật `/vi-sao-nam-ban-nhieu-giao-dich`). H1 bản đầu là
    *"Đất vùng ven Đà Lạt nhiều nơi, sao Nam Ban xôm tụ hơn"* — đọc hay, nhịp đẹp, và
    **không ai gõ câu đó vào ô tìm kiếm**. Chữ "xôm tụ" là chữ của người viết, không phải
    chữ của người tra. Đã đổi thành *"Vì sao đất Nam Ban nhiều người mua bán hơn các vùng
    ven Đà Lạt khác?"*.
    **Luật:** trước khi chốt H1, hỏi một câu — *có ai gõ đúng cụm này không?* Câu đảo ngữ,
    câu hai vế kiểu "A nhiều nơi, sao B…", chữ địa phương hoặc chữ văn vẻ chỉ người viết
    dùng → đều là dấu hiệu H1 đang phục vụ tai người viết chứ không phục vụ tay người tra.
    Câu hay để dành cho câu dẫn (standfirst) và thân bài; H1 thì bám cụm người ta thật sự
    search. Kèm: `<title>`, H1, `og:title` và `headline` vẫn phải thống nhất (Luật 22).
    **Có thể còn bài khác vi phạm — CHƯA mở đợt rà.** Đợt sau đối chiếu H1 toàn site theo
    luật này; đừng tự mở khi chưa được giao.
    **26b — VẾ SAU CỦA TỰA HAI CÂU CŨNG PHẢI LÀ CÂU ĐỦ, NÓI NHƯ NGƯỜI THẬT** (Chú chốt
    24/9/2026, ca thật `/nam-ha-sap-nhap-nam-ban`). *"Nam Hà sáp nhập Nam Ban chưa? Nếu có
    thì đổi gì?"* — vế sau cụt, là chữ người viết rút gọn. Đã đổi thành *"…? Nếu sáp nhập thì
    có những thay đổi gì?"* — đúng câu người ta nói chuyện và gõ tìm. **Luật:** không rút chủ
    ngữ/động từ ra khỏi câu hỏi cho gọn ("Nếu có thì…", "Đổi gì?"); nhắc lại đủ việc đang hỏi.
    Tựa dài hơn một chút vẫn hơn tựa cụt. Nhớ kèm Luật 22: cụm mới trong tựa ("thay đổi") phải
    có trong thân bài.
    **KHÓA:** Không đổi title/H1 bài /nam-ha-sap-nhap-nam-ban tới hết 25/10/2026. (Chờ Google
    đọc lại tựa mới; đổi tiếp giữa chừng thì không biết tựa nào đem lại kết quả.)
    **26c — BẰNG CHỨNG TỪ 5 TRANG KẾT QUẢ CHÚ DÁN (24–26/9/2026), tổng hợp ở
    `docs/len-top-search-tong-hop.md`.** Cả bốn bài hụt top đều có tựa do người viết đặt, lệch
    chữ với câu gõ ("có đặc sản gì" ↔ "là gì", "hết bao nhiêu tiền" ↔ "giá bao nhiêu", "là gì,
    ở đâu" ↔ "ở đâu"). Quy trình khi Chú dán một trang kết quả: (1) tìm trang nhà của key;
    (2) tựa + H1 **mở đầu nguyên văn câu gõ**; (3) FAQ đầu = câu đó, câu đầu của đáp là đáp án,
    có số + ngày; (4) mỗi câu ở ô "Mọi người cũng hỏi" chưa có nhà thì thêm FAQ; (5) sửa chỗ AI
    Overview đang nói sai, có nguồn; (6) link từ /hoi-nhanh với chữ đúng câu tra; (7) báo Chú yêu
    cầu lập chỉ mục, rồi để yên 3–4 tuần. Key giao dịch ("bán đất … giá rẻ") thì Panorama
    vẫn đánh, nhưng bằng góc thông tin (số Index, bẫy), không làm trang rao — xem 26d. Đã áp 26/9: `/dac-san-nam-ban`,
    `/len-tho-cu-het-bao-nhieu-tien`, `/nam-ban-la-gi`,
    `/mua-dat-nam-ban-500-trieu-1-ty` (tựa chốt lại cùng ngày: "500 triệu đến 1 tỷ mua được đất gì ở Nam Ban?" —
    key "đất Nam Ban giá rẻ" có nhà riêng là `/dat-nam-ban-gia-re`, để hai trang Panorama không giành nhau),
    `/dat-nam-ban-gia-re` (bài mới 26/9, key "đất nam ban giá rẻ" và các biến thể),
    `/chuyen-len-nam-ban-song` (key "lên nam ban làm gì để sống", H1 đổi 26/9, mục "sống bằng gì" đưa lên đầu) —
    **khóa tựa sáu bài này tới hết 25/10/2026**, cùng lý do như bài Nam Hà.
    **27/9/2026 — key "nam ban chữa lành"** (Chú dán trang kết quả): site chưa có trang nào → dựng `/nam-ban-chua-lanh` — **tựa Chú chốt 27/9: "Đi chữa lành ở Nam Ban: nên đi đâu, ở đâu, mùa nào?"** (mở đầu bằng cụm Chú đưa; slug giữ nguyên)
    (tựa mở đầu nguyên văn câu gõ; góc riêng: không có "khu chữa lành", nhịp chậm, khi nào KHÔNG hợp, chữ "chữa lành" trong
    tin rao đất). Sửa hai chỗ AI Overview đang chép sai từ bài báo 2024: "thị trấn thuộc huyện Lâm Hà" (từ 1/7/2025 là xã
    Nam Ban Lâm Hà) và "khoảng 20 km²" (là thị trấn cũ 2.089 ha; xã nay khoảng 117 km²). KHÔNG nêu tên "Đồi Chữa Lành – Mê Linh
    Panorama" hay homestay nào (§5 kill-list luật 2). Câu "giá phòng một đêm" nhà ở `/homestay-nam-ban-co-lai-khong`, bài mới
    chỉ dẫn link. Đã thêm câu "Đi Nam Ban chữa lành thì đi đâu?" vào `/hoi-nhanh`. **Khóa tựa tới hết 27/10/2026.**
    **3/10/2026 — cụm key "ven Đà Lạt" (Chú dán 7 trang kết quả).** Nhà của từng key, đừng mở trang thứ hai:
    "đất nam ban giá rẻ" → `/dat-nam-ban-gia-re` (đã có, tựa đang khóa) · "đất ven đà lạt giá rẻ" → `/dat-gan-da-lat`
    (tựa đổi 3/10: "Đất ven Đà Lạt giá rẻ ở đâu? Vì sao nhiều người tìm đất gần Đà Lạt ở Nam Ban" — giữ cả key cũ "đất gần
    Đà Lạt") · "vùng ven đà lạt nào tốt nhất", "ven đà lạt nên chọn ở đâu", "đất ven đà lạt nên mua/chọn ở đâu", "vì sao nam
    ban ven đà lạt tốt nhất" → bài mới `/vung-ven-da-lat-nao-tot-nhat` (bảng tám vùng, dữ kiện CHỈ lấy từ các bài so sánh
    cặp trong repo; giá chỉ đưa số Nam Ban tự đo — Luật 23). `/len-lam-dong-nen-song-o-dau` giữ góc "cả tỉnh, theo mục đích
    lên ở"; `/vi-sao-nam-ban-nhieu-giao-dich` giữ góc "vì sao đông người mua bán". Dữ kiện đã sửa ở `/dat-gan-da-lat`: D'ran
    đi lối Trại Mát qua **đèo D'ran** (khoảng 35–40 km), KHÔNG phải đèo Ngoạn Mục; "Lạc Dương" từ 1/7/2025 tách hai (thị trấn
    cũ + xã Lát → phường Lang Biang – Đà Lạt; xã Lạc Dương mới là nơi khác). **Khóa tựa hai bài này tới hết 3/11/2026.**
    **12/10/2026 — key "mua đất nam ban cần kiểm tra gì" (Chú dán trang kết quả: Google lấy nhầm bài BÁN đất, /truoc-khi không có
    trong top 10 dù #1 cho "lưu ý gì").** Dựng nhà mới `/mua-dat-nam-ban-can-kiem-tra-gi` — tựa *"Mua đất Nam Ban cần kiểm tra gì? 10 việc
    nên làm trước khi đặt cọc"* (không dùng "ở đâu": key của `/tra-cuu-dat-nam-ban`; không dùng "lưu ý": key của `/truoc-khi-xuong-tien`).
    Góc riêng: danh sách mười việc theo thứ tự + **mốc 1/7/2025 không còn Phòng TN&MT huyện Lâm Hà** (sửa chỗ AI Overview còn bảo lên
    huyện): hồ sơ đất nộp gần nhất ở bộ phận Một cửa xã Nam Ban Lâm Hà (sang tên, tách thửa nộp được cả ở văn phòng/chi nhánh đăng ký
    đất đai); thông tin thửa đất do Văn phòng đăng ký đất đai tỉnh + chi nhánh khu vực giữ (28 chi nhánh, Báo Lâm Đồng 12/7/2025; mô hình
    cấp tỉnh + chi nhánh GIỮ NGUYÊN, không chuyển về xã — VBHN 90/VBHN-BNNMT, báo 8/1/2026; đừng viết "còn có thể thay đổi"); thông tin
    về người sử dụng đất chỉ cấp khi người đó đồng ý (NĐ 101/2024 Đ61 k3). Không viết hướng dẫn thủ tục từng bước, không nêu tên chi
    nhánh cụ thể. FAQPage chỉ giữ 3 câu (cần kiểm tra gì · "Phòng Tài nguyên và Môi trường huyện Lâm Hà còn không?" · kiểm tới đâu thì
    dừng) — câu "hồ sơ đất Nam Ban nộp ở đâu" có nhà là `/nam-ban-thuoc-xa-nao`, đừng đưa vào schema bài này; câu "đi xem đất cần hỏi gì" chỉ hiển thị (nhà gần: `/doc-the-dat-nam-ban`). Đã gỡ khỏi schema:
    "Mua đất Nam Ban cần kiểm tra những gì để an toàn?" ở `/mua-dat-nam-ban`, "Mua đất Nam Ban cần lưu ý điều gì?" ở `/kinh-nghiem-mua-dat-nam-ban`
    (nhà là `/truoc-khi-xuong-tien`). og bài này cắt từ `duong-vao-khu-dat-xa-nam-ban.webp` (biển số xe đã làm mờ) — tấm lô rào cọc
    `lo-dat-nam-ban-coc-ranh` đã làm og cho 6 bài dưới tên khác, manifest không bắt được vì og đặt tên theo slug: muốn kiểm trùng thì
    so điểm ảnh (thu 240×126, chênh trung bình < ~10 là cùng tấm). Bài bán `/chuan-bi-truoc-khi-ban-dat-nam-ban` có một dòng `div.buyer-note` dẫn người mua sang (div nên
    không vào lời đọc). **Khóa tựa tới hết 12/11/2026.** Đo lại 3–4 tuần: nếu `/truoc-khi` rớt khỏi #1 cho "lưu ý gì" mà trang mới thế
    chỗ thì xem lại.
    **26g — LINK GIỮA 3 WEB: MỞ CÓ KIỂM SOÁT (Chú gật 2/10/2026, ô Villas và ô Panorama cùng thống nhất).**
    (1) **Chỉ trong câu chữ**, đúng chỗ người đọc cần đi tiếp. KHÔNG ở chân trang, thanh menu, khối lặp, trang lô.
    (2) **Trần:** Villas → Panorama 10–15 link; **Panorama → Villas tối đa 5 link**; Panorama → GreenSpacers chỉ ở bài nói về
    trông coi, làm vườn, lấn ranh (trỏ `greenspacers.vn/quan-ly-dat-nam-ban` hoặc `/xu-ly-lan-chiem-dat-tu-xa`, không trỏ trang chủ).
    (3) **ĐỔI 4/10/2026 (Chú chốt: "mấy câu giải thích như này đọc chán quá"): câu link KHÔNG giải thích hệ thống** — không "tôi có…",
    không "web bán đất cùng chủ với Panorama", không "Panorama chỉ chia sẻ chuyện vùng đất". Viết như bước tiếp theo của người đọc:
    *"Đã hiểu khu vực rồi thì có thể xem [những lô đất đang bán ở Gia Lâm] tại Nam Ban Villas."* · *"Ở xa mà cần người tại chỗ…?
    Có thể xem [dịch vụ quản lý đất Nam Ban] tại GreenSpacers."* Chữ trên link tả trang đích, tên web đứng ngoài link. Chuyện cùng
    chủ đã minh bạch ở schema (`#founder` worksFor + sameAs) và `llms.txt` mục "Cùng người phụ trách" — không nhắc lại trong câu. (4) **Không link giữa hai trang trùng ý định**, cả hai chiều: đất giá rẻ, phân lô, Nam Hà sáp
    nhập, bảng giá đất 2026, đấu giá, sân bay, khí hậu, Nam Ban có gì, có đáng sống, đất Đông Thanh, đất Mê Linh, tách thửa,
    lên thổ cư, `/mua-dat-nam-ban-500-trieu-1-ty` ↔ `/dat-nam-ban-duoi-1-ty/`, `/namban-index` ↔ `/thi-truong/gia-dat-nam-ban-hom-nay/`.
    (5) Link sang web khác mở tab mới (`target="_blank" rel="noopener"`). (6) **Số giá: hai số, hai định nghĩa** — Namban Index =
    giá rao thị trường (trung vị 4 loại đất); Villas = "giá các lô Nam Ban Villas đang bán". Panorama KHÔNG lấy số của Villas làm
    giá thị trường; Villas muốn nói giá thị trường thì trích Index kèm nguồn + ngày. (7) Người viết chung: anh Đoàn Quốc Duyệt,
    `@id` `https://nambanpanorama.com/#founder`. (8) Panorama không link tới trang "Nam Ban Sala" của Villas.
    **Link Panorama → Villas đang có (5/5, cập nhật 4/10/2026 theo rà soát của ô Villas):** `/dat-dong-thanh-nam-ban` → cụm lô
    ven hồ Đông Thanh (`/dat-nen/cum-dong-thanh-lakeview-retreat/`) · `/dat-me-linh-nam-ban` → `/dat-ven-da-lat/` · `/dat-gia-lam-nam-ban`
    → `/dat-gia-lam-nam-ban/` · `/dat-trung-tam-nam-ban` → `/dat-trung-tam-thi-tran-nam-ban/` · `/doc-tin-rao-dat-nam-ban` → trang tin rao
    mới. **ĐÍNH CHÍNH ĐIỂM 4 (Chú chốt 4/10/2026, "nói rất nhiều lần rồi"): CÙNG KEY NHƯNG NỘI DUNG HOÀN TOÀN KHÁC THÌ LINK ĐƯỢC** — bài
    khu Panorama (phân tích vùng) link sang trang khu Villas (lô, giá thật) cùng tên khu là đúng. Điểm 4 chỉ còn cấm link giữa hai trang
    **na ná nhau về nội dung** (cùng dàn ý, chép câu, chép số); đừng lấy "trùng key" làm lý do không link nữa. Cả 5 mở tab mới,
    câu viết theo (3). Schema: `#founder` có `worksFor` Nam Ban Villas + GreenSpacers và `sameAs`
    `https://nambanvillas.vn/gioi-thieu/#doan-quoc-duyet` (Villas trỏ ngược lại). `llms.txt` có mục "Cùng người phụ trách".
    **Đã đủ trần — muốn thêm thì phải bỏ một link cũ.** Link Panorama → GreenSpacers: `/giu-dat-nam-ban-tu-xa`,
    `/dat-nam-ban-chua-xay`, `/mua-nha-nam-ban-khong-o`.
    GreenSpacers đã có sameAs trỏ https://nambanpanorama.com/#founder và 2 link vào /dinh-gia-dat-nam-ban, /namban-index (tính vào phần link vào Panorama).
    **26e — ĐỢT BÀI BỔ SUNG 26/9/2026 (đối chiếu 72 trang Villas, 0 trùng nội dung đáng kể):** thêm
    `/bang-gia-dat-nam-ban` (Phụ lục 35, NQ 82/2025/NQ-HĐND), `/dau-gia-dat-nam-ban`, `/tuyen-tranh-nam-ban`,
    `/khi-hau-nam-ban`, `/du-lich-nong-nghiep-nam-ban`; đổi tựa `/nam-ban-co-dang-song` sang "Nam Ban có
    đáng sống không?…". Ba sự thật đã kiểm, đừng viết ngược: (1) **đấu giá đất ở Nam Ban tới 9/2026 chỉ
    thấy tài sản thi hành án và ngân hàng**, chưa thấy phiên nhà nước giao đất ở; (2) **chưa có dự án
    "tuyến tránh Nam Ban"** nào được công bố (có ĐT.725C tránh Tà Nung trong QĐ 1727/QĐ-TTg, đường tránh
    Đinh Văn trong QĐ 662/QĐ-UBND, và đề xuất tuyến thác Voi – Liên Khương); (3) **"Nam Ban Sala" không có
    văn bản chính thức nào**, công ty đứng tên đăng ký ngành chính là đất nghĩa trang — Panorama không
    viết bài này. **Bảng giá đất KHÔNG còn bắt buộc cập nhật hằng năm**: NQ 254/2025/QH15 (hiệu lực
    1/1/2026) — bảng giá chỉ sửa khi cần, hệ số điều chỉnh giá đất ban hành mỗi năm; đã sửa ở
    `/chi-phi-dat-dai-nam-ban`, `/len-tho-cu-het-bao-nhieu-tien`, `llms-full.txt`.
    **26d — HAI WEB CÙNG ĐÁNH MỘT KEY LÀ BÌNH THƯỜNG (Chú chốt lần cuối 26/9/2026, thay mọi ghi chú
    "nhường key" trước đó).** Hai tên miền độc lập được Google chấm riêng, cùng nằm trang 1 là chiếm hai chỗ.
    "Tự giành chỗ" chỉ xảy ra giữa hai trang **trong cùng một web** — nên trong Panorama vẫn giữ mỗi key
    một nhà. Rủi ro thật chỉ hai: (1) hai bài na ná nhau — cùng dàn ý, câu chữ, chép số của nhau → mỗi bên
    viết góc riêng; (2) link qua lại dày đặc kiểu web vệ tinh → chặn bằng trần số link và luật chỉ đặt trong câu chữ (Luật 26g). **Góc riêng:** Villas = lô thật, giá thật, dịch vụ, nút gọi; Panorama = phân tích, số đo
    Index, hướng dẫn. KHÔNG ép bên nào đổi tựa vì bên kia đang đánh cùng key. Chi tiết đợt chi phí: Panorama giữ mọi key **hỏi thông
    tin chi phí** ("chi phí san lấp, làm hạ tầng", "lên thổ cư giá bao nhiêu", "tách thửa", "sang
    tên"). Villas là trang bán hàng + dịch vụ: 7 trang chi phí bên đó đã đổi tựa sang "Dịch vụ …" /
    "Mua lô đã có hạ tầng hay tự làm", giữ nguyên đường dẫn. **Luật 3 web: xem 26g** (thay câu cũ "Villas không link sang Panorama"). Đừng đổi tựa bài Panorama sang câu
    không ai gõ để "nhường" Villas (đề xuất "cách tự ước chi phí làm hạ tầng đất vườn" đã bị bác).
    Số máy múc Chú cấp: "xe múc, xe nhỏ và xe lớn" (gõ Telex: "nbhort" = nhỏ, "lo0wn" = lớn) —
    400–800 nghìn/giờ là máy múc cỡ nhỏ tới lớn, bao công + dầu; **xe lu, xe ben chưa có số riêng**.
    **26f — CỤM CÀ PHÊ / BƠ / DÂU TẰM ĐÃ DÀY, RÀ NHÀ TRƯỚC KHI VIẾT (Chú nhắc 26/9/2026: "bài bơ và cafe
    đã viết rất nhiều, kể cả dâu tằm").** Hơn 30 trang vi đụng tới vườn. Nhà của từng câu, đừng mở trang mới:
    loài cà phê → `/ca-phe-nam-ban` · mùa hoa, mùa hái, công hái theo ngày → `/mua-ca-phe-nam-ban` ·
    năng suất, chi phí CHĂM 55–85 triệu/ha/năm, lời bao nhiêu → `/mua-vuon-ca-phe-nam-ban` · mua đất có vườn
    cà phê → `/mua-dat-co-vuon-ca-phe` · chi phí TRỒNG MỚI, mật độ, giá cây giống → `/chi-phi-trong-ca-phe-nam-ban`
    (26/9) · bơ lời bao nhiêu, mật độ bơ, chi phí sào bơ 8–15 triệu/năm → `/vuon-bo-loi-bao-nhieu` · mua đất có
    vườn bơ, bơ mấy năm cho trái → `/mua-dat-co-vuon-bo` · mùa bơ, giá bơ tại vườn → `/mua-bo-nam-ban` · diện
    tích dâu tằm (686 ha) → `/dau-tam-nam-ban` · làng nghề, du lịch canh nông → `/du-lich-nong-nghiep-nam-ban` ·
    công nhật chung, thuê làm vườn → `/thue-nguoi-lam-vuon-nam-ban` · cho mượn/thuê/ăn chia đất →
    `/hop-tac-canh-tac-dat-nam-ban`. **Không làm trang "chi phí trồng bơ" riêng** — khi có giá giống bơ thì thêm
    mục vào `/vuon-bo-loi-bao-nhieu`. Trước khi viết bài vườn mới: quét FAQPage toàn site tìm câu gần giống
    (đã bắt được câu dâu tằm trùng giữa `/du-lich-nong-nghiep-nam-ban` và `/dau-tam-nam-ban`, gỡ khỏi schema bài mới).
    **Số đã chốt 27/9/2026 (Chú gửi bản rà nhiều nguồn):** (1) **công hái cà phê** — bỏ "1.000 đồng/ký"; dùng
    mặt bằng **Lâm Đồng vụ 2025–2026: 1.500–2.000 đồng/ký quả tươi** (vụ trước 1.000–1.200; Người Lao Động qua
    VietnamBiz 29/12/2025), luôn ghi "chưa có số riêng cho Nam Ban". Kéo theo `/mua-vuon-ca-phe-nam-ban`: tiền hái
    vườn 2,5 tấn nhân ~19–25 triệu, chi phí 55–85 triệu/ha, lời 160–190 triệu, dòng tiền **0,6–1,1 %** giá trị đất
    (bản cũ ghi "1–2 %" là tính sai). (2) **Cây bơ 034 ghép 45.000–55.000 đồng/cây** (giá niêm yết ba vườn ươm,
    kiểm 27/9/2026; ông Dậu – Bảo Lâm bán 50.000 đồng năm 2023, Dân trí 10/6/2024) — đã vào `/vuon-bo-loi-bao-nhieu`.
    (3) **Công đào hố + trồng bơ: KHÔNG ghi số** tới khi có 2–3 báo giá thật ở Nam Ban. Định mức QĐ 17/2026 của
    Lâm Đồng là định mức cây xanh đô thị (hố 40×40), đừng nhân nó thành "giá công trồng bơ Nam Ban".
    (4) **Giá thuê chỗ ở Nam Ban (Chú cấp 27/9/2026):** villa mới xây 8–15 triệu/tháng (tùy nhiều yếu tố), nhà cho
    thuê bình thường 4–8 triệu/tháng, khách sạn 250–800 nghìn/đêm, homestay đầu tư bài bản làm chuyên nghiệp
    800 nghìn–1,2 triệu/đêm. Đã vào `/en/long-term-rental-nam-ban`, `/ko/dalat-handal-salgi`,
    `/homestay-nam-ban-co-lai-khong` (thay mức cũ 400 nghìn–1 triệu/đêm). Quy đổi USD theo ~26.000 đồng/USD.
    **Cụm khách nước ngoài (27/9/2026):** EN = hub cho mọi khách nước ngoài, KO = nhánh 한달살기; chưa làm FR/ZH/JA
    (chưa thấy nhu cầu). Đã sửa câu SAI "mua đất qua vợ/chồng người Việt là đường phổ biến, chắc nhất" ở 5 ngôn ngữ —
    đúng luật: người nước ngoài không đứng tên sổ đỏ, mua trong hôn nhân sổ chỉ ghi tên người Việt, người nước ngoài
    chỉ sở hữu nhà trong dự án thương mại. Trang tiếng Hàn dùng `word-break:keep-all`. Chờ làm: bài EN chi phí sống,
    bài EN visa + tạm trú 1–3 tháng (rà pháp lý riêng).

---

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

## 8. HUB — PHÂN CẤP THỊ GIÁC + CHỖ CHO BÀI MỚI (Chú gật 4/10/2026; phiếu "XXI. PANORAMA HUB VISUAL HIERARCHY")

**CONTENT GROWS. IA DOES NOT GROW CHAOTICALLY. VISUAL COMPLEXITY MUST NOT GROW WITH CONTENT VOLUME.**
Nội dung (bài nào, ở đâu, link gì) là một hệ thống; phân cấp thị giác là hệ thống khác. Hai hệ thống
không được tự ý làm thay đổi nhau: không sửa nội dung để chữa một lỗi thuần thị giác, không đổi IA để layout đẹp hơn.

### 8.1 Đã làm 4/10/2026 — trạng thái hiện tại của 3 hub
**KHÓA bản `2a1b662` (Chú chốt 4/10/2026: "khóa, đừng bày thêm").** Không chỉnh giao diện ba hub nữa; hub chỉ đổi khi
có lý do IA thật (Chú duyệt). Việc từ đây: chất lượng bài, ý định tìm kiếm, thực thể, link nội bộ, dữ liệu.
- CSS chung ở **cuối `hub-system.css`** (khối "③ PHÂN CẤP CHƯƠNG"), áp cho `body.hub-guide` (/dat), `.hub-story`
  (/nam-ban), `.hub-dossier` (/dau-tu). Muốn chỉnh thì sửa ở đó, đừng dán CSS vào từng trang.
- **Tên chương là `<h2 class="heye">`** trong `<section class="hgroup">` — /nam-ban 4 chương, /dat 7, /dau-tu 5.
  Chữ giữ nguyên văn. Cấu trúc ngữ nghĩa: **H1 hub → H2 chương → tên bài là link** (KHÔNG biến tên bài thành H2).
- Số chương: /dat và /nam-ban do CSS đếm (`counter(chap)`, không nằm trong HTML); /dau-tu dùng `.gnum` có sẵn.
- Thang chữ: số 11px sans · chương Fraunces 27px (mobile 23) + vạch mực 1px · bài đầu 24px (mobile 22) · hai bài
  sau 18px · bài phụ 15,5px màu trầm · "Thêm N bài" 12px. Cột bài chính 1,5 / 1 / 1. Trước mỗi chương 96px (mobile 68).
- /dau-tu: chương có câu dẫn thì vạch kẻ chạy dưới câu dẫn. Câu dẫn chương CHỈ có ở /dau-tu — không ép /nam-ban, /dat.
- Tên bài trong danh sách là khối riêng + `text-wrap:balance`; dòng mô tả `pretty`. Đo bằng font thật 6 khổ:
  từ ~50 chỗ rớt một chữ còn 0.
- Chưa làm, muốn làm phải hỏi Chú: mục lục số chương chạy dọc lề (cần JS), câu dẫn cho mọi chương.

### 8.2 Cấp bậc mỗi hub phải đọc ra được bằng mắt
HUB (H1) → CHƯƠNG → (cụm con, chỉ khi thật cần) → BÀI CHÍNH → BÀI PHỤ → THU GỌN (`<details>`).
Không để chương, cụm con và tên bài cùng một độ nặng thị giác. Phân cấp bằng cỡ chữ, độ đậm, khoảng trắng,
vị trí, vạch mảnh — **không bằng màu, card, badge, icon, shadow, gradient**. Không làm tiêu đề "to đùng" để gây chú ý.
Nhìn một màn hình phải trả lời được trong vài giây: tôi ở đâu · chương nào · bài nào quan trọng nhất · đọc gì
tiếp · muốn sâu hơn thì ở đâu. Không trả lời được → phân cấp chưa đạt.

### 8.3 Vai trò bài trong một chương
LEAD = bài quan trọng nhất với ý định của chương · SECONDARY = bài hỗ trợ chính · SUPPORTING = câu hỏi cụ thể,
bổ sung · COLLAPSED = vẫn cần được tìm thấy nhưng không cần chiếm mắt. **"3 lớn + vài nhỏ" là nếp tham khảo,
không phải luật**: số bài hiện ra tùy độ quan trọng, hành trình người đọc, độ sâu, số bài mạnh đang có. Không viết
thêm bài hay thêm mục chỉ để layout cân.

### 8.4 Ba hub — ba hành trình, một ngôn ngữ thị giác
`/nam-ban` = hiểu Nam Ban · `/dat` = đánh giá / mua một mảnh đất · `/dau-tu` = đánh giá thị trường, thesis, một
thương vụ. Dùng chung ngôn ngữ thị giác, KHÔNG ép chung cấu trúc nội dung. Hub mới sau này cũng vậy.

### 8.5 Bài mới vào hub — quy trình
Ý định tìm kiếm chính (+ thực thể chính; có thể kèm nhiều câu tra/thực thể phụ) → kiểm trùng ý định trong Panorama
→ chọn hub → chọn chương → chọn vai trò (mặc định **SUPPORTING hoặc COLLAPSED** — đưa bài lên hàng lớn là quyết
định biên tập, hỏi Chú) → link nội bộ thật sự hữu ích (theo quan hệ ý nghĩa và hành trình; không ép đủ số lượng,
không bắt buộc hai chiều) → cập nhật hub (link nằm sẵn trong HTML) → QA SEO/AEO/GEO/UX.
Ví dụ "chi phí làm sổ đất Nam Ban": ý định chi phí/pháp lý → /dat "Pháp lý và trước khi đặt cọc" hoặc /dau-tu
"Giá vốn, pháp lý & dòng tiền" tùy ý định chính → vai SUPPORTING → không mở chương, không mở hub.
**Bài mới không tự làm đổi IA hay layout của hub.** Không vừa chương nào thì DỪNG và báo
`IA CONFLICT — bài mới chưa có vị trí phù hợp trong hub. Không tự tạo section.` Chú duyệt rồi mới đổi.

### 8.6 Mobile, desktop, ảnh
Mobile có phân cấp riêng, không chỉ thu nhỏ desktop; không cuộn ngang để chứa điều hướng (ngoại lệ đã có: dải nút
"Đọc theo thứ tự/Bạn đang ở đâu?" ở /dat, /dau-tu); không carousel khi danh sách đọc thẳng được. Desktop không thêm
sidebar lớn cho "sang". Ảnh là nhịp nghỉ (khoảng 1 ảnh / 2–3 chương), không phải thumbnail cho mọi bài; chương có
thể hoàn toàn bằng chữ.

### 8.7 QA sau mỗi lượt sửa thị giác hub
360 / 390 / 768 / 1024 / 1440 / 1920: phân cấp chương và bài chính/phụ · khoảng trắng · ngắt dòng (đo bằng font
thật: tải CSS Google Fonts về và chặn request bằng `page.route`, vì máy QA không tải được font — font dự phòng
ngắt dòng khác hẳn) · không tràn ngang · neo nhảy không bị thanh menu che (96px) · `<details>` mở/đóng · vùng chạm
≥ 44px · tương phản · link, title, schema, H1 KHÔNG đổi so với trước.
Nguyên tắc cuối: làm hub đẹp bằng **bớt nhiễu + tạo cấp bậc + tạo khoảng trống + làm rõ bước tiếp theo**,
không bằng thêm UI.
