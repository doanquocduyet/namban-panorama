# Vận hành chuyên đề — hub, mạng xã hội, nguồn tin, Brief, đính chính, phiếu content

<!-- Tách nguyên văn từ CLAUDE.md ngày 17/12/2026 (Chú duyệt "Rút gọn CLAUDE.md"). Luật ở đây vẫn có hiệu lực như khi nằm trong CLAUDE.md; CLAUDE.md giữ bản tóm tắt + chỉ đường. -->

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
(34 bài từ 21/12/2026: thêm `/dat-nam-ban-khi-nao-thi-truong-phuc-hoi` vào danh sách nhỏ mục 01 ngày 21/12; trước đó 33 bài từ 14/12/2026: thêm `/kinh-doanh-bat-dong-san-nam-ban` vào `<details>` mục 04 ngày 20/10, `/deo-ca-nam-ban` vào `<details>` mục 03 ngày 14/12); link trong khối trả lời nhanh đầu trang KHÔNG tính.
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
**MỞ RỘNG FACEBOOK TỪ 19/12/2026 (Chú duyệt 18/12/2026: "đọc chi tiết và xem cái nào tốt, tối ưu nhất và sửa", sau khi đối chiếu
phương án của em với bản góp ý của ô khác).** Trang Facebook/IG/Threads không bó vào Nam Ban nữa: kể đời sống, mùa vụ, đường sá, thời tiết
của **Đà Lạt, vùng ven, Lâm Đồng**; bất động sản giữ khoảng 10 % (hiện 3/42 bài). Web vẫn là publication về Nam Ban, chỉ mạng xã hội rộng ra.
Từ 19/12: loạt thẻ "Cao nguyên hỏi nhanh" (Festival Hoa, vì sao Đà Lạt lạnh hơn, Lâm Đồng mới, Lạc Dương thành hai nơi, vùng ven mỗi
nơi một kiểu, mỗi vùng một nghề) — dữ kiện CHỈ lấy từ bài đã kiểm trên site (`lam-dong-co-gi-de-lam-an`, `vung-ven-da-lat-nao-tot-nhat`,
`nam-ban-hay-lac-duong`…); 9 bài vui chọn từ bản nháp 16 bài (bỏ kiểu bình chọn C và phần lớn hài bất động sản); bớt video ghép ảnh tĩnh
(còn 4); câu hỏi chỉ giữ câu thật, rộng (xưa và nay, món dẫn khách, tên cũ hay tên mới). TAGS còn `#LamDong` + một tag riêng. Lý do: Meta
2026 đẩy bài cho người chưa theo dõi theo sở thích — "Nam Ban" quá ít người quan tâm sẵn; nội dung gốc (ảnh/video tự quay, thẻ tự thiết kế)
được ưu tiên; bài link thấp nhất (để link ở comment). Không đổi: luật số liệu, không engagement bait, không rao. Chưa có số đo thật trước
18/12 vì `social-stats.yml` chưa từng lưu file (vá 18/12) — mốc đầu tiên thứ Hai 21/12, so lại sau 30 ngày. Viết thêm bài Đà Lạt/Lâm Đồng
cho lịch sau 8/2 thì phải có nguồn kiểm như bài web; ảnh Đà Lạt chỉ dùng ảnh Chú chụp (hiện gần như chưa có → ưu tiên thẻ chữ).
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

**PANORAMA BRIEF 08–11 + BỘ DỰNG BRIEF (31/12/2026).** Bản thảo ở `docs/brief/so-NN.md` (đầu file là khối JSON: slug, nhãn, tựa, mô tả, ảnh, thẻ đọc tiếp), dựng bằng
`python3 tools/brief-bai/make.py NN <ISO>` rồi `python3 tools/add-toc.py <slug>`; khuôn lấy từ `/mua-nha-xay-san-nam-ban`, không FAQ. Số 08, 09, 10 đăng 31/12/2026; **số 11
đăng 2/1/2027**. Mỗi Brief phải có ít nhất một chuyện Chú kể thật, em không tự bịa thay Chú; không viết "tôi làm nghề đất" (chọi với Brief 06 "không đại diện bên bán").
Việc phải làm khi thêm một số: thẻ + ItemList ở `brief.html`, hub (vai thu gọn), sitemap, llms.txt, khối trong llms-full, câu link ngược, mục hàng đợi MXH (ngày trống của chiến dịch, `now: true`).
**Sài Gòn → Nam Ban (Chú xác nhận 31/12/2026):** cao tốc tới Phan Thiết rồi QL28B khoảng **4–5 tiếng** khi đường thoáng; theo QL20 khoảng 5–6 tiếng; nói gộp thì "khoảng 4–6 tiếng tùy lối". QL28B
đã làm lại xong (khoảng 68 km); Chú cho biết khai thác toàn tuyến từ 9/2026 nhưng chưa thấy báo nào ghi mốc đó → bài không in tháng, nguồn dẫn VietnamPlus 14/12/2026 "cơ bản hoàn tất".
**Hình của Brief (Chú nhắc 31/12/2026 "các bài brief sao ko đưa hình vào"):** mỗi Brief có một hình ngay dưới mục lục, trước "Nếu hỏi nhanh" (trong `docs/brief/so-NN.md` là mục ảnh `"@đầu"`), không để hình đầu nằm sâu
giữa bài. Trang `/brief`: mỗi thẻ có ảnh `images/the-<slug>.webp` 720×378 (`make.py` tự sinh). Thêm số mới thì chép nguyên khuôn thẻ `class="bf-the"` đang có.
