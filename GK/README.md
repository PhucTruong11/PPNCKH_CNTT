# Ghi chú nhanh cho nhóm về báo cáo giữa kỳ

Tài liệu này giúp cả nhóm hiểu bài báo, giải thích ba hình và rà bài trước khi nộp.
Nội dung chính thức nằm trong [báo cáo LaTeX](Bao_cao_giua_ky_RF_SHAP_UNSW-NB15_da_sua.tex).
Đối chiếu với [đề giữa kỳ](../BT_Giữa%20kì.docx.pdf) và [bài báo gốc](ChuDeLuaChon.pdf).

## 1. Hiểu bài báo trong một phút

- Tác giả: Niharika Agrawal và Sheila Mahapatra, công bố năm 2026.
- DOI đúng: [10.1016/j.procs.2026.06.255](https://doi.org/10.1016/j.procs.2026.06.255).
- Bài toán: phát hiện xâm nhập từ các luồng lưu lượng mạng.
- Dữ liệu: UNSW-NB15, gồm lưu lượng bình thường và chín loại tấn công.
- Mô hình dự đoán: Random Forest, tức nhiều cây quyết định kết hợp lại.
- Công cụ giải thích: SHAP, cho biết đặc trưng nào đẩy đầu ra lên hoặc xuống.
- Tác giả báo cáo accuracy khoảng 88% và đưa nhiều hình SHAP.
- Bài vừa nói về hai lớp Normal/Attack, vừa báo cáo kết quả theo mười lớp.
- Nhóm **không** huấn luyện lại Random Forest và **không** chạy lại SHAP.
- Nhóm đọc, vẽ lại hai hình, tạo một hình mới rồi đánh giá bài báo.

## 2. Mười ý phân tích nội dung cần nắm

### Bối cảnh và vấn đề nghiên cứu

- Mạng IoT và hệ thống năng lượng thông minh kết nối nhiều thiết bị nên dễ bị tấn công.
- IDS dựa trên luật/chữ ký khó theo kịp mẫu tấn công mới; mô hình học sâu thường khó giải thích.

### Khoảng trống nghiên cứu

- Tác giả cho rằng cần IDS vừa dự đoán tốt, vừa giải thích được từng quyết định.

### Mục tiêu nghiên cứu

- Kết hợp Random Forest với SHAP trên UNSW-NB15.
- Vừa phân loại lưu lượng, vừa giải thích ảnh hưởng của từng đặc trưng.

### Câu hỏi hoặc giả thuyết

- Bài báo không ghi câu hỏi hoặc giả thuyết nghiên cứu thành một câu riêng.
- Câu hỏi nhóm tự diễn đạt: kết hợp RFA và SHAP có giữ hiệu năng cạnh tranh mà vẫn dễ giải thích không?

### Đối tượng nghiên cứu

- Đơn vị quan sát là một luồng lưu lượng mạng (*network flow*).
- Kết quả đánh giá có mười nhãn số, tương ứng Normal và chín nhóm tấn công theo suy luận hợp lý.
- Bài báo chưa công bố rõ bảng ánh xạ từ nhãn số 0–9 sang tên lớp.

### Dữ liệu hoặc tập dữ liệu

- UNSW-NB15 là bộ dữ liệu mạng công khai do nhóm của Nour Moustafa tạo.
- Trang UNSW ghi tập huấn luyện 175.341 mẫu và tập kiểm tra chuẩn 82.332 mẫu.
- Bài báo đang phân tích có báo cáo phân loại trên 35.069 mẫu.
- Con số 35.069 gần 20% của 175.341, nhưng nhóm **không thể khẳng định** tác giả chia tập thế nào.
- UNSW mô tả 49 đặc trưng tính cả nhãn lớp.

### Biến số và đặc trưng quan trọng

- `sbytes`: số byte từ phía nguồn; `rate`: tốc độ lưu lượng.
- `sttl`, `dttl`: giá trị TTL phía nguồn và đích.
- `ct_state_ttl`: đặc trưng đếm trạng thái/TTL; các biến khác có `dur`, `sload`, `tcprtt`.
- Tác giả nhấn mạnh `sbytes`, `rate`, `ct_state_ttl` trong phần diễn giải.
- `id`, `label`, `attack_cat` xuất hiện trong một số hình; cần kiểm tra vì có thể là định danh hoặc nhãn.

### Phương pháp và quy trình

- Bài mô tả tiền xử lý dữ liệu rồi huấn luyện Random Forest.
- Random Forest kết hợp đầu ra của nhiều cây để dự đoán lớp.
- SHAP giải thích một đầu ra bằng giá trị nền cộng đóng góp của từng đặc trưng.
- Tác giả dùng Bee Swarm, Waterfall, Decision, Force và các hình khác để trình bày.
- Bài thiếu chi tiết về siêu tham số, chia tập và mã nguồn để nhóm tái lập toàn bộ thí nghiệm.

### Chỉ số đánh giá

- Accuracy: tỷ lệ dự đoán đúng trên tổng số mẫu.
- Precision: trong các mẫu bị dự đoán là một lớp, bao nhiêu mẫu đúng.
- Recall: trong các mẫu thực sự thuộc lớp đó, bao nhiêu mẫu được tìm ra.
- F1-score: trung bình điều hòa của precision và recall.
- Macro-F1: trung bình các lớp với trọng số bằng nhau; weighted-F1: cân theo số mẫu mỗi lớp.
- Ma trận nhầm lẫn cho thấy lớp thật bị nhầm sang lớp dự đoán nào.

### Những kết quả chính

- Tóm tắt bài ghi accuracy 88%, precision 0,86, recall 0,84, F1 0,85.
- Fig. 2 lại ghi precision/recall 0,88 và F1 0,87; hai bộ số chưa được giải thích rõ.
- Fig. 3 cho weighted-F1 0,87 nhưng macro-F1 chỉ 0,66.
- Nhiều lớp đạt F1 cao, song các nhãn 0–2 có F1 lần lượt 0,35; 0,26; 0,30.
- Vì vậy không nên chỉ nói “mô hình đạt 88%” rồi kết luận mọi loại tấn công đều được phát hiện tốt.

## 3. Nhóm đã làm gì trong báo cáo?

- Tóm tắt câu hỏi, dữ liệu, phương pháp và kết quả của bài báo.
- Vẽ lại Fig. 1 thành Hình 1: sơ đồ quy trình RFA + SHAP.
- Vẽ lại Fig. 6 thành Hình 2: SHAP waterfall của một mẫu.
- Tạo Hình 3 mới: đặt F1 từng nhãn cạnh số mẫu của nhãn đó.
- Đọc lại Fig. 3 để lập bảng precision, recall, F1 và support ngay dưới Hình 3.
- Đối chiếu các con số và phê bình những điểm chưa nhất quán của bài báo.
- Đề xuất cách làm thực nghiệm chặt chẽ hơn, nhưng **chưa chạy** các thí nghiệm đề xuất.
- [`fig1.drawio.png`](fig1.drawio.png) và [`fig6 (1).py`](<fig6 (1).py>) là bản dựng trước của nhóm.
- Hai tệp cũ không phải mã xuất chính xác các hình đang hiển thị trong báo cáo LaTeX.

## 4. Hai hình được vẽ lại

### Hình 1: sơ đồ quy trình

1. **Hình gốc:** Fig. 1, mục 4, trang 1803 của bài báo.
2. **Mục đích:** cho thấy đường đi từ dữ liệu tới dự đoán và diễn giải.
3. **Thông tin:** UNSW-NB15 → tiền xử lý → Random Forest → SHAP → các hình giải thích → kết quả.
4. **Cách vẽ lại:** nhóm dựng hộp, nhánh và mũi tên bằng TikZ trong LaTeX; hình không có dữ liệu số.
5. **Ý nghĩa:** Random Forest tạo dự đoán; SHAP được áp dụng sau đó để diễn giải.
6. **Kết luận:** SHAP không thay thế bước huấn luyện Random Forest.
7. **Giống/khác:** giữ các bước chính, đổi màu/bố cục và dịch nhãn sang tiếng Việt.

### Hình 2: SHAP waterfall

1. **Hình gốc:** Fig. 6, mục 5.2, trang 1805 của bài báo.
2. **Mục đích:** giải thích một đầu ra dự đoán bằng giá trị nền và đóng góp của từng biến.
3. **Thông tin:** giá trị nền 0,397; các đóng góp dương/âm; đầu ra tác giả ghi khoảng 0,81.
4. **Cách vẽ lại:** đọc các số trên hình gốc, làm tròn rồi dựng thanh cộng dồn bằng pgfplots.
5. **Ý nghĩa:** `id` góp +0,20, lớn nhất trong các biến được hiển thị; điều này đáng kiểm tra.
6. **Kết luận:** waterfall giải thích một trường hợp, không chứng minh độ tốt của toàn mô hình.
7. **Giống/khác:** giữ dấu và độ lớn đọc được; kiểu hình khác, tổng số làm tròn là 0,807 ≈ 0,81.

### Giới hạn phải nói rõ cho hai hình

- Hình 2 dùng số **ước lượng từ hình**, không dùng SHAP tính lại từ dữ liệu gốc.
- Bài báo đánh giá mười lớp nên chưa rõ đầu ra 0,81 ở Fig. 6 thuộc lớp nào.
- Đề cho phép trích xuất/ước lượng dữ liệu từ hình nếu nêu rõ cách làm và giới hạn.

## 5. Hình mới do nhóm đề xuất

- **Lý do:** accuracy 88% che khuất khác biệt lớn giữa các lớp.
- **Dữ liệu:** F1, recall và support của mười nhãn 0–9 trong Fig. 3 bài gốc.
- **Cách xây dựng:** trục ngang là support theo thang log, trục dọc là F1; màu tách hai mức recall.
- **Đường tham chiếu:** macro-F1 = 0,66 và weighted-F1 = 0,87.
- **Giá trị thông tin:** nhìn ngay lớp nhiều mẫu có F1 cao và lớp có F1/recall thấp.
- **Bổ sung so với bài gốc:** đặt hiệu năng từng lớp cạnh kích thước lớp trong cùng một hình.
- **Giới hạn:** tên lớp L0–L9 giữ đúng nhãn số vì thiếu bảng ánh xạ chính thức.
- **Không suy diễn:** hình không chứng minh support gây ra F1 cao hay thấp.

## 6. Đánh giá và phản biện của nhóm

### Điểm mạnh

- Chủ đề IDS có tính ứng dụng; UNSW-NB15 là bộ dữ liệu công khai để đối chiếu.
- Ghép Random Forest với SHAP giúp trình bày cả dự đoán lẫn lý do của một dự đoán.
- Nhiều hình giải thích giúp người đọc xem tác động của đặc trưng ở mức tổng quát và từng mẫu.

### Điểm yếu và câu hỏi cần đặt ra

- Số precision, recall, F1 ở tóm tắt khác Fig. 2 và Fig. 3; bài chưa giải thích cách tính.
- Lời văn nói phân loại nhị phân trong khi báo cáo phân loại và ma trận nhầm lẫn có mười lớp.
- Fig. 5 có `label`, Fig. 6 có `id`, Fig. 12 đặt `attack_cat` ở đầu bảng tầm quan trọng.
- Đây là **dấu hiệu** cần kiểm tra rò rỉ nhãn; chưa đủ mã nguồn để kết luận chắc chắn đã rò rỉ.
- Công thức độ tạp Gini trong bài thiếu `1 −` trước tổng bình phương xác suất.
- Fig. 7 và phần mô tả của tác giả không nói cùng một loại biểu đồ.
- Đầu ra 0,85 và 0,08 của Fig. 10–11 chỉ cộng thành 0,93 nếu hiểu là hai lớp của một mô hình nhị phân.
- Bài chưa nêu rõ vì sao báo cáo phân loại có 35.069 mẫu thay vì tập kiểm tra chuẩn 82.332 mẫu.
- Chưa có đo thời gian để chứng minh “nhẹ”, “chỉ cần CPU” hoặc “thời gian thực”.
- Macro-F1 0,66 và recall thấp ở một số nhãn không nên bị che bởi accuracy chung 88%.

### Nhóm đề xuất cải tiến

- Công bố mã, cách chia dữ liệu, ánh xạ nhãn và danh sách biến đầu vào.
- Kiểm tra rồi loại `id`, `label`, `attack_cat` khỏi đầu vào nếu chúng được dùng để huấn luyện.
- Đánh giá trên tập kiểm tra chuẩn; báo cáo recall/F1 theo lớp và ma trận nhầm lẫn chuẩn hóa.
- So sánh trên cùng điều kiện với mô hình khác và đo thời gian huấn luyện/suy luận.
- Thử xử lý mất cân bằng **chỉ trong tập huấn luyện**, sau đó đánh giá lại các lớp khó.

## 7. Yêu cầu học thuật và cách tự kiểm tra

- Không chép nguyên văn đoạn văn từ bài báo hoặc báo cáo của nhóm khác.
- Diễn đạt lại bằng lời nhóm và trích dẫn khi dùng ý, số liệu hoặc kết luận của nguồn.
- Mọi hình vẽ lại phải ghi rõ Fig. gốc, trang bài báo và nguồn dưới chú thích.
- Hình mới cần ghi rõ số liệu lấy từ Fig. 3 của bài gốc.
- Phân biệt “tác giả báo cáo” với “nhóm nhận xét/suy luận/đề xuất”.
- Không nói nhóm đã huấn luyện mô hình hoặc chạy SHAP nếu chỉ dựng lại hình từ số công bố.
- Nếu dùng AI để hỗ trợ tìm nguồn, viết, lập trình hoặc trình bày, nhóm tự kiểm lại thông tin.
- Mỗi thành viên cần giải thích được Random Forest, SHAP, ba hình và mã vẽ khi giảng viên hỏi.
- Đề có **bảy** ý cho mỗi hình vẽ lại; ý thứ bảy là nêu điểm giống và khác hình gốc.

## 8. Việc cần làm trước khi nộp

- Điền tên nhóm, tên thành viên và MSSV vào đầu báo cáo LaTeX.
- Xem PDF sau biên dịch để kiểm tra dấu tiếng Việt, bảng, chú thích và ngắt trang.
- Kiểm tra cả ba hình hiển thị đủ nhãn và không bị cắt.
- Kiểm tra DOI đúng là `10.1016/j.procs.2026.06.255`.
- Nếu giảng viên cần minh chứng trực quan về Scopus, chụp trang nguồn Scopus và ghi ngày tra cứu.
- Cả nhóm thống nhất gọi Hình 3 là **hình minh họa mới**, không gọi là “mô hình mới”.
- Cả nhóm thống nhất rằng 35.069 là support trong bài báo, chưa rõ quy trình chia tập.
- Khi nói “Normal là lớp 6”, phải thêm đây chỉ là suy luận chưa xác nhận; tốt nhất dùng L0–L9.
- Khi nộp PDF, vẫn giữ tệp `.tex` để mở mã hình nếu giảng viên yêu cầu giải thích.

## 9. Ba câu trả lời ngắn khi thuyết trình

**Bài báo làm gì?** Dùng Random Forest phát hiện xâm nhập trên UNSW-NB15 và dùng SHAP giải thích dự đoán.

**Nhóm làm gì?** Phân tích bài báo, vẽ lại hai hình, tạo hình so sánh F1 với support và phản biện phương pháp/kết quả.

**Nhóm có chạy lại mô hình không?** Không; nhóm dùng số công bố trong bài và nói rõ giới hạn của cách tái cấu trúc hình.
