import warnings; warnings.filterwarnings("ignore", category=SyntaxWarning)
"""Sinh toan8/data/lessons.js từ toan8/content/ch*.py và kiểm tra dữ liệu.
Chạy: python3 toan8/tools/build_data.py"""
import json, pathlib, re, runpy, sys
ROOT = pathlib.Path(__file__).resolve().parents[1]
CHAPTERS = [
 dict(n=1, code='I', title='Đa thức', vol=1, strand='ds'),
 dict(n=2, code='II', title='Hằng đẳng thức đáng nhớ và ứng dụng', vol=1, strand='ds'),
 dict(n=3, code='III', title='Tứ giác', vol=1, strand='hh'),
 dict(n=4, code='IV', title='Định lí Thalès', vol=1, strand='hh'),
 dict(n=5, code='V', title='Dữ liệu và biểu đồ', vol=1, strand='tk'),
 dict(n=11, code='HĐ1', title='Hoạt động thực hành trải nghiệm (tập 1)', vol=1, strand='hd'),
 dict(n=6, code='VI', title='Phân thức đại số', vol=2, strand='ds'),
 dict(n=7, code='VII', title='Phương trình bậc nhất và hàm số bậc nhất', vol=2, strand='ds'),
 dict(n=8, code='VIII', title='Mở đầu về tính xác suất của biến cố', vol=2, strand='tk'),
 dict(n=9, code='IX', title='Tam giác đồng dạng', vol=2, strand='hh'),
 dict(n=10, code='X', title='Một số hình khối trong thực tiễn', vol=2, strand='hh'),
 dict(n=12, code='HĐ2', title='Hoạt động thực hành trải nghiệm (tập 2)', vol=2, strand='hd'),
 dict(n=13, code='Ôn', title='Phần cuối sách', vol=2, strand='hd'),
]
GLOSSARY = [
 ('Đơn thức','Biểu thức gồm một số, một biến hoặc tích các số và biến.','b1'),
 ('Đa thức','Tổng của những đơn thức.','b2'),
 ('Bậc của đa thức','Bậc cao nhất của các hạng tử trong dạng thu gọn.','b2'),
 ('Hằng đẳng thức','Đẳng thức đúng với mọi giá trị của biến.','b6'),
 ('Nhân tử','Thừa số trong một tích.','b9'),
 ('Tứ giác lồi','Tứ giác luôn nằm về một phía của đường thẳng chứa bất kì cạnh nào.','b10'),
 ('Hình thang cân','Hình thang có hai góc kề một đáy bằng nhau.','b11'),
 ('Hình bình hành','Tứ giác có các cạnh đối song song.','b12'),
 ('Hình chữ nhật','Tứ giác có bốn góc vuông.','b13'),
 ('Hình thoi','Tứ giác có bốn cạnh bằng nhau.','b14'),
 ('Hình vuông','Tứ giác có bốn góc vuông và bốn cạnh bằng nhau.','b14'),
 ('Đường trung bình của tam giác','Đoạn nối trung điểm hai cạnh của tam giác.','b16'),
 ('Dữ liệu định tính','Dữ liệu không biểu diễn bằng số.','b18'),
 ('Dữ liệu định lượng','Dữ liệu biểu diễn bằng số.','b18'),
 ('Phân thức đại số','Biểu thức dạng A/B với A, B là đa thức, B khác 0.','b21'),
 ('Mẫu thức chung','Đa thức chia hết cho mọi mẫu khi quy đồng.','b22'),
 ('Phương trình bậc nhất một ẩn','Phương trình dạng ax + b = 0 với a khác 0.','b25'),
 ('Hàm số','Quy tắc cho mỗi x đúng một giá trị y.','b27'),
 ('Đồ thị hàm số','Tập hợp các điểm (x; f(x)) trên mặt phẳng tọa độ.','b27'),
 ('Hệ số góc','Hệ số a của đường thẳng y = ax + b.','b29'),
 ('Biến cố','Sự kiện liên quan tới kết quả của phép thử.','b30'),
 ('Kết quả thuận lợi','Kết quả làm cho biến cố xảy ra.','b30'),
 ('Xác suất thực nghiệm','Tỉ số giữa số lần biến cố xảy ra và tổng số lần thử.','b32'),
 ('Tỉ số đồng dạng','Tỉ số các cạnh tương ứng của hai tam giác đồng dạng.','b33'),
 ('Hình đồng dạng phối cảnh','Hình vị tự của một hình qua một tâm với tỉ số k > 0.','b37'),
 ('Trung đoạn','Đường cao của mặt bên hình chóp đều kẻ từ đỉnh.','b38'),
]
lessons, errs = [], []
for n in range(1, 12):
    f = ROOT / 'content' / f'ch{n}.py'
    if f.exists(): lessons += runpy.run_path(str(f))['L']
ids = set()
def walk(x, where):
    if isinstance(x, str):
        if re.search(r'[\x00-\x08\x0b\x0c\x0e-\x1f]', x): errs.append(f'{where}: ký tự điều khiển (thiếu r"")')
        if x.count('$') % 2: errs.append(f'{where}: số dấu $ lẻ')
    elif isinstance(x, dict):
        for k, v in x.items(): walk(v, f'{where}.{k}')
    elif isinstance(x, list):
        for i, v in enumerate(x): walk(v, f'{where}[{i}]')
for L in lessons:
    if L['id'] in ids: errs.append('trùng id ' + L['id'])
    ids.add(L['id']); walk(L, L['id'])
    for i, q in enumerate(L['ex']):
        if q['t'] == 'mc' and not (0 <= q['a'] < len(q['c'])): errs.append(f"{L['id']} ex{i}: đáp án ngoài phạm vi")
        if q['t'] == 'num' and not isinstance(q['a'], (int, float)): errs.append(f"{L['id']} ex{i}: đáp số không phải số")
        if q['t'] == 'tf' and not isinstance(q['a'], bool): errs.append(f"{L['id']} ex{i}: đúng/sai")
# ---- Ngân hàng 100 câu cho mỗi bài 1–39 (sinh theo mẫu, có đáp án tính sẵn) ----
sys.path.insert(0, str(ROOT / 'content' / 'gen'))
import importlib
GENS, FIXS = {}, {}
for m in ('g12', 'g345', 'g678', 'g910', 'gx'):
    mod = importlib.import_module(m)
    for k, v in mod.G.items(): GENS.setdefault(k, []).extend(v)
    FIXS.update(getattr(mod, 'FIX', {}))
from core import Bank
for L in lessons:
    if L['id'] not in GENS: continue
    old = L['ex']
    bank = Bank(int(L['id'][1:]) * 7919); bank.neg = L['chap'] in (1, 2, 6, 7)
    for q in old:
        if q['t'] == 'num': bank._add(bank.sa, 'sa|' + q['q'], q)
    b = bank.fill(GENS[L['id']], fixed_mc=[q for q in old if q['t'] == 'mc'] + FIXS.get(L['id'], []), fixed_tf=[q for q in old if q['t'] == 'tf'])
    L['bank'] = b
    walk(b, L['id'] + '.bank')
    for i, q in enumerate(b['mc']):
        if len(set(q['c'])) != 4: errs.append(f"{L['id']} mc{i}: phương án trùng")
for g in GLOSSARY:
    if g[2] not in ids: errs.append('thuật ngữ trỏ bài không có: ' + g[2])
if errs:
    print('\n'.join(errs)); sys.exit(1)
out = 'window.T8DATA=' + json.dumps(dict(chapters=CHAPTERS, lessons=lessons,
      glossary=[dict(t=a, d=b, l=c) for a, b, c in GLOSSARY]), ensure_ascii=False) + ';\n'
(ROOT / 'data').mkdir(exist_ok=True)
(ROOT / 'data' / 'lessons.js').write_text(out, encoding='utf-8')
print(f'OK: {len(lessons)} mục, {sum(len(l["ex"]) for l in lessons if "bank" not in l) + sum(sum(len(v) for v in l["bank"].values()) for l in lessons if "bank" in l)} câu hỏi')
