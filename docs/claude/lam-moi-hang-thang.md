# Làm mới trang quan trọng mỗi tháng (Chú duyệt 26/12/2026: "Duyệt 4 đợt, tự đăng")

**Mục tiêu:** trang quan trọng và trang đang có thứ hạng luôn đúng, và trả lời thêm câu người ta đang hỏi. KHÔNG phải để ngày trông mới:
Google liệt "đổi ngày cho trang trông mới khi nội dung không đổi đáng kể" vào dấu hiệu xấu, và nói thêm bớt chữ chỉ để trông mới không
giúp lên hạng; `lastmod` chỉ được dùng khi đúng (trang Creating helpful content, Build a sitemap — đọc 26/12/2026).

## Máy làm gì
- `gsc-report.yml` (thứ Hai) gọi `tools/refresh/pick.py`: tháng chưa có hàng đợi thì lập 32 trang = key quan trọng + trang sát trang 1 + trang đang
  hiện nhiều + trang lâu chưa kiểm; xếp trang lâu chưa kiểm lên trước. Trang máy tự cập nhật và hub khoá giao diện không vào danh sách (`SKIP`).
- `tools/refresh/queue.json` công khai: chỉ slug, lý do, chỗ nghi cũ. Từ khoá và số Google của từng trang nằm trong `lam-moi.md` của gói mã hoá
  `docs/gsc-private/latest.*` (mở theo `deploy-gsc.md`). Không bao giờ chép từ khoá, số Google vào repo.
- `tools/refresh/log.json`: sổ kiểm. Không xoá.

## Phiên Claude làm gì (ngày 8, 14, 20, 26 hằng tháng, mỗi đợt 8 trang)
1. `python3 tools/refresh/pick.py --next 8`. Mở `lam-moi.md` nếu đọc được khoá; không đọc được thì vẫn làm, bỏ bước thêm câu hỏi mới.
2. Mỗi trang đọc hết bài rồi kiểm: số, ngày, tên văn bản, tình trạng dự án, khớp với các trang khác. Nguồn gốc ưu tiên văn bản, cổng nhà nước, Báo Lâm Đồng,
   báo lớn; các nguồn lệch nhau thì ghi khoảng hoặc bỏ. Giá đất chỉ lấy Nam Ban Index.
3. Chỉ sửa khi có cái mới thật: dữ kiện đổi, chỗ sai, chỗ đã cũ, hoặc một câu hỏi thật trên Google mà bài chưa trả lời (câu đó chưa có nhà khác).
   Tối đa một mục mới và một câu FAQ mới mỗi trang. Không viết lại văn, không thêm chữ cho dài.
4. **Tựa và H1 giữ nguyên.** Muốn đổi thì ghi vào báo cáo, chờ Chú. Mô tả trang được sửa khi chưa trả lời thẳng.
5. Trang có sửa: đổi `dateModified`, sửa FAQ thì sửa cả schema, `llms.txt` nếu dữ kiện đổi, rồi `tools/llms-full-refresh.py <slug>`; dữ kiện đổi thì quét cả site
   (Luật 11). Trang không có gì mới: KHÔNG đụng file, KHÔNG đổi ngày.
6. Ghi sổ từng trang: `pick.py --done <slug> sua|giu "ghi gì"`.
7. Đợt đầu tháng: so số 28 ngày của trang đã sửa tháng trước với kỳ trước. Trang tụt rõ (mất hơn nửa lượt hiện hoặc tụt trên 5 bậc, cả hai kỳ từ 20 lượt hiện)
   thì xem lại chỗ đã sửa và báo Chú. Trang ít lượt hiện hơn thế thì đừng kết luận.

## Chỉ thêm ảnh thì không đổi ngày
Đợt 25/12/2026 đã đổi `dateModified` khoảng 90 bài chỉ vì gắn ảnh; từ 26/12/2026 không làm vậy nữa. Vì đợt đó, `dateModified` không còn cho biết chữ của bài cũ hay mới:
muốn biết thì xem `log.json`.

## Nhật ký
- **Đợt 1, 26/12/2026:** sửa 7/8 trang + `/nam-ha-sap-nhap-nam-ban` (cùng dữ kiện). Mới: hồ sơ ba phường qua Chính phủ (NQ 420/NQ-CP, 8/12/2026, còn chờ UBTVQH);
  quy hoạch chung 5 phường Đà Lạt 68.089 ha không có Nam Ban (QĐ 4452, tới 20/11 còn lấy ý kiến); tách thửa = QĐ 54/2026/QĐ-UBND; bảng mùa bơ theo tháng.
  Sửa sai: Liên Khương ĐÃ là cảng hàng không quốc tế (bài Đức Trọng ghi "đang có chủ trương"); Măng Đen thuộc Quảng Ngãi từ 1/7/2025; giờ chợ ở bài Một ngày lệch bài Chợ.
  `/cho-nam-ban` không có gì mới, giữ nguyên ngày. Ngày Scoot bay: báo ghi lệch (21/1 và 25/1/2027) nên ghi "cuối tháng 1/2027".
