from pathlib import Path
import re

root = Path(__file__).resolve().parents[2]
opening = r"""\begin{center}
{\fontsize{14}{18}\selectfont\bfseries THUYẾT MINH ĐỀ TÀI NGHIÊN CỨU KHOA HỌC}\\
{\fontsize{14}{18}\selectfont\bfseries CẤP TRƯỜNG CỦA SINH VIÊN}
\end{center}
\vspace{4mm}

\section{Tên đề tài}\label{form:topic}
\topic.

\section{Lĩnh vực nghiên cứu}
Lĩnh vực nghiên cứu được xác định là \textbf{Khoa học Kỹ thuật và Công nghệ}, thuộc ngành Công nghệ thông tin, hướng an toàn thông tin, học máy và trí tuệ nhân tạo giải thích được.

\noindent
\begin{tabularx}{\textwidth}{@{}X X@{}}
\formbox{0}\ Khoa học Tự nhiên & \formbox{1}\ \textbf{Khoa học Kỹ thuật và Công nghệ}\\[2mm]
\formbox{0}\ Khoa học Y, dược & \formbox{0}\ Khoa học Nông nghiệp\\[2mm]
\formbox{0}\ Khoa học Xã hội & \formbox{0}\ Khoa học Nhân văn
\end{tabularx}

\noindent Loại đề tài: \formbox{0}\ A1\qquad \formbox{0}\ B1\qquad \formbox{0}\ B2\qquad \formbox{0}\ C.

\noindent{\small\itshape Phân loại đề tài được xác định theo kết quả xét duyệt của Trường.}

\section{Thời gian thực hiện}
Dự kiến 03 tháng (12 tuần), kể từ ngày bắt đầu theo lịch được duyệt.

\section{Chủ nhiệm đề tài}
\noindent\textbf{Họ và tên:} Trương Trọng Phúc.\\
\textbf{Chương trình đào tạo:} Công nghệ thông tin.\\
\textbf{MSSV:} 3124410287\hfill \textbf{Lớp:} DCT1241\hfill \textbf{Khoa:} Công nghệ thông tin.\\
\textbf{Điện thoại di động:} 0961253087\hfill \textbf{E-mail:} \href{mailto:truongtrongphuc584@gmail.com}{truongtrongphuc584@gmail.com}.

\section{Các thành viên tham gia thực hiện đề tài}
\formcaption{Danh sách thành viên tham gia thực hiện đề tài}\label{form:membercaption}
\clearpage

\phantomsection\label{form:members}
\begingroup\small\linespread{1}\selectfont
\noindent
\begin{tabularx}{\textwidth}{|C{0.8cm}|L{2.7cm}|L{2.6cm}|Y|C{1.2cm}|}
\hline
\textbf{STT} & \textbf{Họ và tên} & \textbf{Đơn vị (MSSV, lớp, CTĐT)} & \textbf{Nội dung nghiên cứu cụ thể được giao} & \textbf{Chữ ký} \\ \hline
1 & Trương Trọng Phúc & 3124410287\newline DCT1241\newline CNTT & Chủ nhiệm; phụ trách N1; điều phối tiến độ, tổng hợp N5 và rà tính nhất quán của thuyết minh. & \\ \hline
2 & Lý Nguyễn & 3124410241\newline Lớp: \ldots\newline CNTT & Phụ trách N2: tiền xử lý, bộ chia và ba cấu hình Random Forest; phối hợp N1. & \\ \hline
3 & Nguyễn Thành Nhân & 3124410249\newline Lớp: \ldots\newline CNTT & Phụ trách N3: chỉ số, thời gian và phân tích lỗi theo lớp; phối hợp N2. & \\ \hline
4 & Đàm Hào Nguyên & 3124410234\newline Lớp: \ldots\newline CNTT & Phụ trách N4: SHAP và trực quan hóa; phối hợp N3 và hoàn thiện N5. & \\ \hline
\end{tabularx}
\endgroup

\section{Mô tả năng lực nghiên cứu chủ nhiệm và các thành viên}\label{form:capabilities}
\textbf{Trương Trọng Phúc (chủ nhiệm đề tài):} đã cùng nhóm đọc bài báo về Random Forest kết hợp SHAP trên UNSW-NB15, đối chiếu các chỉ số và phân tích tính nhất quán của kết quả trong bài tập giữa kỳ. Trong đề tài này, Phúc phụ trách tổng hợp tài liệu, đặt câu hỏi nghiên cứu, điều phối tiến độ và tổng hợp sản phẩm bàn giao.

\textbf{Lý Nguyễn:} được phân công chuẩn bị dữ liệu và mô hình. Công việc dự kiến gồm kiểm tra lược đồ, nhãn, trùng lặp, thiết lập bộ chia và xây dựng pipeline tiền xử lý cho ba chế độ trọng số. Kỹ năng cần củng cố là tổ chức thí nghiệm Python có thể chạy lại và kiểm soát rò rỉ dữ liệu.

\textbf{Nguyễn Thành Nhân:} được phân công đánh giá và phân tích sai số, kế thừa việc nhóm đã đối chiếu chỉ số tổng hợp với kết quả theo lớp ở giữa kỳ. Nhiệm vụ dự kiến là lập bảng precision, recall, F1, ma trận nhầm lẫn, đo thời gian và phân tích độ biến thiên giữa các lần chạy.

\textbf{Đàm Hào Nguyên:} được phân công giải thích mô hình và trình bày hình minh họa, dựa trên nội dung SHAP mà nhóm đã phân tích và tái cấu trúc ở giữa kỳ. Công việc dự kiến gồm chọn mẫu, kiểm tra ánh xạ lớp và tính cộng, dựng hình SHAP, tài liệu hóa và phối hợp hoàn thiện N5.

Đây là cơ sở kinh nghiệm ở cấp nhóm và phân công dự kiến; chưa phải xác nhận đã hoàn thành các thí nghiệm. Nhóm sẽ củng cố kỹ năng thực nghiệm trong hai tuần đầu. N1--N5 tương ứng với nội dung tại Mục~\ref{sec:contents}; công bố khoa học cá nhân chưa được kê khai.

\vfill
\formcaption{Thông tin cán bộ hướng dẫn}\label{form:advisorcaption}
\clearpage

\phantomsection\label{form:advisor}
\begingroup\small\linespread{1}\selectfont
\noindent
\begin{tabularx}{\textwidth}{|Y|Y|}
\hline
\textbf{Họ và tên} & \textbf{Khoa} \\ \hline
Vũ Ngọc Thanh Sang & Công nghệ thông tin \\ \hline
\end{tabularx}
\endgroup

"""
macros = r"""\newcounter{form}
\newcommand{\formcaption}[1]{\refstepcounter{form}\begin{center}\small\bfseries Biểu~\theform: #1\end{center}}
\newcommand{\formbox}[1]{\tikz[baseline=-0.45ex]{\draw[line width=0.4pt] (0,0) rectangle (0.24,0.24);\ifnum#1=1\relax\draw[line width=0.45pt] (0.025,0.025)--(0.215,0.215) (0.025,0.215)--(0.215,0.025);\fi}}
"""
research_note = 'Đề tài xây dựng một thực nghiệm so sánh có kiểm soát, tập trung vào ảnh hưởng của trọng số lớp. SHAP được sử dụng để diễn giải mô hình sau huấn luyện. Thuyết minh trình bày công việc và sản phẩm dự kiến; các chỉ số hiệu năng sẽ được xác định sau khi thực hiện thí nghiệm.'
schedule_note = r'Mốc tuần là thời gian tương đối trong kế hoạch tại Mục~\ref{sec:progress}; ngày bắt đầu và kết thúc được điền theo lịch học phần và hồ sơ đăng ký.'

for folder in ['Ban_co_Excel', 'Ban_khong_Excel']:
    p = root/'CK'/folder/'main.tex'
    s = p.read_text(encoding='utf-8')
    assert r'\newcommand{\formbox}' not in s
    start = s.index(r'\begin{center}', s.index(r'\pagenumbering{arabic}'))
    end = s.index(r'\section{Tình hình nghiên cứu liên quan đến đề tài}', start)
    assert research_note in s[start:end] and schedule_note in s[start:end]
    suffix = s[end:]
    cover = s[s.index(r'\begin{titlepage}'):s.index(r'\end{titlepage}')]
    refs = s[s.index(r'\begin{thebibliography}'):]
    s = s[:start] + opening + suffix
    s = s.replace(r'\newcommand{\bangtrong}{\rule{2.5cm}{0.3pt}}',
                  r'\newcommand{\bangtrong}{\rule{2.5cm}{0.3pt}}'+'\n'+macros)
    s = s.replace(r'\section{Phương pháp nghiên cứu}'+'\n',
                  r'\section{Phương pháp nghiên cứu}'+'\n'+research_note+'\n\n',1)
    s = s.replace(r'\subsection{Tiến độ trong 12 tuần}'+'\n',
                  r'\subsection{Tiến độ trong 12 tuần}'+'\n'+schedule_note+'\n\n',1)
    assert s[s.index(r'\begin{titlepage}'):s.index(r'\end{titlepage}')]==cover
    assert s[s.index(r'\begin{thebibliography}'):]==refs
    assert all(x in s for x in ['0961253087','truongtrongphuc584@gmail.com','DCT1241'])
    assert len(re.findall(r'(?m)^\\section\{',s))==15
    assert '45.000.000' in s
    p.write_text(s,encoding='utf-8')
    print('Updated opening pages in place:',p)

# The advisor is now Biểu 2 under the opening form, matching the supplied sample.
helper = root/'CK/.authoring/sync_budget.py'
src = helper.read_text(encoding='utf-8')
src = src.replace("assert len(re.findall(r'(?m)^\\\\section\\{', revised)) == 16",
                  "assert len(re.findall(r'(?m)^\\\\section\\{', revised)) == 15")
helper.write_text(src,encoding='utf-8')
print('Preserved: cover, research references, budget and the two-column advisor table.')
