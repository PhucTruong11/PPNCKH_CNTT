from pathlib import Path
import re
import shutil
import hashlib

root = Path(__file__).resolve().parents[2]
midterm = root / "GK/Bao_cao_giua_ky_RF_SHAP_UNSW-NB15_co_bia_muc_luc.tex"
mid = midterm.read_text(encoding="utf-8")
cover = mid[mid.index(r"\begin{titlepage}"):mid.index(r"\end{titlepage}") + len(r"\end{titlepage}")]
cover = cover.replace("BÁO CÁO GIỮA KỲ", "BÁO CÁO CUỐI KỲ")
cover = cover.replace(r"{logoITSGU.png}", r"{images/logoITSGU.png}")
cover = cover.replace(
    r"{\LARGE\bfseries Random Forest và SHAP}\\[3mm]" + "\n"
    r"    {\Large Phân tích bài báo về phát hiện xâm nhập trên UNSW-NB15}\\[4mm]",
    r"{\Large\bfseries\topic\par}\vspace{4mm}"
)
cover = cover.replace("Tóm tắt nghiên cứu, vẽ lại hình và phản biện kết quả",
                      "Thuyết minh đề tài nghiên cứu khoa học cấp trường của sinh viên")
cover = cover.replace("THÁNG 11/2026", "THÁNG 12/2026")
assert r"\topic\par" in cover

layout = r"""
\definecolor{CoverBlue}{HTML}{263CBF}
\setcounter{tocdepth}{2}
\setlength{\parindent}{1cm}
\setlength{\parskip}{0.2em}
\setlength{\emergencystretch}{2em}
\setlength{\tabcolsep}{4.5pt}
\renewcommand{\arraystretch}{1.2}
\linespread{1.25}
\setlist[itemize]{leftmargin=1cm,itemsep=0.1em,topsep=0.2em}
\setlist[enumerate]{leftmargin=1cm,itemsep=0.1em,topsep=0.2em}
\makeatletter
\renewcommand\section{\@startsection{section}{1}{0pt}{-2.8ex plus -1ex minus -.2ex}{1.2ex plus .2ex}{\normalfont\fontsize{14}{18}\selectfont\bfseries}}
\renewcommand\subsection{\@startsection{subsection}{2}{0pt}{-2.2ex plus -.7ex minus -.2ex}{.8ex plus .2ex}{\normalfont\normalsize\bfseries}}
\renewcommand{\@seccntformat}[1]{\csname the#1\endcsname\csname #1@dot\endcsname\quad}
\newcommand{\section@dot}{.}
\let\report@sectiontoc\l@section
\renewcommand*\l@section[2]{\begingroup
  \let\report@numberline\numberline
  \renewcommand*\numberline[1]{\report@numberline{##1.}}
  \report@sectiontoc{#1}{#2}\endgroup}
\renewcommand{\fnum@table}{\textbf{\tablename~\thetable}}
\renewcommand{\fnum@figure}{\textbf{\figurename~\thefigure}}
\makeatother
\pagestyle{fancy}
\fancyhf{}
\fancyhead[L]{\raisebox{-1mm}{\includegraphics[width=7mm]{images/logoITSGU.png}}\hspace{2mm}%
  \begin{tabular}[b]{@{}l@{}}\fontsize{10.5}{17}\selectfont\ttfamily Trường Đại học Sài Gòn\\
  \fontsize{10.5}{17}\selectfont\ttfamily Khoa Công nghệ thông tin\end{tabular}}
\fancyfoot[L]{\fontsize{8}{10}\selectfont\ttfamily Bài tập cuối kỳ môn Phương pháp nghiên cứu khoa học trong CNTT}
\fancyfoot[R]{\fontsize{8}{10}\selectfont\ttfamily Trang \thepage/\pageref*{LastPage}}
\renewcommand{\headrulewidth}{0.4pt}
\renewcommand{\footrulewidth}{0.4pt}
\newcolumntype{C}[1]{>{\centering\arraybackslash}p{#1}}
\newcolumntype{Y}{>{\raggedright\arraybackslash}X}
"""

def grid_rows(block):
    block = block.replace(r"\toprule", r"\hline").replace(r"\midrule", r"\hline").replace(r"\bottomrule", r"\hline")
    rows = block.splitlines()
    in_header = True
    for i, line in enumerate(rows):
        stripped = line.strip()
        if in_header and "&" in line and stripped.endswith(r"\\"):
            prefix = line[:-2].rstrip()
            rows[i] = " & ".join(r"\textbf{" + c.strip() + "}" for c in prefix.split("&")) + r" \\"
            in_header = False
        if stripped.endswith(r"\\") and not stripped.startswith(r"\caption"):
            rows[i] += r" \hline"
    block = "\n".join(rows)
    block = re.sub(r"\\hline\s*\\hline", r"\\hline", block)
    return block

def restyle(path):
    s = path.read_text(encoding="utf-8")
    assert r"\definecolor{CoverBlue}" not in s, "Style update already applied"
    old_bib = s[s.index(r"\begin{thebibliography}"):]
    old_sections = re.findall(r"(?m)^\\section\{([^}]+)\}", s)
    old_cites = sorted(re.findall(r"\\cite\{([^}]+)\}", s))
    s = s.replace(
        r"\usepackage[top=2.3cm,bottom=2.4cm,left=2.6cm,right=2.3cm]{geometry}",
        r"\usepackage[top=2.5cm,bottom=2.1cm,left=2.65cm,right=2.35cm,headheight=34pt,headsep=10pt,footskip=22pt]{geometry}"
    )
    s = s.replace(r"\usepackage{tikz,float,fancyhdr}", r"\usepackage{tikz,float,graphicx,fancyhdr}")
    start, end = s.index(r"\setcounter{tocdepth}"), s.index(r"\newcolumntype{L}")
    s = s[:start] + layout.lstrip() + s[end:]
    start, end = s.index(r"\begin{titlepage}"), s.index(r"\end{titlepage}") + len(r"\end{titlepage}")
    s = s[:start] + cover + s[end:]
    s = s.replace(r"\pagenumbering{roman}" + "\n" + r"\tableofcontents",
                  r"\pagenumbering{roman}" + "\n" + r"\pagestyle{empty}" + "\n" + r"\tableofcontents")
    s = s.replace(r"\pagenumbering{arabic}", r"\pagenumbering{arabic}" + "\n" + r"\pagestyle{fancy}")
    s = s.replace(r"\textbf{THUYẾT MINH ĐỀ TÀI NGHIÊN CỨU KHOA HỌC}",
                  r"{\fontsize{14}{18}\selectfont\bfseries THUYẾT MINH ĐỀ TÀI NGHIÊN CỨU KHOA HỌC}")

    # Keep the research text and amounts; only change table rules, widths and typography.
    widths = {
        "@{}L{0.9cm}L{3.2cm}L{2.7cm}L{6.6cm}@{}": "|C{0.7cm}|L{2.7cm}|L{2.6cm}|L{7.1cm}|C{1.2cm}|",
        "@{}L{3.1cm}L{4.9cm}L{5.4cm}@{}": "|L{3.1cm}|L{5cm}|L{6.8cm}|",
        "@{}L{0.8cm}L{1.5cm}L{5cm}L{3.5cm}L{2.6cm}@{}": "|C{0.8cm}|C{1.3cm}|L{5cm}|L{4.1cm}|L{3.1cm}|",
        "@{}L{0.9cm}L{3.5cm}L{6.5cm}L{1.8cm}@{}": "|C{0.8cm}|L{3.5cm}|L{8cm}|C{2.35cm}|",
        "@{}L{5.5cm}L{1.4cm}r r r@{}": "|L{7.1cm}|C{1.3cm}|C{1.7cm}|>{\\raggedleft\\arraybackslash}p{2.1cm}|>{\\raggedleft\\arraybackslash}p{2.1cm}|",
    }
    def longtable(m):
        block = m.group(0)
        for old, new in widths.items():
            if "{" + old + "}" in block:
                block = block.replace("{" + old + "}", "{" + new + "}", 1)
                break
        else:
            raise AssertionError("Unexpected longtable")
        if "Thành viên và phân công nhiệm vụ" in block:
            block = block.replace("STT & Họ và tên & MSSV & Nhiệm vụ dự kiến",
                                  "STT & Họ và tên & Đơn vị (MSSV, lớp, CTĐT) & Nội dung nghiên cứu cụ thể được giao & Chữ ký")
            rows = []
            for line in block.splitlines():
                if re.match(r"[1-4] & ", line):
                    cells = line[:-2].strip().split(" & ")
                    assert len(cells) == 4
                    cells[2] += r"\newline Lớp: \ldots\newline CNTT"
                    line = " & ".join(cells) + r" & \\"
                rows.append(line)
            block = "\n".join(rows)
        block = grid_rows(block)
        block = block.replace(r"\multicolumn{4}{r}", r"\multicolumn{4}{|r|}")
        return r"\begingroup\small\linespread{1}\selectfont" + "\n" + block + "\n" + r"\endgroup"
    s = re.sub(r"\\begin\{longtable\}.*?\\end\{longtable\}", longtable, s, flags=re.S)

    def tabularx(m):
        block = m.group(0)
        if "Số điện thoại" in block:
            block = block.replace("@{}L{4.2cm}L{3cm}XL{2cm}@{}", "|L{4.4cm}|L{3cm}|L{4.9cm}|L{2.35cm}|")
        elif "Chế độ class" in block:
            block = block.replace("@{}L{1cm}L{4.1cm}X@{}", "|C{1cm}|L{4.1cm}|Y|")
        elif "Nội dung chi" in block:
            block = block.replace("@{}L{0.7cm}Xr@{}", "|C{0.7cm}|Y|>{\\raggedleft\\arraybackslash}p{3cm}|")
        else:
            return block  # Signature layout is handled as a complete block below.
        block = grid_rows(block)
        return r"\begingroup\small\linespread{1}\selectfont" + "\n" + block + "\n" + r"\endgroup"
    s = re.sub(r"\\begin\{tabularx\}.*?\\end\{tabularx\}", tabularx, s, flags=re.S)

    def top_caption(m):
        block = m.group(0)
        cap = re.search(r"\\caption\{[^\n]+\}", block)
        if cap:
            caption = cap.group(0)
            block = block.replace(caption + "\n", "")
            block = block.replace(r"\centering", r"\centering" + "\n" + caption, 1)
        return block
    s = re.sub(r"\\begin\{table\}\[H\].*?\\end\{table\}", top_caption, s, flags=re.S)

    start = s.index(r"\begin{samepage}")
    end = s.index(r"\end{samepage}", start) + len(r"\end{samepage}")
    s = s[:start] + r"""\begin{samepage}
\phantomsection
\addcontentsline{toc}{section}{Phần ký xác nhận}
\subsection*{Phần ký xác nhận}
\noindent Thành phố Hồ Chí Minh, ngày \ldots{} tháng \ldots{} năm \ldots
\begin{center}
\begingroup\small\linespread{1}\selectfont
\begin{tabularx}{\textwidth}{@{}>{\centering\arraybackslash}X>{\centering\arraybackslash}X>{\centering\arraybackslash}X>{\centering\arraybackslash}X@{}}
\textbf{Duyệt của Khoa} & \textbf{Xác nhận của Chủ tịch Hội đồng xét duyệt} & \textbf{Cán bộ hướng dẫn} & \textbf{Chủ nhiệm đề tài} \\[3mm]
(Ký và ghi rõ họ tên) & (Ký và ghi rõ họ tên) & (Ký và ghi rõ họ tên) & (Ký và ghi rõ họ tên) \\[1.8cm]
& & Vũ Ngọc Thanh Sang & Trương Trọng Phúc
\end{tabularx}
\endgroup
\vspace{1cm}

\textbf{XÁC NHẬN CỦA TRƯỜNG ĐẠI HỌC SÀI GÒN}\\[2mm]
\textbf{TL. HIỆU TRƯỞNG}\\[2mm]
\textbf{TRƯỞNG PHÒNG QUẢN LÝ KHOA HỌC}\\[1.5cm]
\end{center}
\end{samepage}""" + s[end:]
    s = s.replace(r"\end{document}", r"\label{LastPage}" + "\n" + r"\end{document}")
    assert re.findall(r"(?m)^\\section\{([^}]+)\}", s) == old_sections
    assert sorted(re.findall(r"\\cite\{([^}]+)\}", s)) == old_cites
    assert s[s.index(r"\begin{thebibliography}"):s.index(r"\label{LastPage}")] == old_bib[:old_bib.index(r"\end{document}")]
    assert all(x in s for x in ["3124410287", "3124410241", "3124410249", "3124410234", "6.000.000", "Vũ Ngọc Thanh Sang"])
    path.write_text(s, encoding="utf-8")
    images = path.parent / "images"
    images.mkdir(exist_ok=True)
    shutil.copy2(root / "GK/logoITSGU.png", images / "logoITSGU.png")
    print("Updated in place:", path)

xlsx = root / "CK/Ban_co_Excel/outputs/ck_20261202/Chi_phi_de_tai.xlsx"
before = hashlib.sha256(xlsx.read_bytes()).hexdigest()
for folder in ["Ban_co_Excel", "Ban_khong_Excel"]:
    restyle(root / "CK" / folder / "main.tex")
assert before == hashlib.sha256(xlsx.read_bytes()).hexdigest()
print("Unchanged: all 16 section titles, citations, bibliography, member IDs and Excel workbook.")
