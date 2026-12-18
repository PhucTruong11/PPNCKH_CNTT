import fs from 'node:fs/promises';
import path from 'node:path';
import assert from 'node:assert/strict';
import { Workbook, SpreadsheetFile, FileBlob } from '@oai/artifact-tool';

if (process.argv.includes('--reference')) {
  const current = await SpreadsheetFile.importXlsx(await FileBlob.load('CK/Ban_co_Excel/outputs/ck_20261202/Chi_phi_de_tai.xlsx'));
  const reference = await SpreadsheetFile.importXlsx(await FileBlob.load('CK/PPNC Khoa hoc trong CNTT (mau co excel)/1b.-PL-GTKPThuyetMinh_ĐTCS (2).xlsx'));
  for (const [wb, sheetName, range, name] of [[current, 'Giai_trinh', 'A1:H29', 'before_budget.png'], [reference, 'PLGT trinh kí', 'A1:G25', 'reference_budget.png']]) {
    const im = await wb.render({ sheetName, range, scale: 1.25, format: 'png' });
    await fs.writeFile('CK/.authoring/' + name, new Uint8Array(await im.arrayBuffer()));
  }
  process.exit(0);
}


const outDir = path.resolve('CK/Ban_co_Excel/outputs/ck_20261202');
const qaDir = path.resolve('CK/.authoring');
await fs.mkdir(outDir, { recursive: true });
const wb = Workbook.create();
const sum = wb.worksheets.add('Tong_hop');
const det = wb.worksheets.add('Giai_trinh');
const laborRate = 400000;
const costs = [
  { row: 10, group: 1, work: 'N1', person: 'Trương Trọng Phúc', name: 'Trương Trọng Phúc: tổng quan, kiểm tra nhãn và bộ chia', unit: 'Công', quantity: 12, rate: laborRate },
  { row: 11, group: 1, work: 'N1', person: 'Lý Nguyễn', name: 'Lý Nguyễn: kiểm tra lược đồ và tiền xử lý dữ liệu', unit: 'Công', quantity: 6, rate: laborRate },
  { row: 13, group: 1, work: 'N2', person: 'Lý Nguyễn', name: 'Lý Nguyễn: xây dựng pipeline và ba cấu hình RF', unit: 'Công', quantity: 16, rate: laborRate },
  { row: 14, group: 1, work: 'N2', person: 'Nguyễn Thành Nhân', name: 'Nguyễn Thành Nhân: kiểm định chéo, chạy và lưu mô hình', unit: 'Công', quantity: 9, rate: laborRate },
  { row: 16, group: 1, work: 'N3', person: 'Nguyễn Thành Nhân', name: 'Nguyễn Thành Nhân: chỉ số, thời gian và bootstrap', unit: 'Công', quantity: 13, rate: laborRate },
  { row: 17, group: 1, work: 'N3', person: 'Đàm Hào Nguyên', name: 'Đàm Hào Nguyên: phân tích lỗi và ma trận nhầm lẫn', unit: 'Công', quantity: 6, rate: laborRate },
  { row: 19, group: 1, work: 'N4', person: 'Đàm Hào Nguyên', name: 'Đàm Hào Nguyên: SHAP, kiểm tra cộng tính và sinh hình', unit: 'Công', quantity: 12, rate: laborRate },
  { row: 21, group: 1, work: 'N5', person: 'Trương Trọng Phúc', name: 'Trương Trọng Phúc: điều phối, tổng hợp và đóng gói', unit: 'Công', quantity: 10, rate: laborRate },
  { row: 22, group: 1, work: 'N5', person: 'Đàm Hào Nguyên', name: 'Đàm Hào Nguyên: tài liệu hóa, kiểm tra hình và bàn giao', unit: 'Công', quantity: 4, rate: laborRate },
  { row: 25, group: 2, work: 'N3, N5', name: 'Rà soát độc lập quy trình đánh giá và cách diễn giải kết quả', unit: 'Buổi', quantity: 2, rate: 1000000 },
  { row: 28, group: 3, work: 'N1–N5', name: 'SSD ngoài dự kiến 2 TB để lưu dữ liệu, mô hình và bản sao', unit: 'Cái', quantity: 1, rate: 2000000 },
  { row: 29, group: 3, work: 'N1–N5', name: 'Văn phòng phẩm phục vụ ghi chép và tổ chức hồ sơ', unit: 'Gói', quantity: 1, rate: 500000 },
  { row: 32, group: 4, work: 'N2–N4', name: 'CPU thuê bổ sung cho pilot, kiểm định chéo, RF và SHAP', unit: 'Giờ', quantity: 200, rate: 20000 },
  { row: 33, group: 4, work: 'N1–N5', name: 'Lưu trữ đám mây để sao lưu dữ liệu, mô hình và nhật ký', unit: 'Tháng', quantity: 3, rate: 200000 },
  { row: 34, group: 4, work: 'N5', name: 'In màu các hình và đóng quyển báo cáo tổng kết', unit: 'Bộ', quantity: 4, rate: 175000 },
];
const groups = [
  { code: 1, row: 8, name: 'Tiền công thực hiện đề tài', formula: '=SUM(F9,F12,F15,F18,F20)' },
  { code: 2, row: 24, name: 'Thuê khoán chuyên môn: rà soát độc lập', formula: '=F25' },
  { code: 3, row: 27, name: 'Vật tư, dụng cụ lưu trữ và văn phòng phẩm', formula: '=SUM(F28:F29)' },
  { code: 4, row: 31, name: 'Chi phí khác: CPU, lưu trữ và in báo cáo', formula: '=SUM(F32:F34)' },
];
const workRows = [
  [9, '1.1', 'N1 — Tổng quan và chuẩn bị dữ liệu', '=SUM(F10:F11)'],
  [12, '1.2', 'N2 — Pipeline và thí nghiệm đối chứng', '=SUM(F13:F14)'],
  [15, '1.3', 'N3 — Đánh giá và phân tích sai số', '=SUM(F16:F17)'],
  [18, '1.4', 'N4 — Giải thích mô hình bằng SHAP', '=F19'],
  [20, '1.5', 'N5 — Tổng hợp, điều phối và bàn giao', '=SUM(F21:F22)'],
];
const totals = groups.map(g => costs.filter(c => c.group === g.code).reduce((s,c) => s+c.quantity*c.rate,0));
const expected = totals.reduce((a,b) => a+b,0);
assert.deepEqual(totals,[35200000,2000000,2500000,5300000]);
assert.equal(expected,45000000);
const days = {};
for (const c of costs.filter(c => c.group === 1)) days[c.person] = (days[c.person] || 0) + c.quantity;
assert.deepEqual(Object.values(days),[22,22,22,22]);

const font = 'Times New Roman';
const money = '#,##0;(#,##0);"-"';
for (const sh of [sum,det]) {
  sh.showGridLines = false;
  sh.getRange('A1:G52').format.font = { name: font, size: 12, color: '#000000' };
  sh.getRange('A1:G52').format.verticalAlignment = 'center';
  sh.getRange('A1:G52').format.rowHeight = 26;
}
sum.tabColor = '#244566';
det.tabColor = '#A8BCCF';

// The requested reference uses a form with cell borders and section subtotals.
const widths = [68,440,135,105,150,170,240];
for (let i=0;i<widths.length;i++) det.getRangeByIndexes(0,i,52,1).format.columnWidthPx = widths[i];
det.getRange('A1:G1').merge();
det.getRange('A1').values = [['PHỤ LỤC GIẢI TRÌNH KINH PHÍ ĐỀ TÀI']];
det.getRange('A1').format.font = {name:font,size:18,bold:true};
det.getRange('A1').format.horizontalAlignment = 'center';
det.getRange('A1:G1').format.rowHeight = 38;
det.getRange('A2:G2').merge();
det.getRange('A2').values = [['Đề tài: ảnh hưởng trọng số lớp trong Random Forest trên UNSW-NB15, giải thích bằng SHAP.']];
det.getRange('A3:G3').merge();
det.getRange('A3').values = [['Thời gian: 12 tuần (03 tháng). Chủ nhiệm: Trương Trọng Phúc. Giảng viên: Vũ Ngọc Thanh Sang.']];
det.getRange('A4:G4').merge();
det.getRange('A4').values = [['Dự toán giả định cho bài tập học phần; không phải khoản đã chi hoặc kinh phí đã được cấp.']];
det.getRange('A4').format.font = {name:font,size:12,italic:true};
det.getRange('A5:G5').merge();
det.getRange('A5').values = [['Đơn vị tiền: đồng. Ô vàng là số lượng, đơn giá ước tính có thể chỉnh; thành tiền được tính tự động.']];
det.getRange('A6:G6').values = [['STT','Nội dung công việc / Người thực hiện','Đơn vị tính','Số lượng','Đơn giá','Thành tiền (đồng)','Ghi chú']];
det.getRange('A6:G7').format.borders = {preset:'all',style:'thin',color:'#202020'};
det.getRange('A6:G6').format.font = {name:font,size:12,bold:true};
det.getRange('A6:G6').format.wrapText = true;
det.getRange('A6:G6').format.rowHeight = 45;
det.getRange('A6:G7').format.horizontalAlignment = 'center';
det.getRange('A7:G7').values = [[1,2,3,4,5,6,7]];
det.getRange('A7:G7').format.fill = '#BDD0E4';
det.getRange('A7:G7').format.font = {name:font,size:12,bold:true};
det.getRange('A8:G34').format.borders = {preset:'all',style:'thin',color:'#202020'};
det.getRange('B8:B40').format.wrapText = true;
det.getRange('G8:G40').format.wrapText = true;
det.getRange('G8:G40').format.horizontalAlignment = 'center';
det.getRange('A8:A40').format.horizontalAlignment = 'center';
det.getRange('C8:D40').format.horizontalAlignment = 'center';
det.getRange('E8:F42').setNumberFormat(money);
det.getRange('D8:F42').format.horizontalAlignment = 'right';

for (const c of costs) {
  const r = c.row;
  det.getRange('B'+r+':E'+r).values = [[c.name,c.unit,c.quantity,c.rate]];
  det.getRange('G'+r).values = [[c.work+(c.group===2 ? '; dự kiến thuê ngoài' : '; dự kiến')]];
  det.getRange('F'+r).formulas = [['=IF(AND(ISNUMBER(D'+r+'),ISNUMBER(E'+r+'),D'+r+'>=0,E'+r+'>=0),D'+r+'*E'+r+',NA())']];
  det.getRange('D'+r+':E'+r).format.fill = '#FFF2CC';
  det.getRange('D'+r+':E'+r).format.font = {name:font,size:12,color:'#0000FF'};
  det.getRange('D'+r).setNumberFormat('0');
  det.getRange('D'+r+':E'+r).dataValidation = {rule:{type:'decimal',operator:'between',formula1:0,formula2:1000000000}};
  det.getRange('A'+r+':G'+r).format.rowHeight = 38;
}
for (const [r,code,title,formula] of workRows) {
  det.getRange('A'+r+':B'+r).values = [[code,title]];
  det.getRange('F'+r).formulas = [[formula]];
  det.getRange('A'+r+':G'+r).format.font = {name:font,size:12,bold:true};
  det.getRange('A'+r+':G'+r).format.fill = '#F4F7EE';
  det.getRange('A'+r+':G'+r).format.rowHeight = 30;
}
for (const g of groups) {
  const r=g.row;
  det.getRange('A'+r+':B'+r).values = [[g.code,g.name]];
  det.getRange('F'+r).formulas = [[g.formula]];
  det.getRange('A'+r+':G'+r).format.fill = '#E7F0D9';
  det.getRange('A'+r+':G'+r).format.font = {name:font,size:12,bold:true};
  det.getRange('A'+r+':G'+r).format.rowHeight = 34;
}
for (const r of [23,26,30]) {
  det.getRange('A'+r+':G'+r).format.borders = {preset:'none'};
  det.getRange('A'+r+':G'+r).format.rowHeight = 12;
}
det.getRange('A36:G36').merge();
det.getRange('A36').values = [['CÁC KHOẢN KHÔNG PHÁT SINH TRONG PHẠM VI ĐỀ TÀI']];
det.getRange('A36:G36').format.font = {name:font,size:12,bold:true};
for (const [r,name] of [[37,'Công tác, đi lại và lưu trú'],[38,'Điều tra, khảo sát thực địa'],[39,'Tổ chức hội nghị, hội thảo'],[40,'Phí công bố hoặc đăng ký sở hữu trí tuệ']]) {
  det.getRange('B'+r).values = [[name]];
  det.getRange('F'+r).values = [[0]];
  det.getRange('G'+r).values = [['Không dự toán']];
}
det.getRange('A42:E42').merge();
det.getRange('A42').values = [['TỔNG KINH PHÍ THỰC HIỆN (MỤC 1–4)']];
det.getRange('F42').formulas = [['=SUM(F8,F24,F27,F31)']];
det.getRange('A42:G42').format.fill = '#BDD0E4';
det.getRange('A42:G42').format.font = {name:font,size:12,bold:true};
det.getRange('A42:G42').format.borders = {preset:'outside',style:'medium',color:'#202020'};
det.getRange('A42:G42').format.rowHeight = 34;
const notes = [
  'Bằng chữ: Bốn mươi lăm triệu đồng.',
  'Tiền công: 88 công × 8 giờ = 704 giờ; mỗi thành viên 22 công, tương ứng 8.800.000 đồng.',
  'N5 đã gồm điều phối và tổng hợp; không cộng thêm thù lao chủ nhiệm. Dữ liệu mở, máy cá nhân không tính tiền mua.',
  'Rà soát độc lập là dịch vụ dự kiến; các thành viên vẫn chịu trách nhiệm phương pháp, mã nguồn và kết luận.',
  'Nguồn các đầu vào: nhóm xây dựng giả định ngày 02/12/2026; không phải báo giá hay định mức được phê duyệt.',
  'Khi đổi số lượng hoặc đơn giá, cập nhật cả hai báo cáo LaTeX trước khi nộp; không dự toán mua GPU.',
];
for (let i=0;i<notes.length;i++) {
  const r=43+i;det.getRange('A'+r+':G'+r).merge();det.getRange('A'+r).values=[[notes[i]]];
}
det.getRange('A43').format.font = {name:font,size:12,bold:true};
det.getRange('B50:C50').merge();det.getRange('B50').values=[['Người lập dự toán']];
det.getRange('E50:G50').merge();det.getRange('E50').values=[['Chủ nhiệm đề tài']];
det.getRange('B52:C52').merge();det.getRange('B52').values=[['Nhóm sinh viên']];
det.getRange('E52:G52').merge();det.getRange('E52').values=[['Trương Trọng Phúc']];
det.freezePanes.freezeRows(7);

sum.getRange('A1:A32').format.columnWidthPx=22;
sum.getRange('B1:B32').format.columnWidthPx=65;
sum.getRange('C1:C32').format.columnWidthPx=480;
sum.getRange('D1:E32').format.columnWidthPx=30;
sum.getRange('F1:F32').format.columnWidthPx=190;
sum.getRange('G1:G32').format.columnWidthPx=170;
for (const [r,text] of [
  [2,'DỰ TOÁN KINH PHÍ ĐỀ TÀI NCKH SINH VIÊN'],
  [3,'Random Forest, trọng số lớp và SHAP trên UNSW-NB15'],
  [4,'Thời gian dự kiến: 12 tuần. Đơn vị tiền: đồng Việt Nam.'],
  [5,'Tình huống giả định cho bài tập; chưa có quyết định cấp kinh phí.'],
]) {sum.getRange('B'+r+':G'+r).merge();sum.getRange('B'+r).values=[[text]];}
sum.getRange('B2').format.font={name:font,size:18,bold:true};
sum.getRange('B2:G2').format.rowHeight=38;
sum.getRange('B5').format.font={name:font,size:12,italic:true};
sum.getRange('B8:G8').format.borders={bottom:{style:'thin',color:'#202020'}};
sum.getRange('B10:C10').values=[['Mã','Nhóm chi theo mẫu sinh viên']];
sum.getRange('F10').values=[['Kinh phí (đồng)']];
sum.getRange('B10:F14').format.borders={preset:'all',style:'thin',color:'#202020'};
sum.getRange('B10:F10').format.fill='#BDD0E4';
sum.getRange('B10:F10').format.font={name:font,size:12,bold:true};
sum.getRange('B10:F10').format.horizontalAlignment='center';
sum.getRange('B10:F10').format.rowHeight=32;
for (let i=0;i<groups.length;i++) {
  const r=11+i;
  sum.getRange('B'+r+':C'+r).values=[[i+1,groups[i].name]];
  sum.getRange('F'+r).formulas=[["='Giai_trinh'!F"+groups[i].row]];
}
for (let r=10;r<=14;r++) sum.getRange('C'+r+':E'+r).merge();
sum.getRange('B11:B14').format.horizontalAlignment='center';
sum.getRange('B16:E16').merge();
sum.getRange('B16').values=[['TỔNG DỰ TOÁN']];
sum.getRange('F16').formulas=[['=SUM(F11:F14)']];
sum.getRange('B16:F16').format.fill='#E7F0D9';
sum.getRange('B16:F16').format.font={name:font,size:12,bold:true};
sum.getRange('B16:F16').format.borders={top:{style:'medium',color:'#202020'},bottom:{style:'medium',color:'#202020'}};
sum.getRange('C19').values=[['Nguồn dự kiến đề nghị Trường hỗ trợ']];
sum.getRange('F19').formulas=[['=F16']];
sum.getRange('C20').values=[['Nguồn khác dự kiến']];
sum.getRange('F20').values=[[0]];
sum.getRange('C23').values=[['Chênh lệch tổng hợp và giải trình']];
sum.getRange('F23').formulas=[["=F16-'Giai_trinh'!F42"]];
sum.getRange('F23').conditionalFormats.add('cellIs',{operator:'notEqual',formula:0,format:{fill:'#FDE5E5',font:{color:'#9C0006',bold:true}}});
sum.getRange('F11:F23').setNumberFormat(money);
sum.getRange('F23').setNumberFormat('0.00;(0.00);0.00');
sum.getRange('F11:F23').format.horizontalAlignment='right';
for (const [r,text] of [[26,'Tổng dự toán là kế hoạch xin hỗ trợ, chưa phải nguồn đã được cấp hoặc chi phí đã chi.'],
  [27,'Giả định đầu vào do nhóm lập ngày 02/12/2026; chi tiết, khối lượng và đơn giá tại Giai_trinh.'],
  [28,'Không phát sinh: công tác, khảo sát thực địa, hội thảo và phí công bố.']]) {
  sum.getRange('B'+r+':G'+r).merge();sum.getRange('B'+r).values=[[text]];
}

wb.recalculate();
for (let i=0;i<groups.length;i++) assert.equal(det.getRange('F'+groups[i].row).values[0][0],totals[i]);
assert.equal(det.getRange('F42').values[0][0],expected);
assert.equal(sum.getRange('F16').values[0][0],expected);
assert.equal(sum.getRange('F23').values[0][0],0);
// Check live calculations and invalid input propagation before restoring the deliverable.
det.getRange('D10').values=[[13]];wb.recalculate();
assert.equal(sum.getRange('F16').values[0][0],expected+laborRate);
det.getRange('D10').values=[[0]];wb.recalculate();
assert.equal(sum.getRange('F16').values[0][0],expected-12*laborRate);
for (const bad of [null,-1]) {
  det.getRange('D10').values=[[bad]];wb.recalculate();
  assert.notEqual(typeof sum.getRange('F16').values[0][0],'number');
}
det.getRange('D10').values=[[12]];wb.recalculate();
assert.equal(sum.getRange('F16').values[0][0],expected);
const errors=await wb.inspect({kind:'match',searchTerm:'#REF!|#DIV/0!|#VALUE!|#NAME\\?|#N/A|#NUM!|#NULL!|#SPILL!|#CALC!',options:{useRegex:true,maxResults:30},maxChars:2000});
console.log(errors.ndjson);
const file=await SpreadsheetFile.exportXlsx(wb);
await file.save(path.join(outDir,'Chi_phi_de_tai.xlsx'));
await fs.writeFile(path.join(qaDir,'budget_data.json'),JSON.stringify({total:expected,groups:groups.map((g,i)=>({...g,total:totals[i]})),costs:costs.map(c=>({...c,amount:c.quantity*c.rate})),days,hours:704},null,2));
for (const [sheetName,range,name] of [
  ['Tong_hop','A1:G29','budget_summary.png'],
  ['Giai_trinh','A1:G25','budget_detail_top.png'],
  ['Giai_trinh','A24:G52','budget_detail_bottom.png'],
]) {
  const im=await wb.render({sheetName,range,scale:1.1,format:'png'});
  await fs.writeFile(path.join(qaDir,name),new Uint8Array(await im.arrayBuffer()));
}
console.log(JSON.stringify({output:path.join(outDir,'Chi_phi_de_tai.xlsx'),total:expected,groups:totals,workdays:days,tests:'quantity change, zero, missing and negative input, restored totals'}));
