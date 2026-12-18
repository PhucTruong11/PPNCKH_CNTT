from pathlib import Path
import json
import re
import hashlib
from pypdf import PdfReader
from openpyxl import load_workbook

root = Path(__file__).resolve().parents[2]
data = json.loads((root / 'CK/.authoring/budget_data.json').read_text(encoding='utf-8'))
assert data['total'] == 45_000_000
assert sum(c['amount'] for c in data['costs']) == data['total']

def money(n):
    return f'{n:,.0f}'.replace(',', '.')

base = r"""\section{Kinh phí thực hiện đề tài NCKH của sinh viên}
\subsection{Tổng kinh phí và căn cứ dự toán}
Tổng dự toán: \textbf{45.000.000 đồng} (bằng chữ: \textbf{Bốn mươi lăm triệu đồng}). Nguồn dự kiến đề nghị Trường hỗ trợ: 45.000.000 đồng; nguồn khác: 0 đồng. Đây là tình huống dự toán giả định phục vụ bài tập học phần, chưa có quyết định cấp kinh phí hoặc phát sinh chi thực tế.

Khối lượng và đơn giá do nhóm xây dựng để minh họa một kế hoạch nghiên cứu trong 12 tuần; không phải báo giá nhà cung cấp hoặc định mức đã được phê duyệt. Chi và nguồn hỗ trợ thực tế phải điều chỉnh theo quy định Trường khi xét duyệt. Một công quy đổi bằng 08 giờ; 88 công tương ứng 704 giờ, trung bình khoảng 15 giờ mỗi thành viên mỗi tuần. Mỗi người dự kiến 22 công, với đơn giá giả định 400.000 đồng/công, tương ứng 8.800.000 đồng.

\begin{table}[H]
\centering
\caption{Dự toán giả định theo bốn nhóm chi, đơn vị là đồng.}
\begingroup\small\linespread{1}\selectfont
\begin{tabularx}{\textwidth}{|C{0.7cm}|Y|>{\raggedleft\arraybackslash}p{3cm}|}
\hline
\textbf{TT} & \textbf{Nội dung chi} & \textbf{Kinh phí (đồng)} \\ \hline
"""
for group in data['groups']:
    title = group['name'] + (' (88 công)' if group['code'] == 1 else '')
    base += f"{group['code']} & {title} & {money(group['total'])}" + r" \\ \hline" + "\n"
base += r"""& \textbf{Tổng dự toán} & \textbf{45.000.000} \\ \hline
\end{tabularx}
\endgroup
\end{table}

"""
work_totals = {}
for c in data['costs']:
    if c['group'] == 1:
        work_totals[c['work']] = work_totals.get(c['work'], 0) + c['amount']
explanation = (
    'Phân bổ tiền công: ' + '; '.join(k + ' là ' + money(v) + ' đồng' for k,v in work_totals.items()) + '. '
    'N5 đã gồm điều phối và tổng hợp, không cộng thêm thù lao chủ nhiệm. '
    'Nhóm sử dụng dữ liệu mở và máy tính cá nhân, không tính tiền mua dữ liệu, máy tính hoặc GPU.\n\n'
    'Thuê khoán chuyên môn dự kiến 02 buổi rà soát độc lập, mỗi buổi 1.000.000 đồng: '
    'một buổi kiểm tra quy trình đánh giá, một buổi góp ý cách diễn giải kết quả và đóng gói sản phẩm. '
    'Đây là dịch vụ hỗ trợ dự kiến; nhóm tự thực hiện thí nghiệm và chịu trách nhiệm phương pháp, mã nguồn và kết luận.\n\n'
    'Vật tư gồm SSD ngoài dự kiến 2 TB với chi phí giả định 2.000.000 đồng và văn phòng phẩm 500.000 đồng. '
    'Khoản khác gồm 200 giờ CPU bổ sung với đơn giá giả định 20.000 đồng/giờ; '
    '03 tháng lưu trữ sao lưu với giá giả định 200.000 đồng/tháng; '
    'in màu và đóng quyển 04 bộ báo cáo tổng kết với giá giả định 175.000 đồng/bộ. '
    'CPU thuê bổ sung phục vụ pilot, kiểm định chéo, huấn luyện và SHAP; không thay đổi thiết kế ba nhánh đối chứng.\n\n'
    'Không dự toán công tác, khảo sát thực địa, tổ chức hội thảo hoặc phí công bố. '
    'Khi điều chỉnh khối lượng hay đơn giá, nhóm cập nhật lại bảng tổng hợp và thuyết minh trước khi nộp.\n\n'
)
with_excel = (
    base + r'\subsection{Giải trình kinh phí kèm theo}' + '\n'
    + r'Phụ lục Excel \code{Chi\_phi\_de\_tai.xlsx} gồm \code{Tong\_hop} và \code{Giai\_trinh}. '
    + 'Bảng giải trình tổ chức theo bốn nhóm chi, có tổng từng công việc N1--N5, khối lượng, đơn giá và công thức thành tiền. '
    + 'Tổng kinh phí trong hai trang tính khớp với bảng tổng hợp của báo cáo.\n\n'
    + explanation + r'\clearpage' + '\n'
)
without_excel = base + r"""% BUDGET_DETAIL_START
\clearpage
\subsection{Giải trình chi tiết trong báo cáo}
\begingroup\small\linespread{1}\selectfont
\begin{longtable}{|L{7.1cm}|C{1.3cm}|C{1.7cm}|>{\raggedleft\arraybackslash}p{2.1cm}|>{\raggedleft\arraybackslash}p{2.1cm}|}
\caption{Chi tiết dự toán giả định, đơn vị tiền tệ là đồng}\\
\hline
\textbf{Công việc hoặc khoản chi} & \textbf{Đơn vị} & \textbf{Số lượng} & \textbf{Đơn giá} & \textbf{Thành tiền} \\ \hline\endhead
"""
nonlabor_names = {
    25: 'Rà soát độc lập quy trình và kết quả',
    28: 'SSD ngoài dự kiến 2 TB',
    29: 'Văn phòng phẩm',
    32: 'CPU thuê bổ sung',
    33: 'Lưu trữ sao lưu trên đám mây',
    34: 'In màu và đóng quyển báo cáo tổng kết',
}
for c in data['costs']:
    name = f"{c['work']} -- {c['person']}" if c['group'] == 1 else nonlabor_names[c['row']]
    without_excel += f"{name} & {c['unit']} & {c['quantity']} & {money(c['rate'])} & {money(c['amount'])}" + r" \\ \hline" + '\n'
without_excel += r"""\multicolumn{4}{|r|}{\textbf{Tổng dự toán}} & \textbf{45.000.000} \\ \hline
\end{longtable}
\endgroup

""" + explanation + '% BUDGET_DETAIL_END\n\\clearpage\n'

for folder, budget in [('Ban_co_Excel', with_excel), ('Ban_khong_Excel', without_excel)]:
    path = root / 'CK' / folder / 'main.tex'
    source = path.read_text(encoding='utf-8')
    start = source.index(r'\section{Kinh phí thực hiện đề tài NCKH của sinh viên}')
    end = source.index(r'\begin{samepage}', start)
    unchanged_before, unchanged_after = source[:start], source[end:]
    revised = unchanged_before + budget + unchanged_after
    assert revised.startswith(unchanged_before) and revised.endswith(unchanged_after)
    assert len(re.findall(r'(?m)^\\section\{', revised)) == 15
    assert all(x not in revised[start:revised.index(r'\begin{samepage}', start)] for x in ['6.000.000', '28 công', '224 giờ', '07 công'])
    path.write_text(revised, encoding='utf-8')
    print('Synced budget in place:',path)

book_path = root / 'CK/Ban_co_Excel/outputs/ck_20261202/Chi_phi_de_tai.xlsx'
book = load_workbook(book_path, data_only=True)
formula_book = load_workbook(book_path, data_only=False)
assert book['Tong_hop']['F16'].value == book['Giai_trinh']['F42'].value == data['total']
assert book['Tong_hop']['F23'].value == 0
for group in data['groups']:
    assert book['Giai_trinh'][f"F{group['row']}"].value == group['total']
for c in data['costs']:
    assert book['Giai_trinh'][f"F{c['row']}"].value == c['amount']
    assert formula_book['Giai_trinh'][f"F{c['row']}"].data_type == 'f'
assert not [(s.title,c.coordinate,c.value) for s in book for row in s for c in row if c.data_type=='e']
assert sum(c['quantity'] for c in data['costs'] if c['group']==1) == 88
print('Saved Excel passed: 45m total, all line amounts, group subtotals, no formula errors, 88 workdays.')

for filename, title in [
    ('Bai_bao_Random_Forest_Can_bang_lop_Pospichal_2026.pdf', 'Random Forest'),
    ('Bai_bao_RF_SHAP_Agrawal_2026.pdf', 'Employing Random Forest'),
]:
    p = root / 'CK' / filename
    reader = PdfReader(p)
    assert title in reader.pages[0].extract_text()
    print(filename, len(reader.pages), 'pages; SHA256',hashlib.sha256(p.read_bytes()).hexdigest())
extra = Path(str(book_path)+'.inspect.ndjson')
if extra.is_file():
    extra.unlink()
