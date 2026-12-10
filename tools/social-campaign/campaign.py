#!/usr/bin/env python3
"""Chiến dịch mạng xã hội 60 ngày (Chú giao 10/12/2026: "nghiên cứu và làm tất cả mọi cách để fb được viral,
chiến dịch 60 ngày, lâu lâu đăng xen kẽ").

Facebook là kênh riêng, không chỉ đăng lại bài web: mỗi ngày một bài ảnh / câu hỏi / thẻ số / video ngắn, chữ ngắn,
không link trên bài (thẻ số có link nguồn ở comment). Ngày trống trong lịch = ngày bài web tự chọn chen vào
(luật ở tools/social_auto.py, hằng CAMP_LATE).

Luật nội dung:
- Chỉ dùng ảnh đã biết chụp ở đâu (tên file có nam-ban / đông thanh / gia lâm / mê linh / chùa Linh Ẩn…).
- Dữ kiện chỉ lấy từ bài đã kiểm trên site.
- Không xin like / share / tag / bình luận cho có (Meta hạ phân phối "engagement bait"); chỉ hỏi câu thật.
- Không rao đất, không giá chào, không SĐT.

Chạy:  python3 tools/social-campaign/campaign.py assets   # sinh ảnh JPEG, thẻ số, video
       python3 tools/social-campaign/campaign.py queue    # ghi/cập nhật mục `camp` trong data/fb-queue.json
       python3 tools/social-campaign/campaign.py preview  # trang xem trước (scratchpad)
"""
import json
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SITE = "https://nambanpanorama.com"
TAGS = "#NamBan #LamDong"

# kind: anh · hoi (câu hỏi thật cho cộng đồng) · doi-song · the (thẻ số) · video
PLAN = [
    ("2026-12-11", "anh", ["flycam-thac-voi-trung-tam-nam-ban"],
     "Thác Voi nằm ngay giữa trung tâm Nam Ban. Nhìn từ trên cao mới thấy nhà cửa quây quanh dòng thác thế nào.\n"
     "Từ năm 2021 thác đóng cửa đón khách; tỉnh đang chọn nhà đầu tư mới.", "#ThacVoi", None),
    ("2026-12-12", "the", "o-dau",
     "Lần đầu lên Nam Ban, nhớ ba con số: cách Đà Lạt khoảng 25 km, chừng 45 phút qua đèo Tà Nung; "
     "cách sân bay Liên Khương khoảng 20 km, đi 35–45 phút.", "#DaLat", "duong-di-nam-ban"),
    ("2026-12-13", "video", ["bien-may-dem-trang-dong-thanh", "bien-may-dem-trang-dong-thanh-2",
                             "nam-ban-ve-dem-tu-tren-cao", "nam-ban-dem-troi-sao"],
     "Đêm trăng ở Đông Thanh, Nam Ban: mây dâng kín thung lũng, đèn nhà nhà le lói bên dưới.", "#BienMay", None),
    ("2026-12-14", "hoi", ["deo-ta-nung"],
     "Bạn lên Nam Ban bằng lối nào? Từ Đà Lạt thì xuống qua đèo Tà Nung, chừng 45 phút. Từ Sài Gòn lên thì người "
     "đi xe khách, người tự lái, người bay về Liên Khương.\nKể giúp lối quen của bạn, người lần đầu đi sẽ đỡ bỡ ngỡ.",
     "#DeoTaNung", None),
    ("2026-12-16", "doi-song", ["cho-thang-long-nam-ban"],
     "Chợ Nam Ban, người ở đây quen gọi chợ Thăng Long. Chợ họp cả ngày, đông nhất buổi sáng, rồi lai rai tới chiều "
     "tối mới vãn.", "#ChoQue", None),
    ("2026-12-17", "anh", ["ca-phe-nam-ban"],
     "Tháng 12, cà phê Nam Ban đang giữa vụ hái. Mùa hái kéo từ tháng 10 tới tháng 1 năm sau, rộ nhất tháng 11 và "
     "tháng 12.", "#CaPhe", None),
    ("2026-12-18", "the", "do-cao",
     "Nam Ban cao khoảng 800–1.000 m, thấp hơn Đà Lạt chừng 500 m. Cùng khí hậu cao nguyên, cùng nền đất đỏ bazan, "
     "chỉ ấm hơn một chút.", "#DaLat", "do-cao-nam-ban"),
    ("2026-12-19", "video", ["gia-lam-ca-phe-chin", "ca-phe-phan-loai-qua-nam-ban", "ca-phe-phoi-nhieu-lo-nam-ban",
                             "ca-phe-qua-chin-len-men-nam-ban", "ca-phe-rang-moc-nam-ban"],
     "Một vụ cà phê ở Nam Ban: hái trái chín, lựa trái, phơi trên giàn, ủ men, rồi rang. Tháng 11 và 12 là lúc cả "
     "vùng bận nhất.", "#CaPhe", None),
    ("2026-12-21", "hoi", ["ca-phe-che-bien-rua-qua-nam-ban"],
     "Vụ cà phê năm nay ở vườn nhà bạn thế nào? Hái xong chưa, trái có đều không?\nNgười làm vườn ở Nam Ban kể một "
     "câu thôi cũng giúp người ở xa hiểu mùa này ở đây ra sao.", "#CaPhe", None),
    ("2026-12-22", "anh", ["doi-ca-phe-suong-nam-ban"],
     "Sáng sớm, sương còn nằm trên những đồi cà phê Nam Ban.", "#CaPhe", None),
    ("2026-12-23", "doi-song", ["gia-lam-ne-nuoi-tam"],
     "Những tấm né nuôi tằm ở Gia Lâm. Cả xã Nam Ban Lâm Hà có khoảng 686 ha dâu tằm, hơn 140 hộ sống với nghề này "
     "(số địa phương công bố năm 2026).", "#DauTam", "dau-tam-nam-ban"),
    ("2026-12-24", "anh", ["nha-tho-giao-xu-nam-ban"],
     "Nhà thờ giáo xứ Nam Ban. Chúc những gia đình đón Giáng sinh ở Nam Ban một đêm an lành.", "#GiangSinh", None),
    ("2026-12-25", "anh", ["tuong-duc-me-nha-tho-nam-ban"],
     "Giáng sinh an lành từ Nam Ban.", "#GiangSinh", None),
    ("2026-12-27", "the", "khi-hau",
     "Nam Ban ấm hơn Đà Lạt một chút: nhiệt độ trung bình năm khoảng 19–21°C, Đà Lạt khoảng 18°C (số theo tài liệu "
     "quy hoạch của tỉnh).", "#DaLat", "khi-hau-nam-ban"),
    ("2026-12-28", "video", ["chua-linh-an-thac-voi-toan-canh", "flycam-tuong-quan-am-chua-linh-an",
                             "hanh-lang-go-chua-linh-an-nam-ban", "chua-linh-an-tuong-quan-am-dem-doc"],
     "Chùa Linh Ẩn và thác Voi nằm sát nhau ở trung tâm Nam Ban, cách Đà Lạt khoảng 25 km. Chùa mở cửa đón khách, "
     "vào tự do.", "#ChuaLinhAn", None),
    ("2026-12-29", "hoi", ["khu-nha-trang-dong-thanh-hoang-hon"],
     "Theo bạn, ngắm hoàng hôn ở Nam Ban thì chỗ nào đẹp nhất?\nTấm này chụp ở khu Nhà Trắng, Đông Thanh.",
     "#HoangHon", None),
    ("2026-12-30", "anh", ["ho-tron-nam-ban-toan-canh-flycam"],
     "Hồ Tròn giữa trung tâm Nam Ban nhìn từ trên cao: bờ đã kè bê tông trọn vòng, giữa hồ còn một đảo cây.",
     "#HoTron", None),
    ("2027-01-01", "anh", ["bien-may-dong-thanh-nam-ban"],
     "Chúc mọi người năm 2027 bình an.\nMột buổi sáng biển mây ở Đông Thanh, Nam Ban.", "#NamMoi", None),
    ("2027-01-02", "the", "xa-moi",
     "Từ 1/7/2025, thị trấn Nam Ban cũ cùng Đông Thanh, Mê Linh, Gia Lâm về chung một xã: xã Nam Ban Lâm Hà, rộng "
     "khoảng 117 km², khoảng 33.000 người.", "#LamHa", "xa-nam-ban-lam-ha"),
    ("2027-01-03", "video", ["pho-nam-ban-dem-hang-dong-cua", "cho-nam-ban-buoi-toi", "san-vuon-ban-dem-nam-ban",
                             "chua-linh-an-san-chua-dem", "dem-den-thung-lung-nam-ban-tu-tren-doi"],
     "Nam Ban về đêm: phố trung tâm, chợ tối, sân chùa Linh Ẩn, và thung lũng lên đèn nhìn từ trên đồi.",
     "#DemNamBan", None),
    ("2027-01-04", "hoi", ["ruong-bap-nam-ban"],
     "Ai đã chuyển lên Nam Ban sống: điều gì làm bạn bất ngờ nhất trong năm đầu?\nMột câu trả lời thật giúp người "
     "đang tính lên nhiều hơn mọi bài viết.", "#SongChamLai", None),
    ("2027-01-06", "anh", ["tam-giac-mach-cum-nam-ban-panorama-thung-lung"],
     "Tam giác mạch ở Nam Ban. Tới nay chỉ thấy ở cụm Nam Ban Panorama, khu đồi gần hồ Bãi Công.",
     "#TamGiacMach", "tam-giac-mach-nam-ban"),
    ("2027-01-07", "doi-song", ["banh-cuon-cho-gia-lam-nam-ban"],
     "Sâu trong chợ Gia Lâm có một hàng bánh cuốn dọn từ chiều tới khuya. Không biển hiệu, chỉ hai chữ viết vội trên "
     "tường; chỗ kiểu này người ở đây mới chỉ nhau.", "#BanhCuon", None),
    ("2027-01-08", "the", "lich-ca-phe",
     "Lịch cà phê Nam Ban: hoa nở tháng 2 tới tháng 4, rộ nhất tháng 3; hái từ tháng 10 tới tháng 1 năm sau, rộ nhất "
     "tháng 11 và 12.", "#CaPhe", "mua-ca-phe-nam-ban"),
    ("2027-01-09", "video", ["deo-ta-nung", "trong-xe-khach-len-nam-ban", "xe-khach-nhin-ra-cua-nam-ban",
                             "thung-lung-nam-ban-may-trang-troi-xanh"],
     "Đường về Nam Ban: đổ đèo Tà Nung từ Đà Lạt, hoặc ngồi xe khách lên từ Sài Gòn. Tới nơi là thung lũng mở ra.",
     "#DeoTaNung", None),
    ("2027-01-11", "anh", ["thung-lung-nam-ban-nha-kinh-nhin-tu-tren-cao"],
     "Thung lũng Nam Ban nhìn từ trên cao: vườn, nhà kính và nhà dân xen nhau tới tận chân núi.", "#LamDong", None),
    ("2027-01-12", "hoi", ["pho-trung-tam-nam-ban-ban-ngay"],
     "Ai còn giữ ảnh Nam Ban 5 năm, 10 năm trước? Phố trung tâm, chợ, con đường quen…\nPanorama muốn làm loạt ảnh "
     "“Nam Ban xưa và nay”. Bạn có ảnh cũ thì nhắn trang, ghi giúp năm chụp và chỗ chụp; khi đăng sẽ ghi tên người "
     "góp ảnh.", "#NamBanXuaVaNay", None),
    ("2027-01-13", "anh", ["quan-ca-phe-trong-nam-ban"],
     "Một góc cà phê trong vườn ở Nam Ban: bình pha thủy tinh, cây xanh quanh bàn, không vội gì cả.", "#CaPhe", None),
    ("2027-01-14", "doi-song", ["tu-banh-croissant-nam-ban"],
     "Ở Nam Ban giờ cũng có tủ bánh croissant như ngoài phố. Vùng quê này đang đổi từng chút một.", "#SongChamLai",
     None),
    ("2027-01-16", "the", "ha-noi",
     "Nam Ban có một gốc Hà Nội: chuyến khảo sát ngày 10/10/1975, rồi năm 1976 các đoàn thanh niên Hà Nội lên mở đất. "
     "Tên khu phố vẫn còn: Ba Đình, Đống Đa, Hoàn Kiếm, Thăng Long, Từ Liêm…", "#HaNoi",
     "50-nam-vung-kinh-te-moi-nam-ban"),
    ("2027-01-17", "video", ["san-vuon-hoa-hong-loi-da-nam-ban", "hoa-vuon-nam-ban-05", "bui-hoa-tim-ven-duong-gia-lam",
                             "hang-hoa-giay-ven-duong-nam-ban", "hoa-sao-nhai-ven-duong-dat-do-nam-ban"],
     "Hoa ở Nam Ban không cần vườn lớn: hoa giấy ven đường, sao nhái bên đường đất đỏ, mấy bồn hoa trước cổng nhà.",
     "#HoaNamBan", None),
    ("2027-01-18", "hoi", ["trang-banh-cuon-cho-gia-lam"],
     "Có khách phương xa lên chơi, món nào ở Nam Ban bạn nhất định dẫn đi ăn?", "#MonNgonNamBan", None),
    ("2027-01-19", "anh", ["canh-ca-phe-qua-xanh-nam-ban"],
     "Trái cà phê còn xanh trên cành. Mùa tới của vườn là mùa hoa: tháng 2 tới tháng 4, rộ nhất tháng 3.", "#CaPhe",
     None),
    ("2027-01-21", "anh", ["hoa-tam-giac-mach-doi-nam-ban-02"],
     "Tam giác mạch trên đồi, thung lũng Nam Ban phía xa.", "#TamGiacMach", None),
    ("2027-01-22", "doi-song", ["ga-tha-vuon-dat-do-nam-ban"],
     "Gà thả vườn bới đất đỏ. Ở Nam Ban, nuôi vài con gà sau nhà vẫn là nếp quen.", "#SongChamLai", None),
    ("2027-01-23", "the", "kiem-dat",
     "Mua đất Nam Ban, kiểm năm thứ trước khi đặt cọc: giấy tờ, thửa đất, thực địa, giá, rồi mới tới cọc và công "
     "chứng.", "#MuaDat", "mua-dat-nam-ban-can-kiem-tra-gi"),
    ("2027-01-24", "video", ["vuon-rau-luong-go-nam-ban", "vuon-rau-nha-vuon-nam-ban", "ga-vuon-san-nam-ban",
                             "cho-thang-long-nam-ban-2"],
     "Từ vườn ra chợ ở Nam Ban: luống rau sau nhà, đàn gà ngoài sân, rồi con phố chợ.", "#SongChamLai", None),
    ("2027-01-26", "hoi", ["bon-hoa-ven-hang-rao-nam-ban"],
     "Từ 1/7/2025, Đông Thanh, Mê Linh, Gia Lâm và thị trấn Nam Ban cũ về chung một xã. Bạn giờ gọi khu mình theo "
     "tên cũ hay tên mới?", "#LamHa", None),
    ("2027-01-27", "anh", ["chua-linh-an-tuong-quan-am-dem"],
     "Tượng Quan Âm chùa Linh Ẩn về đêm.", "#ChuaLinhAn", None),
    ("2027-01-28", "anh", ["ho-thanh-tri-dong-thanh"],
     "Hồ Thanh Trì ở Đông Thanh, nhìn từ trên đồi một chiều trời sắp mưa.", "#DongThanh", None),
    ("2027-01-29", "the", "sap-nhap",
     "Nam Ban có sáp nhập vào Đà Lạt không? Tới nay chưa có văn bản nào xác định chuyện đó. Từ 6/6/2026, quy hoạch "
     "tỉnh điều chỉnh đặt Nam Ban Lâm Hà trong Vùng trung tâm phía Bắc Lâm Đồng.", "#DaLat",
     "nam-ban-co-sap-nhap-da-lat"),
    ("2027-01-31", "anh", ["ca-phe-phoi-gian-nam-ban"],
     "Những giàn phơi cà phê cuối vụ ở Nam Ban.", "#CaPhe", None),
    ("2027-02-01", "hoi", ["mam-com-toi-nam-ban"],
     "Tết ở Nam Ban, mâm cơm nhà bạn có món gì không thể thiếu? Người gốc Hà Nội ở đây còn giữ món nào của quê?",
     "#Tet", None),
    ("2027-02-02", "video", ["flycam-thac-voi-trung-tam-nam-ban", "ho-tron-nam-ban-toan-canh-flycam",
                             "thung-lung-nam-ban-nha-kinh-nhin-tu-tren-cao", "toan-canh-thung-lung-me-linh"],
     "Nam Ban từ trên cao: thác Voi giữa trung tâm, hồ Tròn, thung lũng nhà kính, và Mê Linh xanh tới chân núi.",
     "#Flycam", None),
    ("2027-02-03", "anh", ["tuong-quan-am-chua-linh-an-nguoc-sang"],
     "Tượng Quan Âm chùa Linh Ẩn, nhìn từ dưới tán cây.", "#ChuaLinhAn", None),
    ("2027-02-05", "anh", ["nha-vuon-hoang-hon-nam-ban"],
     "Chiều cuối năm ở một nhà vườn Nam Ban.", "#Tet", None),
    ("2027-02-06", "anh", ["chua-linh-an-chanh-dien-dem"],
     "Chúc mừng năm mới. Chúc mọi người một năm bình an, nhà cửa ấm áp, vườn tược tốt tươi.", "#Tet", None),
    ("2027-02-07", "anh", ["hoa-sao-nhai-doi-nhin-thung-lung-nam-ban"],
     "Đầu năm, thong thả một chút. Sao nhái trên đồi, thung lũng Nam Ban phía xa.", "#Tet", None),
    ("2027-02-08", "hoi", ["khung-cua-nhin-ra-doi-nam-ban"],
     "Hai tháng qua trang kể chuyện Nam Ban mỗi ngày. Bạn muốn đọc tiếp chuyện gì về vùng đất này?", "#NamBan", None),
]

# Thẻ số: (nhãn nhỏ, tựa, các dòng (số to, chữ), dòng nguồn)
CARDS = {
    "o-dau": ("Nam Ban ở đâu", "Ba con số cho lần đầu lên",
              [("25 km", "tới Đà Lạt, chừng 45 phút qua đèo Tà Nung"),
               ("20 km", "tới sân bay Liên Khương, đi 35–45 phút"),
               ("Lâm Đồng", "xã Nam Ban Lâm Hà, phía tây Đà Lạt")], "Khoảng cách tính từ trung tâm Nam Ban"),
    "do-cao": ("Độ cao", "Nam Ban thấp hơn Đà Lạt chừng 500 m",
               [("800–1.000 m", "độ cao của vùng Nam Ban"),
                ("1.500 m", "Đà Lạt, khoảng"),
                ("Bazan", "cùng khí hậu cao nguyên, cùng nền đất đỏ")], "Độ cao một vùng là một dải, ghi theo khoảng"),
    "khi-hau": ("Khí hậu", "Ấm hơn Đà Lạt một chút",
                [("19–21°C", "nhiệt độ trung bình năm ở dải cao của Nam Ban"),
                 ("18°C", "trung bình năm ở Đà Lạt"),
                 ("5–11", "mùa mưa của tỉnh, khoảng tháng 5 tới tháng 11")],
                "Nguồn: Báo cáo ĐMC Quy hoạch tỉnh Lâm Đồng 2021–2030"),
    "xa-moi": ("Từ 1/7/2025", "Xã Nam Ban Lâm Hà",
               [("117 km²", "diện tích khoảng"),
                ("33.000", "người, khoảng"),
                ("4 vùng", "Nam Ban cũ, Đông Thanh, Mê Linh, Gia Lâm")], "Số làm tròn, theo hồ sơ quy hoạch chung xã"),
    "lich-ca-phe": ("Lịch cà phê Nam Ban", "Mùa hoa, mùa hái",
                    [("Tháng 2–4", "mùa hoa, rộ nhất tháng 3"),
                     ("Tháng 10–1", "mùa hái, sang tháng 1 năm sau"),
                     ("11 và 12", "hai tháng hái rộ nhất")], "Mỗi năm xê dịch theo thời tiết"),
    "ha-noi": ("Nam Ban · 50 năm", "Một gốc Hà Nội trên cao nguyên",
               [("10/10/1975", "chuyến khảo sát đầu tiên"),
                ("1976", "đoàn thanh niên Hà Nội lên mở đất"),
                ("Ba Đình…", "Đống Đa, Hoàn Kiếm, Thăng Long, Từ Liêm còn trong tên khu")], "Vùng kinh tế mới Nam Ban"),
    "kiem-dat": ("Mua đất Nam Ban", "Kiểm năm thứ trước khi đặt cọc",
                 [("1", "Giấy tờ: sổ, người bán, thế chấp"),
                  ("2", "Thửa đất: quy hoạch, loại đất, nguồn&nbsp;gốc, tách&nbsp;thửa"),
                  ("3", "Thực địa: ranh, đường vào, nước, mùa&nbsp;mưa"),
                  ("4", "Giá, và những gì đang có trên đất"),
                  ("5", "Rồi mới tới đặt cọc, công chứng")], "Từ 1/7/2025 không còn cấp huyện"),
    "sap-nhap": ("Hỏi nhanh", "Nam Ban có sáp nhập vào Đà Lạt không?",
                 [("Chưa", "chưa có văn bản nào xác định chuyện đó"),
                  ("6/6/2026", "quy hoạch tỉnh điều chỉnh đặt Nam Ban Lâm Hà trong Vùng trung tâm phía Bắc Lâm Đồng")],
                 "Tính tới tháng 12/2026"),
}


# BÀI VUI (Chú duyệt 10/12/2026: "chọn cả 4 phong cách A, B, C, D", thay khoảng 1/3 lịch; tỉ lệ thử 35 % hài đời thường ·
# 30 % ảnh + câu thông minh · 20 % bình chọn · 15 % hài về bất động sản). Ba cấp: đọc xong mỉm cười → muốn gửi bạn → nhớ tới
# Panorama. Hài có quan sát thật, không chọc ai, câu chốt về bất động sản luôn nghiêng về phía cẩn thận. Câu hỏi là hỏi thật,
# KHÔNG bảo người đọc "bình luận A/B" (Meta tính là vote baiting).
# style A: câu ngắn trên nền giấy · B: ảnh thật + một câu · C: chọn A hay B (hai ảnh) · D: người phố – người Nam Ban.
FUN = {
    "2026-12-16": dict(style="A", label="Nam Ban nói nhỏ", nhom="Hài đời thường",
        lines=["Tháng này ở Nam Ban,", "gặp nhau buổi sáng", "không ai hỏi “ăn sáng chưa”.", "<em>Hỏi: “hái xong chưa?”</em>"],
        text="Mùa cà phê thì câu chào cũng đổi theo mùa.\nNhà mình hái xong chưa?", extra="#CaPhe"),
    "2026-12-17": dict(style="A", label="Chuyện đi xem đất", nhom="Hài bất động sản",
        lines=["Đi xem đất có ba lúc.", "Trước khi đi: xem&nbsp;cho&nbsp;biết&nbsp;thôi.", "Đứng trên lô: view&nbsp;này&nbsp;bỏ&nbsp;thì&nbsp;tiếc.",
               "<em>Lúc về: ủa, quên hỏi sổ.</em>"],
        text="Ai từng đi xem đất chắc thấy mình trong này.\nCâu hỏi rẻ nhất khi mua đất là “sổ đâu anh?”. Câu đắt nhất là câu "
             "mình quên hỏi.", extra="#MuaDat"),
    "2026-12-21": dict(style="C", label="Chọn đi", nhom="Bình chọn", q="Sáng sớm ở Nam Ban,<br>bạn chọn cái nào?",
        a=("bien-may-dong-thanh-nam-ban", "Dậy sớm săn mây ở Đông&nbsp;Thanh"),
        b=("quan-ca-phe-trong-nam-ban", "Ngủ thêm, rồi cà phê trong&nbsp;vườn"),
        text="Sáng sớm ở Nam Ban, bạn chọn cái nào: dậy sớm săn mây ở Đông Thanh, hay ngủ thêm chút rồi pha cà phê ngồi "
             "ngoài vườn?", extra="#BienMay"),
    "2026-12-22": dict(style="B", label="Nam Ban nói nhỏ", nhom="Ảnh + câu", photo="doi-ca-phe-suong-nam-ban",
        line="Ở Nam Ban, sương dậy<br><em>còn sớm hơn người.</em>",
        text="Bạn dậy sớm cỡ nào cũng chưa sớm bằng sương trên đồi cà phê Nam Ban.", extra="#CaPhe"),
    "2026-12-30": dict(style="B", label="Nam Ban nói nhỏ", nhom="Hài đời thường", photo="ho-tron-nam-ban-toan-canh-flycam",
        line="Người Nam Ban chỉ&nbsp;đường<br>không nói số&nbsp;nhà.<br><em>Chỉ nói: qua chợ, tới cái hồ tròn, rồi hỏi tiếp.</em>",
        text="Lên Nam Ban mà lạc thì cứ hỏi. Ai cũng chỉ, chỉ là chỉ bằng chợ, bằng hồ, bằng cây xăng, ít ai nói số nhà.\n"
             "Trong ảnh là hồ Tròn, giữa trung tâm Nam Ban.", extra="#HoTron"),
    "2027-01-04": dict(style="D", label="Người phố · người Nam Ban", nhom="Hài đời thường",
        rows=[("Mạng mấy G?", "Nước giếng hay nước máy?"), ("Cuối tuần đi đâu?", "Nắng thế này, phơi cà phê chưa?"),
              ("Đường có xa không?", "Mấy con dốc?"), ("Hoa mua ở đâu?", "Xin cành ở hàng rào nhà bên.")],
        text="Ở phố, câu hỏi là mạng mấy G. Lên đây một thời gian, câu hỏi thành nước giếng hay nước máy.\n"
             "Bạn đang hỏi câu ở cột nào?", extra="#SongChamLai"),
    "2027-01-11": dict(style="B", label="Nam Ban nói nhỏ", nhom="Ảnh + câu", photo="thung-lung-nam-ban-nha-kinh-nhin-tu-tren-cao",
        line="Nhìn từ trên cao mới biết:<br><em>ở Nam Ban, nhà kính cũng có view.</em>",
        text="Thung lũng Nam Ban nhìn từ trên cao: vườn, nhà kính và nhà dân xen nhau tới tận chân núi.", extra="#LamDong"),
    "2027-01-13": dict(style="C", label="Chọn đi", nhom="Bình chọn", q="Một buổi sáng ở Nam Ban,<br>bạn chọn cái nào?",
        a=("deo-ta-nung", "Chạy xe qua đèo Tà&nbsp;Nung"), b=("bua-trua-ngoai-troi-nhin-thung-lung-nam-ban", "Ngồi cà phê ngắm thung&nbsp;lũng"),
        text="Một buổi sáng ở Nam Ban: chạy xe qua đèo Tà Nung, hay ngồi cà phê ngắm thung lũng?", extra="#DeoTaNung"),
    "2027-01-14": dict(style="A", label="Chuyện đi xem đất", nhom="Hài đời thường",
        lines=["Định đi xem một lô đất.", "Về nhà biết thêm năm con đường,", "ba quán cà phê", "<em>và hai chủ đất.</em>"],
        text="Đi xem đất ở Nam Ban hiếm khi chỉ xem đúng một lô. Đi một buổi là thuộc thêm cả một vùng.", extra="#MuaDat"),
    "2027-01-19": dict(style="B", label="Nam Ban nói nhỏ", nhom="Ảnh + câu", photo="canh-ca-phe-qua-xanh-nam-ban",
        line="Trái cà phê không vội.<br><em>Ở lâu với vườn, người cũng bớt vội.</em>",
        text="Từ trái xanh tới lúc chín đỏ mất nhiều tháng. Mùa tới của vườn là mùa hoa cà phê, khoảng tháng 2 tới tháng 4.",
        extra="#CaPhe"),
    "2027-01-21": dict(style="B", label="Nam Ban nói nhỏ", nhom="Ảnh + câu", photo="thung-lung-nam-ban-may-trang-troi-xanh",
        line="Nam Ban cách Đà Lạt chừng 25&nbsp;km mà đi mất 45&nbsp;phút.<br><em>Không phải đường xa, là đèo Tà Nung muốn giữ người ta ngắm thêm.</em>",
        text="Ai đi đèo Tà Nung rồi sẽ hiểu vì sao 25 km mà chẳng ai muốn chạy nhanh.", extra="#DeoTaNung"),
    "2027-01-22": dict(style="B", label="Nam Ban nói nhỏ", nhom="Hài đời thường", photo="ga-tha-vuon-dat-do-nam-ban",
        line="Ở Nam Ban, báo thức không phải điện thoại.<br><em>Là gà nhà bên.</em>",
        text="Mà gà thì không có nút báo lại.", extra="#SongChamLai"),
    "2027-01-26": dict(style="A", label="Nam Ban nói nhỏ", nhom="Hài đời thường",
        lines=["Ở Nam Ban có Ba&nbsp;Đình,", "Hoàn&nbsp;Kiếm, Đống&nbsp;Đa, Thăng&nbsp;Long.", "Người Hà Nội lên chơi",
               "<em>hay phải đọc tên khu&nbsp;phố hai&nbsp;lần.</em>"],
        text="Có lý do cả: năm 1976, các đoàn thanh niên Hà Nội lên đây mở đất, mang theo tên phố quê nhà.", extra="#HaNoi"),
    "2027-01-28": dict(style="C", label="Chọn đi", nhom="Bình chọn", q="Một lô đất ở Nam Ban,<br>bạn chọn bên nào?",
        a=("dat-doi-ven-rung-nam-ban", "View thung lũng, nhưng đường&nbsp;đất"),
        b=("duong-be-tong-moi-giua-doi-nam-ban", "Đường bê tông, nhưng không&nbsp;view"),
        text="Một lô đất ở Nam Ban: view thung lũng mà đường đất, hay đường bê tông mà không có view?\n"
             "Câu này không có đáp án đúng cho mọi người. Bạn sẽ chọn bên nào, vì sao?", extra="#MuaDat"),
    "2027-01-31": dict(style="A", label="Chuyện đi xem đất", nhom="Hài bất động sản",
        lines=["Người mới hỏi:", "bao giờ đất tăng giá?", "Người đi lâu hỏi:",
               "<em>ba năm nữa chưa tăng thì mình có ở&nbsp;được&nbsp;không?</em>"],
        text="Mua đất để ở được, sống được, thì chuyện giá lên chậm hay nhanh bớt đáng lo hơn.", extra="#MuaDat"),
    "2027-02-03": dict(style="B", label="Chuyện đi xem đất", nhom="Ảnh + câu", photo="thua-dat-rao-giu-nam-ban",
        line="Đất có thể rất đẹp.<br><em>Nhưng giấy tờ mới là thứ cần đọc kỹ.</em>",
        text="Ngắm view thì nhanh, đọc giấy tờ thì lâu. Phần lâu mới là phần đáng làm kỹ.", extra="#MuaDat"),
}
PLAN = [(r[0], "vui", r[0], FUN[r[0]]["text"], FUN[r[0]]["extra"], None) if r[0] in FUN else r for r in PLAN]
assert sum(1 for r in PLAN if r[1] == "vui") == len(FUN), "ngày bài vui không khớp lịch"

IMG_DIR = os.path.join(ROOT, "images", "social")
VID_DIR = os.path.join(ROOT, "video", "social")


def tag(day):
    return day.replace("-", "")


def message(text, extra):
    return text + "\n\n" + TAGS + (" " + extra if extra else "")


def entries():
    out = []
    for day, kind, src, text, extra, home in PLAN:
        e = {"date": day, "camp": True, "kind": kind, "key": "camp#%s" % day, "full": False,
             "priority": 3, "message": message(text, extra), "threads": text}
        if kind == "the":
            e["image"] = "/images/social/%s-the-%s.jpg" % (tag(day), src)
        elif kind == "vui":
            e["image"] = "/images/social/%s-vui.jpg" % tag(day)
            e["style"] = FUN[day]["style"]
        elif kind == "video":
            e["image"] = "/images/social/%s-%s.jpg" % (tag(day), src[0])
            e["video"] = "/video/social/%s.mp4" % tag(day)
        else:
            e["image"] = "/images/social/%s-%s.jpg" % (tag(day), src[0])
        if home:
            e["comment"] = "Đọc thêm: %s/%s" % (SITE, home)
            assert os.path.exists(os.path.join(ROOT, home + ".html")), home
        out.append(e)
    return out


# ---------------------------------------------------------------- tài sản

def _pil():
    try:
        from PIL import Image  # noqa
        return Image
    except Exception:
        sys.exit("Cần Pillow (pip install pillow).")


def social_jpg(src, dst):
    """Ảnh cho Facebook/Instagram/Threads: JPEG (Instagram không nhận webp), tỉ lệ trong khoảng 4:5 – 1.91:1,
    cạnh dài 1440 px, không metadata."""
    Image = _pil()
    im = Image.open(os.path.join(ROOT, "images", src + ".webp")).convert("RGB")
    w, h = im.size
    r = w / h
    if r < 0.8:
        nh = int(w / 0.8)
        top = (h - nh) // 2
        im = im.crop((0, top, w, top + nh))
    elif r > 1.91:
        nw = int(h * 1.91)
        left = (w - nw) // 2
        im = im.crop((left, 0, left + nw, h))
    im.thumbnail((1440, 1440), Image.LANCZOS)
    im.save(dst, "JPEG", quality=86, optimize=True, progressive=True)


def make_video(srcs, dst, cover):
    """Video dọc 1080×1920, mỗi ảnh 3,2 giây, đẩy nhẹ (zoom chậm), chuyển cảnh mờ dần; có rãnh tiếng câm
    (Instagram Reels đòi rãnh âm thanh)."""
    tmp = dst + ".parts"
    os.makedirs(tmp, exist_ok=True)
    Image = _pil()
    frames = []
    for i, s in enumerate(srcs):
        im = Image.open(os.path.join(ROOT, "images", s + ".webp")).convert("RGB")
        w, h = im.size
        # phủ kín khung dọc 9:16 (cắt giữa), dư 12 % để còn chỗ đẩy
        tw, th = 1210, 2150
        sc = max(tw / w, th / h)
        im = im.resize((int(w * sc) + 1, int(h * sc) + 1), Image.LANCZOS)
        l, t = (im.width - tw) // 2, (im.height - th) // 2
        im = im.crop((l, t, l + tw, t + th))
        p = os.path.join(tmp, "%02d.jpg" % i)
        im.save(p, quality=92)
        frames.append(p)
        if i == 0:
            c = im.resize((1080, 1920), Image.LANCZOS)
            c.save(cover, "JPEG", quality=86, optimize=True, progressive=True)
    dur, fade, fps = 3.2, 0.6, 30
    n = int(dur * fps)
    parts = []
    for i, p in enumerate(frames):
        out = os.path.join(tmp, "%02d.mp4" % i)
        zin = i % 2 == 0
        z = "min(1+0.10*on/%d,1.10)" % n if zin else "max(1.10-0.10*on/%d,1.0)" % n
        vf = ("zoompan=z='%s':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=%d:s=1080x1920:fps=%d,format=yuv420p"
              % (z, n, fps))
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-loop", "1", "-i", p, "-vf", vf, "-frames:v", str(n),
                        "-c:v", "libx264", "-preset", "medium", "-crf", "21", "-r", str(fps), out], check=True)
        parts.append(out)
    # nối có mờ dần
    inputs = []
    for p in parts:
        inputs += ["-i", p]
    fc, last, off = "", "[0:v]", 0.0
    for i in range(1, len(parts)):
        off += dur - fade
        lab = "[v%d]" % i
        fc += "%s[%d:v]xfade=transition=fade:duration=%s:offset=%.2f%s;" % (last, i, fade, off, lab)
        last = lab
    total = dur * len(parts) - fade * (len(parts) - 1)
    cmd = ["ffmpeg", "-y", "-loglevel", "error"] + inputs + [
        "-f", "lavfi", "-t", "%.2f" % total, "-i", "anullsrc=channel_layout=stereo:sample_rate=44100",
        "-filter_complex", fc.rstrip(";"), "-map", last, "-map", "%d:a" % len(parts),
        "-c:v", "libx264", "-preset", "medium", "-crf", "23", "-pix_fmt", "yuv420p", "-r", str(fps),
        "-c:a", "aac", "-b:a", "64k", "-shortest", "-movflags", "+faststart", dst]
    if len(parts) == 1:
        cmd = ["ffmpeg", "-y", "-loglevel", "error", "-i", parts[0], "-f", "lavfi", "-t", "%.2f" % total, "-i",
               "anullsrc=channel_layout=stereo:sample_rate=44100", "-c:v", "copy", "-c:a", "aac", "-shortest",
               "-movflags", "+faststart", dst]
    subprocess.run(cmd, check=True)
    for f in os.listdir(tmp):
        os.remove(os.path.join(tmp, f))
    os.rmdir(tmp)


def card_html(key):
    kick, title, rows, foot = CARDS[key]
    rws = "".join('<div class="r"><b>%s</b><span>%s</span></div>' % (a, b) for a, b in rows)
    return """<!doctype html><html lang="vi"><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,300;0,9..144,400;1,9..144,300&family=Be+Vietnam+Pro:wght@400;500&display=block" rel="stylesheet">
<style>
:root{--ink:#1a1815;--paper:#f1ece2;--forest:#2f4034;--clay:#9a5b37;--muted:#6e6759;--line:#d8cfbd}
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1350px;background:var(--paper);color:var(--ink);font-family:'Be Vietnam Pro',sans-serif}
body{padding:110px 96px 84px;display:flex;flex-direction:column}
.k{font-size:24px;letter-spacing:.3em;text-transform:uppercase;color:var(--clay);font-weight:500}
h1{font-family:'Fraunces',serif;font-weight:300;font-size:calc(100px*var(--s));line-height:1.05;letter-spacing:-.015em;margin-top:28px;text-wrap:balance}
.rows{margin-top:calc(70px*var(--s));border-top:1.5px solid var(--ink)}
.r{display:grid;grid-template-columns:1fr;row-gap:10px;padding:calc(38px*var(--s)) 0;border-bottom:1px solid var(--line)}
.r b{font-family:'Fraunces',serif;font-weight:400;font-size:calc(92px*var(--s));line-height:1;color:var(--forest);white-space:nowrap}
.r span{font-size:calc(36px*var(--s));line-height:1.35;color:var(--ink);text-wrap:pretty}
.list .r{grid-template-columns:64px 1fr;align-items:baseline;column-gap:20px;padding:28px 0}
.list .r b{font-size:66px}.list .r span{font-size:40px;line-height:1.3}
.f{margin-top:auto;display:flex;justify-content:space-between;align-items:flex-end;gap:24px}
.f .s{font-size:24px;color:var(--muted);line-height:1.4;max-width:620px}
.f .b{font-family:'Fraunces',serif;font-size:30px;letter-spacing:.06em;white-space:nowrap}
</style></head><body style="--s:1" class="%s">
<div class="k">%s</div><h1>%s</h1><div class="rows">%s</div>
<div class="f"><div class="s">%s</div><div class="b">Nam Ban Panorama</div></div>
</body></html>""" % ("list" if len(rows) > 3 else "", kick, title, rws, foot)


def fun_html(day):
    f = FUN[day]
    img = lambda n: "file://" + os.path.join(ROOT, "images", n + ".webp")
    head = """<!doctype html><html lang="vi"><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,300;0,9..144,400;1,9..144,300&family=Be+Vietnam+Pro:wght@400;500;600&display=block" rel="stylesheet">
<style>*{margin:0;padding:0;box-sizing:border-box}html,body{width:1080px;height:1350px;overflow:hidden;font-family:'Be Vietnam Pro',sans-serif;color:#1a1815}
.lab{font-size:24px;letter-spacing:.28em;text-transform:uppercase;color:#9a5b37;font-weight:500}
.brand{font-family:Fraunces,serif;font-size:28px;letter-spacing:.06em;white-space:nowrap}
em{font-style:italic;color:#2f4034}p{text-wrap:balance}
</style></head>"""
    if f["style"] == "A":
        ls = "".join("<p>%s</p>" % x for x in f["lines"])
        body = ("""<body style="background:#f1ece2;padding:110px 100px 90px;display:flex;flex-direction:column">
<div class="lab">%s</div><div style="margin:auto 0;font-family:Fraunces,serif;font-weight:300;font-size:70px;line-height:1.2;letter-spacing:-.01em">%s</div>
<div style="display:flex;justify-content:space-between;align-items:flex-end;border-top:1.5px solid #1a1815;padding-top:26px">
<span style="font-size:24px;color:#6e6759">Hiểu vùng đất trước khi hiểu giá đất</span><span class="brand">Nam Ban Panorama</span></div></body>"""
                % (f["label"], ls))
    elif f["style"] == "B":
        body = ("""<body style="background:#faf6ee;display:flex;flex-direction:column">
<div style="height:820px;background:url(%s) center/cover"></div>
<div style="flex:1;padding:54px 80px 56px;display:flex;flex-direction:column">
<p style="font-family:Fraunces,serif;font-weight:300;font-size:50px;line-height:1.22">%s</p>
<div style="margin-top:auto;display:flex;justify-content:space-between"><span class="lab" style="font-size:20px">%s</span>
<span class="brand" style="font-size:24px">Nam Ban Panorama</span></div></div></body>""" % (img(f["photo"]), f["line"], f["label"]))
    elif f["style"] == "C":
        opt = lambda k, o: ("""<div style="display:flex;flex-direction:column;min-width:0"><div style="flex:1;border-radius:14px;
background:url(%s) center/cover"></div><div style="font-size:34px;line-height:1.3;margin-top:20px"><b style="font-family:Fraunces,serif;
font-weight:400;font-size:52px;color:#e0a07a;margin-right:12px">%s</b>%s</div></div>""" % (img(o[0]), k, o[1]))
        body = ("""<body style="background:#1e2a20;color:#f1ece2;padding:80px 64px 64px;display:flex;flex-direction:column">
<div class="lab" style="color:#e0a07a">%s</div>
<p style="font-family:Fraunces,serif;font-weight:300;font-size:64px;line-height:1.1;margin-top:20px">%s</p>
<div style="display:grid;grid-template-columns:1fr 1fr;gap:20px;margin-top:48px;flex:1">%s%s</div>
<div style="display:flex;justify-content:flex-end;margin-top:36px"><span class="brand" style="font-size:24px">Nam Ban Panorama</span></div></body>"""
                % (f["label"], f["q"], opt("A", f["a"]), opt("B", f["b"])))
    else:
        cell = ("padding:44px %s 44px %s;border-bottom:1px solid #d8cfbd;font-family:Fraunces,serif;font-size:54px;line-height:1.15")
        rows = "".join("""<div style="%s;font-weight:300">%s</div><div style="%s;font-weight:400;color:#2f4034;border-left:1px solid #d8cfbd">%s</div>"""
                       % (cell % ("30px", "0"), a, cell % ("0", "30px"), b) for a, b in f["rows"])
        body = ("""<body style="background:#f1ece2;padding:100px 80px 80px;display:flex;flex-direction:column">
<div class="lab">%s</div><div style="display:grid;grid-template-columns:1fr 1fr;margin-top:56px;border-top:1.5px solid #1a1815">
<div style="padding:26px 30px 0 0;font-size:26px;color:#6e6759;letter-spacing:.12em;text-transform:uppercase">Người phố hỏi</div>
<div style="padding:26px 0 0 30px;font-size:26px;color:#2f4034;letter-spacing:.12em;text-transform:uppercase;border-left:1px solid #d8cfbd">Người Nam Ban hỏi</div>
%s</div><div style="margin-top:auto;display:flex;justify-content:flex-end"><span class="brand">Nam Ban Panorama</span></div></body>"""
                % (f["label"], rows))
    return head + body + "</html>"


def render_cards(todo):
    """Vẽ thẻ số bằng Chromium (Playwright). Font Google tải qua Node; máy không ra mạng được thì đặt biến
    FONT_ROUTE trỏ tới một module route font cục bộ (xem tools/brief-zalo)."""
    import tempfile
    d = tempfile.mkdtemp()
    jobs = []
    for key, dst in todo:
        h = os.path.join(d, key.replace(":", "-") + ".html")
        with open(h, "w", encoding="utf-8") as fh:
            fh.write(fun_html(key[4:]) if key.startswith("vui:") else card_html(key))
        jobs.append([h, dst])
    js = os.path.join(d, "r.js")
    with open(js, "w") as fh:
        fh.write("""const {chromium}=require('playwright');const jobs=%s;const fr=process.env.FONT_ROUTE?require(process.env.FONT_ROUTE):null;
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});if(fr)await fr(p);
for(const [h,o] of jobs){await p.goto('file://'+h,{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);
const ok=await p.evaluate(()=>document.fonts.check('30px Fraunces'));if(!ok){console.error('THIẾU FONT',h);process.exit(2)}
const of=await p.evaluate(()=>document.body.scrollHeight>1350);if(of){console.error('TRÀN',h);process.exit(3)}
await p.waitForTimeout(200);await p.screenshot({path:o+'.png'});}
await b.close();})();""" % json.dumps(jobs))
    env = dict(os.environ)
    env.setdefault("NODE_PATH", subprocess.run(["npm", "root", "-g"], capture_output=True, text=True).stdout.strip())
    subprocess.run(["node", js], check=True, env=env)
    Image = _pil()
    for _, dst in todo:
        Image.open(dst + ".png").convert("RGB").save(dst, "JPEG", quality=90, optimize=True, progressive=True)
        os.remove(dst + ".png")


def assets(force=False):
    os.makedirs(IMG_DIR, exist_ok=True)
    os.makedirs(VID_DIR, exist_ok=True)
    cards = []
    for day, kind, src, text, extra, home in PLAN:
        if kind == "the":
            dst = os.path.join(IMG_DIR, "%s-the-%s.jpg" % (tag(day), src))
            if force or not os.path.exists(dst):
                cards.append((src, dst))
        elif kind == "vui":
            dst = os.path.join(IMG_DIR, "%s-vui.jpg" % tag(day))
            if force or not os.path.exists(dst):
                cards.append(("vui:" + day, dst))
        elif kind == "video":
            dst = os.path.join(VID_DIR, "%s.mp4" % tag(day))
            cov = os.path.join(IMG_DIR, "%s-%s.jpg" % (tag(day), src[0]))
            if force or not os.path.exists(dst):
                print("video", day, len(src), "ảnh")
                make_video(src, dst, cov)
        else:
            dst = os.path.join(IMG_DIR, "%s-%s.jpg" % (tag(day), src[0]))
            if force or not os.path.exists(dst):
                social_jpg(src[0], dst)
    if cards:
        print("thẻ số:", len(cards))
        render_cards(cards)


def queue():
    path = os.path.join(ROOT, "data", "fb-queue.json")
    with open(path, encoding="utf-8") as fh:
        q = json.load(fh)
    old = {p.get("key"): p for p in q if p.get("camp")}
    keep = [p for p in q if not p.get("camp")]
    for e in entries():
        p = old.get(e["key"])
        if p and any(p.get(f) for f in ("posted", "posted_ig", "posted_threads")):
            keep.append(p)          # đã lên ít nhất một kênh → không đổi chữ nữa
            continue
        for f in ("image", "video"):
            assert os.path.exists(os.path.join(ROOT, e.get(f, "/x").lstrip("/"))) or f not in e, e.get(f)
        keep.append(e)
    with open(path, "w", encoding="utf-8") as fh:
        json.dump(keep, fh, ensure_ascii=False, indent=2)
        fh.write("\n")
    print("hàng đợi: %d mục chiến dịch" % sum(1 for p in keep if p.get("camp")))


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else ""
    if cmd == "assets":
        assets(force="--force" in sys.argv)
    elif cmd == "queue":
        queue()
    else:
        print(__doc__)
