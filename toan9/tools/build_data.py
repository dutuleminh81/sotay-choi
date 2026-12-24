import warnings; warnings.filterwarnings("ignore", category=SyntaxWarning)
"""Sinh toan9/data/lessons.js từ toan9/content/ch*.py và kiểm tra dữ liệu.
Chạy: python3 toan9/tools/build_data.py"""
import json, pathlib, re, runpy, sys
ROOT = pathlib.Path(__file__).resolve().parents[1]
CHAPTERS = [
 dict(n=1, code='I', title='Phương trình và hệ hai phương trình bậc nhất hai ẩn', vol=1, strand='ds'),
 dict(n=2, code='II', title='Phương trình và bất phương trình bậc nhất một ẩn', vol=1, strand='ds'),
 dict(n=3, code='III', title='Căn bậc hai và căn bậc ba', vol=1, strand='ds'),
 dict(n=4, code='IV', title='Hệ thức lượng trong tam giác vuông', vol=1, strand='hh'),
 dict(n=5, code='V', title='Đường tròn', vol=1, strand='hh'),
 dict(n=11, code='HĐ1', title='Hoạt động thực hành trải nghiệm (tập 1)', vol=1, strand='hd'),
 dict(n=6, code='VI', title='Hàm số y = ax² (a ≠ 0). Phương trình bậc hai một ẩn', vol=2, strand='ds'),
 dict(n=7, code='VII', title='Tần số và tần số tương đối', vol=2, strand='tk'),
 dict(n=8, code='VIII', title='Xác suất của biến cố trong một số mô hình xác suất đơn giản', vol=2, strand='tk'),
 dict(n=9, code='IX', title='Đường tròn ngoại tiếp và đường tròn nội tiếp', vol=2, strand='hh'),
 dict(n=10, code='X', title='Một số hình khối trong thực tiễn', vol=2, strand='hh'),
 dict(n=12, code='HĐ2', title='Hoạt động thực hành trải nghiệm (tập 2)', vol=2, strand='hd'),
 dict(n=13, code='Ôn', title='Phần cuối sách', vol=2, strand='hd'),
]
GLOSSARY = [
 ('Phương trình bậc nhất hai ẩn','Phương trình dạng ax + by = c với a ≠ 0 hoặc b ≠ 0.','b1'),
 ('Hệ hai phương trình bậc nhất hai ẩn','Hai phương trình bậc nhất hai ẩn cần thỏa mãn cùng lúc.','b1'),
 ('Phương pháp thế','Rút một ẩn từ một phương trình rồi thay vào phương trình còn lại.','b2'),
 ('Phương pháp cộng đại số','Cộng hoặc trừ từng vế hai phương trình để khử một ẩn.','b2'),
 ('Phương trình tích','Phương trình dạng A(x)·B(x) = 0.','b4'),
 ('Điều kiện xác định','Điều kiện của ẩn để mọi mẫu thức khác 0 (hoặc biểu thức dưới căn không âm).','b4'),
 ('Bất đẳng thức','Hệ thức dạng a < b, a > b, a ≤ b hoặc a ≥ b.','b5'),
 ('Bất phương trình bậc nhất một ẩn','Bất phương trình dạng ax + b > 0 (hoặc <, ≥, ≤) với a ≠ 0.','b6'),
 ('Căn bậc hai số học','Căn bậc hai không âm của một số không âm.','b7'),
 ('Trục căn thức ở mẫu','Biến đổi biểu thức để mẫu không còn chứa căn.','b9'),
 ('Căn bậc ba','Số x sao cho x³ = a.','b10'),
 ('Tỉ số lượng giác','Các tỉ số sin, côsin, tang, côtang của góc nhọn.','b11'),
 ('Góc nâng','Góc giữa phương ngang và tia nhìn hướng lên.','b12'),
 ('Góc ở tâm','Góc có đỉnh trùng với tâm đường tròn.','b14'),
 ('Hình quạt tròn','Phần hình tròn giới hạn bởi một cung và hai bán kính đi qua hai đầu cung.','b15'),
 ('Hình vành khuyên','Phần nằm giữa hai đường tròn đồng tâm.','b15'),
 ('Tiếp tuyến','Đường thẳng có đúng một điểm chung với đường tròn.','b16'),
 ('Hai đường tròn tiếp xúc','Hai đường tròn có đúng một điểm chung.','b17'),
 ('Parabol','Đồ thị của hàm số y = ax² (a ≠ 0).','b18'),
 ('Biệt thức','Δ = b² − 4ac, cho biết số nghiệm của phương trình bậc hai.','b19'),
 ('Định lí Viète','Hệ thức giữa tổng, tích hai nghiệm và các hệ số của phương trình bậc hai.','b20'),
 ('Tần số','Số lần một giá trị xuất hiện trong mẫu dữ liệu.','b22'),
 ('Tần số tương đối','Tỉ số giữa tần số và cỡ mẫu, thường viết dưới dạng phần trăm.','b23'),
 ('Tần số ghép nhóm','Số giá trị của mẫu thuộc mỗi nhóm [a; b).','b24'),
 ('Không gian mẫu','Tập hợp mọi kết quả có thể của phép thử.','b25'),
 ('Kết quả thuận lợi','Kết quả làm cho biến cố xảy ra.','b26'),
 ('Góc nội tiếp','Góc có đỉnh nằm trên đường tròn, hai cạnh chứa hai dây của đường tròn.','b27'),
 ('Đường tròn ngoại tiếp tam giác','Đường tròn đi qua ba đỉnh của tam giác.','b28'),
 ('Đường tròn nội tiếp tam giác','Đường tròn tiếp xúc với ba cạnh của tam giác.','b28'),
 ('Tứ giác nội tiếp','Tứ giác có bốn đỉnh nằm trên một đường tròn.','b29'),
 ('Đa giác đều','Đa giác có các cạnh bằng nhau và các góc bằng nhau.','b30'),
 ('Phép quay','Phép biến hình giữ nguyên tâm và quay mọi điểm một góc cho trước.','b30'),
 ('Đường sinh','Đoạn tạo nên mặt xung quanh của hình trụ, hình nón khi quay.','b31'),
 ('Mặt cầu','Bề mặt của hình cầu, gồm các điểm cách tâm một khoảng bằng bán kính.','b32'),
]
sys.path.insert(0, str(ROOT / 'content'))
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
# ---- Ngân hàng 100 câu cho mỗi bài 1–32 (sinh theo mẫu, có đáp án tính sẵn) ----
sys.path.insert(0, str(ROOT / 'content' / 'gen'))
import importlib
GENS, FIXS = {}, {}
for m in ('g9a', 'g9b', 'g9c'):
    mod = importlib.import_module(m)
    for k, v in mod.G.items(): GENS.setdefault(k, []).extend(v)
    FIXS.update(getattr(mod, 'FIX', {}))
from core import Bank
for L in lessons:
    if L['id'] not in GENS: continue
    old = L['ex']
    bank = Bank(int(L['id'][1:]) * 7919); bank.neg = L['chap'] in (1, 2, 3, 6)
    for q in old:
        if q['t'] == 'num': bank._add(bank.sa, 'sa|' + q['q'], q)
    b = bank.fill(GENS[L['id']], fixed_mc=[q for q in old if q['t'] == 'mc'] + FIXS.get(L['id'], []), fixed_tf=[q for q in old if q['t'] == 'tf'])
    L['bank'] = b
    walk(b, L['id'] + '.bank')
    for i, q in enumerate(b['mc']):
        if len(set(q['c'])) != 4: errs.append(f"{L['id']} mc{i}: phương án trùng")
for g in GLOSSARY:
    if g[2] not in ids: errs.append('thuật ngữ trỏ bài không có: ' + g[2])
# '<' ngay trước chữ cái trong $...$ sẽ bị trình duyệt hiểu là thẻ HTML: đổi thành \\lt
def fix_lt(x):
    if isinstance(x, str): return re.sub(r'\$[^$]*\$', lambda m: m.group(0).replace('<', r'\lt '), x)
    if isinstance(x, dict): return {k: fix_lt(v) for k, v in x.items()}
    if isinstance(x, list): return [fix_lt(v) for v in x]
    return x
lessons = fix_lt(lessons)
if errs:
    print('\n'.join(errs)); sys.exit(1)
out = 'window.T8DATA=' + json.dumps(dict(chapters=CHAPTERS, lessons=lessons,
      glossary=[dict(t=a, d=b, l=c) for a, b, c in GLOSSARY]), ensure_ascii=False) + ';\n'
(ROOT / 'data').mkdir(exist_ok=True)
(ROOT / 'data' / 'lessons.js').write_text(out, encoding='utf-8')
print(f'OK: {len(lessons)} mục, {sum(len(l["ex"]) for l in lessons if "bank" not in l) + sum(sum(len(v) for v in l["bank"].values()) for l in lessons if "bank" in l)} câu hỏi')
