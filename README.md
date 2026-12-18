# Phương pháp nghiên cứu khoa học trong CNTT

Tài liệu học phần tại Trường Đại học Sài Gòn. Nhóm phân tích một bài báo về phát hiện xâm nhập mạng ở giữa kỳ và đề xuất nghiên cứu ảnh hưởng của trọng số lớp ở cuối kỳ.

## Báo cáo của nhóm

| Phiên bản | Báo cáo | Nguồn LaTeX | Tài liệu đi kèm |
| --- | --- | --- | --- |
| Giữa kỳ | [PDF](GK/PPNC-GK-Final.pdf) | [Bản có bìa và mục lục](GK/Bao_cao_giua_ky_RF_SHAP_UNSW-NB15_co_bia_muc_luc.tex) | [Ghi chú và giải thích các hình](GK/README.md) |
| Cuối kỳ có Excel | [PDF](CK/Ban_co_Excel/PPNCKH_3124410287_3124410241_3124410249_3124410234.pdf) | [main.tex](CK/Ban_co_Excel/main.tex) | [Bảng dự toán Excel](CK/Ban_co_Excel/outputs/ck_20261202/Chi_phi_de_tai.xlsx) |
| Cuối kỳ không Excel | [PDF](CK/Ban_khong_Excel/PPNCKH_3124410287_3124410241_3124410249_3124410234.pdf) | [main.tex](CK/Ban_khong_Excel/main.tex) | Bảng chi phí chi tiết nằm ở mục 15.2 |

Hai bản cuối kỳ cùng đề xuất so sánh ba cách đặt trọng số lớp cho Random Forest trên UNSW-NB15 và dùng SHAP để giải thích dự đoán. Kinh phí là dự toán giả định cho bài tập. Các thí nghiệm trong đề cương là kế hoạch nghiên cứu.

## Nguồn và cách sử dụng

- Xem [bài báo giữa kỳ](GK/ChuDeLuaChon.pdf) và [hai nguồn nghiên cứu cuối kỳ](CK/Nguon_bai_bao.md).
- Các tài liệu có chữ `mau` trong tên ở thư mục `CK` là bài tham khảo của nhóm khác.
- Để biên dịch bản cuối kỳ, mở thư mục của phiên bản đã chọn, giữ nguyên `images/logoITSGU.png` và chạy `xelatex main.tex` ít nhất hai lần để cập nhật mục lục và tham chiếu.
- Các tập lệnh trong `CK/.authoring` ghi lại quá trình soạn thảo. Một số tập lệnh dùng cho bố cục cũ và có thể ghi đè nội dung khi chạy lại.

Kho chứa thông tin liên hệ và mã số sinh viên. Chỉ chia sẻ tài liệu trong phạm vi nhóm và học phần.
