# Chống chép web: bằng chứng, dò bản chép, xin gỡ (Chú duyệt "Làm 2,3,4", 30/12/2026)

**Nói thẳng:** không có cách chặn tuyệt đối. Người xem được thì máy đọc được. KHÔNG chặn bot AI để chống chép (mất hiện diện trên ChatGPT, Gemini, Claude;
kẻ cố ý chép vẫn lách được). KHÔNG siết thêm lớp chặn bôi đen. KHÔNG ghi chữ bản quyền trên trang (Chú: "rất quê mùa").

## 1. Bằng chứng mình có trước
- `python3 tools/chong-chep/dau-van.py` → `docs/bang-chung/<YYYY-MM>.txt`: SHA-256 của mọi trang, ảnh, dữ liệu, bản đồ + ngày đăng.
- `ots stamp docs/bang-chung/<YYYY-MM>.txt` (`pip install opentimestamps-client`) → file `.ots`: dấu thời gian do bên thứ ba giữ, chỉ gửi đi mã băm, không gửi nội dung.
  Dấu mới đóng còn "chờ"; tháng sau chạy `ots upgrade docs/bang-chung/*.ots` là xong hẳn. File `.txt` đã đóng dấu thì KHÔNG sửa một chữ nào.
- Muốn chứng minh một file: băm lại bản cũ trong git, khớp dòng trong sổ, rồi `ots verify`.
- Khai cho máy đọc: `copyrightHolder` + `copyrightYear` trên WebSite (trang chủ), Article của `/ban-do-nam-ban` và `/namban-index`. Ảnh đã có thông tin bản quyền trong file.
  Trang mới không bắt buộc thêm.
- **Bài có dùng AI (Nghị định 17/2023, bản hợp nhất 6154/VBHN-BVHTTDL 2026, Điều 5a, hiệu lực 9/4/2026):** quyền tác giả chỉ phát sinh khi con người đóng góp đáng kể và mang
  tính quyết định; sản phẩm hoàn toàn do AI làm ra thì không có quyền; khi đòi quyền phải kê khai trung thực việc dùng AI và chứng minh bằng bản thảo, dữ liệu đầu vào,
  lịch sử câu lệnh. → Giữ ảnh gốc, ghi âm, lời Chú kể, lịch sử phiên làm việc. Không xoá.
- Đăng ký ở Cục Bản quyền tác giả là việc Chú đứng tên (Điều 38, 39, 39a): tờ khai theo mẫu Thông tư 08/2026/TT-BVHTTDL, 2 bản sao tác phẩm nếu nộp giấy, giấy tờ nhân thân,
  bản cam đoan và mô tả việc dùng AI nếu có. Rà soát trong 22 ngày làm việc; hồ sơ hợp lệ thì cấp trong 15 ngày làm việc. Không bắt buộc để có quyền.

## 2. Dò bản chép (phiên lịch ngày 28 hằng tháng)
1. `python3 tools/chong-chep/do.py chon 12` → 12 câu riêng, mỗi tháng nhóm bài khác nhau.
2. Mỗi câu một lượt WebSearch, loại nambanpanorama.com. KHÔNG cào trang kết quả Google.
3. Trang lạ có vẻ giống → `do.py so <url>`. Đọc kết quả: từ 15 % hoặc từ 60 cụm trùng là nghi chép, mở ra đọc bằng mắt; dưới 20 cụm thường là câu hành chính ai cũng ghi. "KHÔNG kết luận được"
   thì nói đúng như vậy, đừng báo là sạch.
4. Không tính: nambanvillas.vn, greenspacers.vn, trang mạng xã hội của mình, bài trích ngắn có ghi nguồn (đó là điều mình muốn).
5. Giới hạn: công cụ tìm chỉ thấy trang đã được lập chỉ mục, không thấy nhóm Facebook kín, Zalo.
6. Không ghi tên trang nghi chép vào repo công khai; báo Chú trong câu trả lời.

## 3. Thấy bị chép thì làm gì (Chú đứng tên gửi, Claude soạn)
Thứ tự: chụp màn hình có ngày + lưu địa chỉ trang → nhắn chủ trang xin gỡ hoặc ghi nguồn, hẹn 3 ngày → không trả lời thì gửi Google và bên cho thuê máy chủ cùng lúc.
- Google Tìm kiếm: https://support.google.com/legal/troubleshooter/1114905 (chọn Google Search → vi phạm bản quyền).
- Trang đặt ở Vercel: https://vercel.com/abuse?abuseType=dmca · nơi khác: tra bên giữ máy chủ của tên miền đó.
- Facebook: bấm ba chấm trên bài → Báo cáo → quyền sở hữu trí tuệ.
- Chỉ khai phần chắc chắn là của mình (chữ Chú viết, ảnh Chú chụp, số Index mình đo). Khai sai thì người khai chịu trách nhiệm.

**Mẫu nhắn chủ trang:** "Chào anh/chị, trang [link của họ] đang dùng nguyên văn bài [tên bài] của Nam Ban Panorama, đăng ngày [ngày]: [link của mình]. Nhờ anh/chị gỡ,
hoặc chỉ trích một đoạn ngắn và ghi nguồn kèm link, trước ngày [ngày]. Cảm ơn anh/chị."

**Mẫu gửi Google / nơi giữ máy chủ:** "I am the copyright owner of the article/photos at [our URL], first published on [date]. The page at [their URL] reproduces [the full text / these photos]
without permission. I have a good faith belief that this use is not authorized by the copyright owner, its agent, or the law. The information in this notice is accurate, and under penalty of
perjury, I am the owner of the exclusive right that is infringed. [Full name, contact, signature]"

## 4. Thứ khó chép
Index đo mỗi tuần · ảnh Chú chụp · nhận định của người sống ở đây. Bài mới nên có ít nhất một trong ba. Mỗi Brief: Claude lo dữ kiện có nguồn và câu hỏi, Chú trả lời bằng ghi âm,
Claude dựng bài từ lời Chú (bản ghi cũng là bằng chứng ở mục 1).

## Nhật ký
- **30/12/2026, lượt đầu:** tìm 5 câu riêng + 3 cụm chủ đề, đo 7 trang cùng chủ đề. Không thấy trang nào chép; 3 trong 7 trang không đọc được nên chưa kết luận.
