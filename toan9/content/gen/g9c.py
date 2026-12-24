# Bài 22–32
from util import *
G = {}; g = reg(G)
def fr(a, b): return N(Fr(a, b)) if Fr(a, b).denominator == 1 else r'\dfrac{%d}{%d}' % (Fr(a, b).numerator, Fr(a, b).denominator)
def tb(h, *rows):
    """bảng dạng LaTeX: h, rows là danh sách dòng"""
    n = len(h); return r'\begin{array}{|l|' + 'c|' * (n - 1) + r'}\hline ' + r'\\\hline '.join('&'.join(str(x) for x in w) for w in (h,) + rows) + r'\\\hline\end{array}'
T = lambda s: r'\text{%s}' % s
CTX = [('Số con trong mỗi gia đình', [0, 1, 2, 3], 'gia đình'), ('Điểm kiểm tra', [6, 7, 8, 9, 10], 'học sinh'), ('Số bàn thắng mỗi trận', [0, 1, 2, 3, 4], 'trận'), ('Số quyển sách đọc trong tháng', [1, 2, 3, 4], 'bạn'), ('Số chấm xuất hiện', [1, 2, 3, 4, 5, 6], 'lần gieo'), ('Cỡ giày', [36, 37, 38, 39, 40], 'đôi giày')]
def fq(r, lo=2, hi=12):
    c = r.choice(CTX); return c, [r.randint(lo, hi) for _ in c[1]]
def t22(c, m): return '$' + tb([T(c[0])] + c[1], [T('Tần số')] + m) + '$'
# ---------- Bài 22 ----------
@g('b22')
def _(r):
    c, m = fq(r); return Q('Cho bảng tần số: %s Số %s được khảo sát là' % (t22(c, m), c[2]), sum(m), [len(m), max(m), sum(m) + 2], 'Tổng các tần số.')
@g('b22')
def _(r):
    c, m = fq(r); i = r.randrange(len(m)); return Q('Cho bảng tần số: %s Tần số của giá trị $%d$ là' % (t22(c, m), c[1][i]), m[i], [m[i - 1], c[1][i], sum(m)], 'Đọc cột có giá trị $%d$.' % c[1][i])
@g('b22')
def _(r):
    c, m = fq(r); k = max(m)
    if m.count(k) > 1: return None
    v = c[1][m.index(k)]; return Q('Cho bảng tần số: %s Giá trị có tần số lớn nhất là' % t22(c, m), v, [k, c[1][m.index(min(m))], c[1][m.index(k) - 1]], 'Tần số lớn nhất là $%d$.' % k)
@g('b22')
def _(r):
    n = r.randint(9, 13); d = [r.randint(5, 9) for _ in range(n)]; v = r.choice(d); k = d.count(v); return Q('Điểm của $%d$ bạn: $%s$. Tần số của điểm $%d$ là' % (n, r';\ '.join(map(str, d)), v), k, [k + 1, k - 1, v], 'Đếm số lần xuất hiện của $%d$.' % v)
@g('b22')
def _(r):
    c, m = fq(r); i = r.randrange(1, len(m)); k = sum(m[i:]); return Q('Cho bảng tần số: %s Số %s có giá trị từ $%d$ trở lên là' % (t22(c, m), c[2], c[1][i]), k, [sum(m) - k, m[i], k + 1], '$%s=%d$.' % ('+'.join(map(str, m[i:])), k))
@g('b22')
def _(r):
    c, m = fq(r); n = sum(m); i = r.randrange(len(m)); h = list(m); h[i] = 'x'; return Q('Cho bảng tần số của $%d$ %s: %s Giá trị của $x$ là' % (n, c[2], t22(c, h)), m[i], [m[i] + 1, n - m[i], m[i] + 3], '$x=%d-%d$.' % (n, n - m[i]))
@g('b22')
def _(r):
    c, m = fq(r); i = r.randrange(len(m)); ok = r.random() < .5; v = m[i] if ok else m[i] + r.choice([1, 2, -1]); return S('Trong bảng %s giá trị $%d$ xuất hiện $%d$ lần.' % (t22(c, m), c[1][i], v), ok, 'Tần số của $%d$ là $%d$.' % (c[1][i], m[i]))
@g('b22')
def _(r):
    c, m = CTX[r.choice([0, 1, 2, 3])], None; m = [r.randint(1, 9) for _ in c[1]]; t = sum(a * b for a, b in zip(c[1], m)); n = sum(m)
    if Fr(t, n).denominator not in (1, 2, 4, 5, 10): return None
    return Q('Cho bảng tần số: %s Số trung bình cộng là' % t22(c, m), t / n, [sum(c[1]) / len(c[1]) if len(c[1]) != 4 else 2.2, t / n + .5, t / n - .3], r'$\dfrac{%d}{%d}$.' % (t, n))
@g('b22')
def _(r):
    ws = r.choice([['Đỏ', 'Xanh', 'Vàng', 'Tím'], ['Bóng đá', 'Cầu lông', 'Bơi', 'Cờ vua'], ['Xe đạp', 'Đi bộ', 'Xe buýt', 'Xe máy'], ['Toán', 'Văn', 'Anh', 'Sử']]); m = r.sample(range(3, 16), 4); i = r.randrange(4); j = m.index(max(m)); return A('Bảng lựa chọn của các bạn: $%s$ Lựa chọn có nhiều bạn chọn nhất là' % tb([T('Lựa chọn')] + [T(w) for w in ws], [T('Tần số')] + m), ws[j], [w for w in ws if w != ws[j]], 'Tần số lớn nhất: $%d$.' % m[j])
@g('b22')
def _(r):
    p = r.choice([('Tần số của một giá trị là số lần xuất hiện của giá trị đó trong mẫu dữ liệu', 1), ('Tổng các tần số bằng cỡ mẫu', 1), ('Tần số của một giá trị luôn nhỏ hơn $1$', 0), ('Trong biểu đồ cột tần số, cột cao hơn ứng với tần số lớn hơn', 1), ('Hai giá trị khác nhau không thể có cùng tần số', 0), ('Bảng tần số dùng được cho cả dữ liệu không phải là số', 1), ('Tổng các tần số luôn bằng $100$', 0), ('Biểu đồ đoạn thẳng cũng có thể biểu diễn bảng tần số', 1)])
    return S(p[0] + '.', bool(p[1]), 'Dựa vào định nghĩa tần số và cách vẽ biểu đồ.')
@g('b22')
def _(r):
    c, m = fq(r); i, j = r.sample(range(len(m)), 2)
    if m[i] <= m[j]: return None
    return Q('Trong biểu đồ cột vẽ từ bảng %s cột ứng với $%d$ cao hơn cột ứng với $%d$ số đơn vị tần số là' % (t22(c, m), c[1][i], c[1][j]), m[i] - m[j], [m[i] + m[j], m[i], abs(c[1][i] - c[1][j])], '$%d-%d$.' % (m[i], m[j]))
# ---------- Bài 23 ----------
def pct(r, k, step=5):
    while True:
        a = [r.randint(1, 8) * step for _ in range(k - 1)]; b = 100 - sum(a)
        if b >= step: a.append(b); r.shuffle(a); return a
def rf(r):
    c = r.choice(CTX[:4]); p = pct(r, len(c[1])); n = r.choice([20, 40, 60, 80, 100, 200]); return c, p, n
def t23(c, p): return '$' + tb([T(c[0])] + c[1], [T('Tần số tương đối')] + [str(x) + (PC if x != 'x' else '') for x in p]) + '$'
@g('b23')
def _(r):
    n = r.choice([20, 25, 40, 50, 80, 100, 200]); m = r.randint(1, n - 1); v = m * 100 / n; return Q('Trong $%d$ lần khảo sát, một giá trị xuất hiện $%d$ lần. Tần số tương đối của nó là' % (n, m), v, [m if m != v else v + 5, 100 - v, v / 2], r'$\dfrac{%d}{%d}\cdot100\%%$.' % (m, n), PC)
@g('b23')
def _(r):
    c, p, n = rf(r); i = r.randrange(len(p)); return Q('Cho bảng: %s Khảo sát có $%d$ %s. Tần số của giá trị $%d$ là' % (t23(c, p), n, c[2], c[1][i]), Fr(p[i] * n, 100), [p[i], p[i] * n // 100 + 2, n - p[i] * n // 100], r'$%d\%%\cdot%d$.' % (p[i], n))
@g('b23')
def _(r):
    c, p, n = rf(r); i = r.randrange(len(p)); h = list(p); h[i] = 'x'; return Q('Cho bảng tần số tương đối: %s Giá trị của $x$ là' % t23(c, h), p[i], [100 - p[i], p[i] + 5, p[i] + 10], r'Tổng các tần số tương đối bằng $100\%$.', PC)
@g('b23')
def _(r):
    c, m = r.choice(CTX[:4]), None; p = pct(r, len(c[1])); n = r.choice([20, 40, 60, 100]); m = [x * n // 100 for x in p]; i = r.randrange(len(p)); return Q('Cho bảng tần số: %s Tần số tương đối của giá trị $%d$ là' % (t22(c, m), c[1][i]), p[i], [m[i] if m[i] != p[i] else p[i] + 5, 100 - p[i], p[i] + 5], r'$\dfrac{%d}{%d}\cdot100\%%$.' % (m[i], n), PC)
@g('b23')
def _(r):
    p = r.randint(1, 19) * 5; return Q(r'Trong biểu đồ hình quạt tròn, phần có tần số tương đối $%d\%%$ ứng với hình quạt có số đo cung' % p, p * 3.6, [p, 360 - p * 3.6, p * 1.8], r'$360^\circ\cdot%d\%%$.' % p, DO)
@g('b23')
def _(r):
    p = r.randint(1, 19) * 5; return Q(r'Trong biểu đồ hình quạt tròn, hình quạt có số đo $%s^\circ$ biểu diễn tần số tương đối' % N(p * 3.6), p, [100 - p, p * 3.6 if p * 3.6 < 100 else p / 2, p + 5], r'$\dfrac{%s}{360}\cdot100\%%$.' % N(p * 3.6), PC)
@g('b23')
def _(r):
    n = r.choice([20, 40, 60, 80, 100, 200, 300]); p = r.randint(1, 9) * 5; m = n * p // 100; return Q(r'Giá trị có tần số $%d$ và tần số tương đối $%d\%%$. Cỡ mẫu là' % (m, p), n, [m * p if m * p != n else n + 20, n + 10, n // 2], r'$%d:%d\%%$.' % (m, p))
@g('b23')
def _(r):
    c, p, n = rf(r); i = r.randrange(1, len(p)); k = sum(p[i:]); return Q('Cho bảng: %s Tỉ lệ %s có giá trị từ $%d$ trở lên là' % (t23(c, p), c[2], c[1][i]), k, [100 - k, p[i], k + 5], '$%s=%d$ (phần trăm).' % ('+'.join(map(str, p[i:])), k), PC)
@g('b23')
def _(r):
    n = r.choice([20, 25, 40, 50, 80]); m = r.randint(1, n - 1); ok = r.random() < .5; v = m * 100 / n; return S(r'Giá trị xuất hiện $%d$ lần trong $%d$ lần thì có tần số tương đối $%s\%%$.' % (m, n, N(v if ok else m if m != v else v + 5)), ok, r'$\dfrac{%d}{%d}=%s\%%$.' % (m, n, N(v)))
@g('b23')
def _(r):
    p = r.choice([(r'Tổng các tần số tương đối bằng $100\%$', 1), ('Tần số tương đối bằng tần số chia cho cỡ mẫu', 1), (r'Tần số tương đối có thể lớn hơn $100\%$', 0), ('Biểu đồ hình quạt tròn thích hợp để biểu diễn tần số tương đối', 1), ('Hai mẫu có cùng bảng tần số tương đối thì có cùng cỡ mẫu', 0), (r'Hình quạt ứng với $25\%$ là một phần tư hình tròn', 1), ('Giá trị có tần số lớn nhất cũng có tần số tương đối lớn nhất', 1), (r'Hình quạt ứng với $10\%$ có số đo cung $10^\circ$', 0)])
    return S(p[0] + '.', bool(p[1]), 'Dựa vào công thức $f=\\dfrac mn\\cdot100\\%$.')
@g('b23')
def _(r):
    a, n1, b, n2 = r.randint(8, 30), r.choice([40, 50]), r.randint(8, 30), r.choice([20, 25, 80])
    if b >= n2: return None
    x, y = Fr(a, n1), Fr(b, n2)
    if x == y: return None
    return A('Lớp 9A có $%d/%d$ bạn biết bơi, lớp 9B có $%d/%d$ bạn biết bơi. Lớp có tỉ lệ biết bơi cao hơn là' % (a, n1, b, n2), 'lớp 9A' if x > y else 'lớp 9B', ['lớp 9B' if x > y else 'lớp 9A', 'hai lớp bằng nhau', 'không so sánh được'], r'$%s\%%$ và $%s\%%$.' % (N(float(x * 100)), N(float(y * 100))))
# ---------- Bài 24 ----------
C24 = [('Chiều cao (cm)', 150, 5, 'học sinh'), ('Thời gian chạy (phút)', 4, 2, 'vận động viên'), ('Cân nặng (kg)', 40, 5, 'học sinh'), ('Thời gian đến trường (phút)', 0, 10, 'học sinh'), ('Quãng đường (km)', 0, 20, 'chuyến xe'), ('Tuổi thọ bóng đèn (nghìn giờ)', 2, 1, 'bóng đèn')]
def gg(r):
    c = r.choice(C24); k = r.choice([4, 5]); h = ['[%d;%d)' % (c[1] + i * c[2], c[1] + (i + 1) * c[2]) for i in range(k)]; return c, h, [r.randint(2, 14) for _ in range(k)]
def t24(c, h, m, w='Tần số', u=''): return '$' + tb([T(c[0])] + h, [T(w)] + [str(x) + u for x in m]) + '$'
@g('b24')
def _(r):
    c, h, m = gg(r); return Q('Cho bảng tần số ghép nhóm: %s Cỡ mẫu là' % t24(c, h, m), sum(m), [len(m), sum(m) + 3, max(m)], 'Cộng tần số các nhóm.')
@g('b24')
def _(r):
    c, h, m = gg(r); i = r.randrange(len(m)); return Q('Cho bảng tần số ghép nhóm: %s Tần số của nhóm $%s$ là' % (t24(c, h, m), h[i]), m[i], [m[i - 1], m[i] + 2, sum(m)], 'Đọc đúng cột của nhóm.')
@g('b24')
def _(r):
    c, h, m = gg(r); n = r.choice([20, 40, 50]); p = pct(r, len(h)); m = [x * n // 100 for x in p]
    if any(x * n % 100 for x in p): return None
    i = r.randrange(len(h)); return Q('Cho bảng tần số ghép nhóm: %s Tần số tương đối của nhóm $%s$ là' % (t24(c, h, m), h[i]), p[i], [m[i] if m[i] != p[i] else p[i] + 5, 100 - p[i], p[i] + 5], r'$\dfrac{%d}{%d}\cdot100\%%$.' % (m[i], n), PC)
@g('b24')
def _(r):
    c, h, m = gg(r); i = r.randrange(len(h) - 1); x = c[1] + (i + 1) * c[2]; return A('Bảng dữ liệu ghép thành các nhóm $%s$. Giá trị $%d$ thuộc nhóm' % (', '.join(h), x), D(h[i + 1]), [D(h[i]), 'cả hai nhóm có đầu mút $%d$' % x, 'không thuộc nhóm nào'], r'Nhóm $[a;b)$ gồm các giá trị $x$ với $a\le x<b$.')
@g('b24')
def _(r):
    a, d = r.randint(0, 30) * 5, r.choice([2, 4, 5, 10, 20]); return Q(r'Độ dài của nhóm $[%d;%d)$ là' % (a, a + d), d, [a + d / 2, 2 * d, a + d], '$%d-%d$.' % (a + d, a))
@g('b24')
def _(r):
    a, d = r.randint(0, 30) * 5, r.choice([2, 4, 6, 5, 10, 20]); return Q(r'Giá trị đại diện của nhóm $[%d;%d)$ là' % (a, a + d), a + d / 2, [a, a + d, d], r'$\dfrac{%d+%d}2$.' % (a, a + d))
@g('b24')
def _(r):
    c, h, m = gg(r); i = r.randrange(1, len(h)); k = sum(m[i:]); return Q('Cho bảng: %s Số %s có số liệu từ $%d$ trở lên là' % (t24(c, h, m), c[3], c[1] + i * c[2]), k, [sum(m) - k, m[i], k + 2], '$%s$.' % '+'.join(map(str, m[i:])))
@g('b24')
def _(r):
    c, h, m = gg(r); k = max(m)
    if m.count(k) > 1: return None
    i = m.index(k); return A('Cho bảng: %s Nhóm có tần số lớn nhất là' % t24(c, h, m), D(h[i]), [D(x) for x in h if x != h[i]][:3], 'Tần số lớn nhất là $%d$.' % k)
@g('b24')
def _(r):
    c, h, m = gg(r); i = r.randrange(len(h)); a = c[1] + i * c[2]; x = r.choice([a, a + c[2], a + c[2] / 2]); return S(r'Giá trị $%s$ thuộc nhóm $%s$.' % (N(x), h[i]), a <= x < a + c[2], r'Nhóm $%s$ gồm các giá trị $x$ với $%d\le x<%d$.' % (h[i], a, a + c[2]))
@g('b24')
def _(r):
    c, h, m = gg(r); p = pct(r, len(h)); i = r.randrange(len(h)); q = list(p); q[i] = 'x'
    return Q('Bảng tần số tương đối ghép nhóm: $%s$ Giá trị của $x$ là' % tb([T(c[0])] + h, [T('Tần số tương đối')] + [str(z) + (PC if z != 'x' else '') for z in q]), p[i], [100 - p[i], p[i] + 5, p[i] + 10], r'Tổng bằng $100\%$.', PC)
@g('b24')
def _(r):
    p = r.choice([('Nhóm $[a;b)$ chứa giá trị $a$ nhưng không chứa giá trị $b$', 1), ('Nhóm $[a;b)$ chứa cả $a$ và $b$', 0), ('Biểu đồ tần số tương đối ghép nhóm dạng cột có các cột liền nhau', 1), ('Trong biểu đồ dạng đoạn thẳng, mỗi nhóm được đại diện bởi trung điểm của nhóm', 1), ('Sau khi ghép nhóm ta vẫn biết chính xác từng số liệu ban đầu', 0), (r'Tổng các tần số tương đối của các nhóm bằng $100\%$', 1), ('Nên ghép nhóm khi mẫu có nhiều giá trị khác nhau', 1), ('Một số liệu có thể thuộc hai nhóm cùng lúc', 0)])
    return S(p[0] + '.', bool(p[1]), 'Dựa vào quy ước ghép nhóm nửa khoảng $[a;b)$.')
@g('b24')
def _(r):
    d = r.choice([5, 10, 2, 4]); lo = r.randint(1, 20) * d; k = r.randint(4, 7); hi = lo + k * d - r.randint(1, d - 1); return Q('Mẫu số liệu có giá trị nhỏ nhất $%d$, lớn nhất $%d$. Ghép thành các nhóm độ dài $%d$, bắt đầu từ $%d$. Số nhóm ít nhất cần dùng là' % (lo, hi, d, lo), k, [k - 1, k + 1, k + 2], r'$\dfrac{%d-%d}{%d}$, lấy số nguyên lớn hơn.' % (hi, lo, d))
# ---------- Bài 25 ----------
@g('b25')
def _(r):
    a, b = r.choice([(2, 2), (2, 6), (6, 6), (2, 3), (3, 4), (3, 5), (4, 4), (4, 5), (5, 6), (3, 3), (2, 5), (2, 4), (4, 6), (3, 6), (5, 5)]); w = lambda k: {2: 'tung một đồng xu', 6: 'gieo một con xúc xắc'}.get(k, 'rút một thẻ từ hộp có $%d$ thẻ đánh số khác nhau' % k)
    return Q('Lần lượt %s rồi %s. Số phần tử của không gian mẫu là' % (w(a), w(b)), a * b, [a + b if a + b != a * b else a * b + 2, a * b * 2, a * b - 1], r'$%d\cdot%d$.' % (a, b))
@g('b25')
def _(r):
    n = r.randint(3, 9); return Q('Hộp có $%d$ thẻ khác nhau. Rút lần lượt hai thẻ, không trả lại. Số kết quả có thể (có kể thứ tự) là' % n, n * (n - 1), [n * n, n * (n - 1) // 2, 2 * n], r'$%d\cdot%d$.' % (n, n - 1))
@g('b25')
def _(r):
    n = r.randint(3, 9); return Q('Hộp có $%d$ thẻ khác nhau. Rút một thẻ, ghi số rồi trả lại, sau đó rút tiếp một thẻ. Số kết quả có thể là' % n, n * n, [n * (n - 1), 2 * n, n + 2], r'$%d\cdot%d$.' % (n, n))
@g('b25')
def _(r):
    n = r.randint(3, 10); return Q('Chọn đồng thời hai bạn từ nhóm $%d$ bạn. Số kết quả có thể là' % n, n * (n - 1) // 2, [n * (n - 1), n * n, 2 * n], r'$\dfrac{%d\cdot%d}2$ vì không kể thứ tự.' % (n, n - 1))
@g('b25')
def _(r):
    k = r.randint(2, 12); n = 6 - abs(k - 7); return Q('Gieo đồng thời hai con xúc xắc (xanh, đỏ). Số kết quả có tổng số chấm bằng $%d$ là' % k, n, [n + 1, n - 1, k], 'Liệt kê các cặp $(i;j)$ với $i+j=%d$.' % k)
@g('b25')
def _(r):
    n = r.randint(2, 5); return Q('Tung một đồng xu $%d$ lần liên tiếp. Số phần tử của không gian mẫu là' % n, 2 ** n, [2 * n if 2 * n != 2 ** n else 6, n * n if n * n != 2 ** n else 7, 2 ** n + 2], r'$2^%d$.' % n)
@g('b25')
def _(r):
    a, b = r.randint(2, 6), r.randint(2, 6); return Q('Bạn Lan có $%d$ áo và $%d$ quần khác nhau. Chọn ngẫu nhiên một áo và một quần, số kết quả có thể là' % (a, b), a * b, [a + b if a + b != a * b else a * b + 3, a * b + 2, 2 * a * b], r'$%d\cdot%d$.' % (a, b))
@g('b25')
def _(r):
    L_ = r.choice(['AB', 'ABC', 'MNP', 'XY', 'XYZ']); n = r.randint(2, 4); W = ['(%s;%d)' % (a, i) for a in L_ for i in range(1, n + 1)]; k = r.randrange(len(W)); bad = ['(%s;%d)' % (L_[0], n + 1), '(%d;%s)' % (n, L_[0]), '(%s;%s)' % (L_[0], L_[1])]
    return A('Chọn một chữ cái trong $\\{%s\\}$ rồi một số từ $1$ đến $%d$. Kết quả nào thuộc không gian mẫu?' % (';'.join(L_), n), D(W[k]), [D(b) for b in bad], 'Viết chữ cái trước, số sau.')
@g('b25')
def _(r):
    p = r.choice([('Phép thử ngẫu nhiên là phép thử không biết trước kết quả nhưng biết tất cả các kết quả có thể xảy ra', 1), ('Không gian mẫu là tập hợp tất cả các kết quả có thể của phép thử', 1), ('Không gian mẫu chỉ gồm các kết quả thuận lợi', 0), ('Tung hai đồng xu khác nhau, kết quả (S;N) và (N;S) là hai kết quả khác nhau', 1), ('Gieo hai con xúc xắc có đúng $12$ kết quả có thể', 0), ('Đun nước đến $100^\\circ$C ở điều kiện thường để xem nước có sôi không là phép thử ngẫu nhiên', 0), ('Không gian mẫu thường kí hiệu là $\\Omega$', 1), ('Gieo hai con xúc xắc khác màu, $(1;2)$ và $(2;1)$ là cùng một kết quả', 0)])
    return S(p[0] + '.', bool(p[1]), 'Dựa vào khái niệm phép thử ngẫu nhiên và không gian mẫu.')
@g('b25')
def _(r):
    a, b = r.choice([(2, 6), (6, 6), (3, 4), (4, 5), (3, 5), (5, 6)]); ok = r.random() < .5; return S('Hộp I có $%d$ bi khác nhau, hộp II có $%d$ bi khác nhau. Lấy từ mỗi hộp một bi thì không gian mẫu có $%d$ phần tử.' % (a, b, a * b if ok else a + b), ok, r'$%d\cdot%d=%d$.' % (a, b, a * b))
@g('b25')
def _(r):
    n = r.randint(3, 7); k = r.randint(1, n); return Q('Quay hai vòng tròn, mỗi vòng chia thành $%d$ phần đánh số từ $1$ đến $%d$. Số kết quả mà vòng thứ nhất chỉ vào số $%d$ là' % (n, n, k), n, [n * n, 1, 2 * n], 'Vòng thứ hai có $%d$ khả năng.' % n)
@g('b25')
def _(r):
    n = r.randint(4, 9); return Q('Viết ngẫu nhiên một số có hai chữ số khác nhau lấy từ các chữ số $1,2,\\dots,%d$. Số kết quả có thể là' % n, n * (n - 1), [n * n, n * (n - 1) // 2, 2 * n], r'$%d\cdot%d$.' % (n, n - 1))
# ---------- Bài 26 ----------
def PP(q, a, b, e):  # xác suất a/b (đáp số là phân số)
    v = Fr(a, b); w = [Fr(b - a, b), Fr(a + 1, b), Fr(max(a - 1, 0), b), Fr(a, b + a) if a else Fr(1, 2), Fr(a + 2, b)]
    return Q(q, v, [x for x in w if x != v and 0 < x < 1], e)
@g('b26')
def _(r):
    k = r.randint(2, 12); n = 6 - abs(k - 7); return PP('Gieo hai con xúc xắc cân đối. Xác suất để tổng số chấm bằng $%d$ là' % k, n, 36, r'Có $%d$ kết quả thuận lợi trong $36$ kết quả.' % n)
@g('b26')
def _(r):
    k = r.randint(3, 11); n = sum(1 for a in range(1, 7) for b in range(1, 7) if a + b >= k); return PP('Gieo hai con xúc xắc cân đối. Xác suất để tổng số chấm không nhỏ hơn $%d$ là' % k, n, 36, r'Có $%d$ kết quả thuận lợi.' % n)
@g('b26')
def _(r):
    ev = r.choice([('hai số chấm bằng nhau', lambda a, b: a == b), ('tích hai số chấm là số lẻ', lambda a, b: a * b % 2 == 1), ('hai số chấm hơn kém nhau $1$', lambda a, b: abs(a - b) == 1), ('có ít nhất một mặt $6$ chấm', lambda a, b: 6 in (a, b)), ('không có mặt $1$ chấm', lambda a, b: 1 not in (a, b)), ('cả hai số chấm đều là số nguyên tố', lambda a, b: a in (2, 3, 5) and b in (2, 3, 5)), ('hai số chấm hơn kém nhau $2$', lambda a, b: abs(a - b) == 2), ('tổng số chấm chia hết cho $5$', lambda a, b: (a + b) % 5 == 0), ('tích số chấm bằng $12$', lambda a, b: a * b == 12), ('tích số chấm bằng $6$', lambda a, b: a * b == 6), ('có đúng một mặt $3$ chấm', lambda a, b: (a == 3) != (b == 3)), ('tổng số chấm là số chẵn', lambda a, b: (a + b) % 2 == 0)])
    n = sum(1 for a in range(1, 7) for b in range(1, 7) if ev[1](a, b)); return PP('Gieo hai con xúc xắc cân đối. Xác suất để %s là' % ev[0], n, 36, r'$\dfrac{%d}{36}$.' % n)
@g('b26')
def _(r):
    a, b, c, d = [r.randint(1, 6) for _ in range(4)]; return PP('Hộp I có $%d$ bi đỏ, $%d$ bi xanh; hộp II có $%d$ bi đỏ, $%d$ bi xanh. Lấy ngẫu nhiên từ mỗi hộp một bi. Xác suất cả hai bi đều đỏ là' % (a, b, c, d), a * c, (a + b) * (c + d), r'$\dfrac{%d\cdot%d}{%d\cdot%d}$.' % (a, c, a + b, c + d))
@g('b26')
def _(r):
    a, b, c, d = [r.randint(1, 5) for _ in range(4)]; return PP('Hộp I có $%d$ bi đỏ, $%d$ bi xanh; hộp II có $%d$ bi đỏ, $%d$ bi xanh. Lấy ngẫu nhiên từ mỗi hộp một bi. Xác suất hai bi khác màu là' % (a, b, c, d), a * d + b * c, (a + b) * (c + d), r'Đỏ–xanh: $%d$; xanh–đỏ: $%d$; tổng số kết quả $%d$.' % (a * d, b * c, (a + b) * (c + d)))
@g('b26')
def _(r):
    a, b = r.randint(2, 7), r.randint(2, 7); n = a + b; return PP('Hộp có $%d$ bi trắng và $%d$ bi đen. Lấy lần lượt hai bi, không trả lại. Xác suất cả hai bi đều trắng là' % (a, b), a * (a - 1), n * (n - 1), r'$\dfrac{%d\cdot%d}{%d\cdot%d}$.' % (a, a - 1, n, n - 1))
@g('b26')
def _(r):
    n = r.randint(8, 30); k = r.choice([2, 3, 4, 5]); m = n // k; return PP('Rút ngẫu nhiên một thẻ từ hộp có $%d$ thẻ đánh số từ $1$ đến $%d$. Xác suất rút được số chia hết cho $%d$ là' % (n, n, k), m, n, r'Có $%d$ số chia hết cho $%d$.' % (m, k))
@g('b26')
def _(r):
    n = r.choice([2, 3]); k = r.randint(0, n); m = math.comb(n, k); return PP('Tung đồng xu cân đối $%d$ lần. Xác suất có đúng $%d$ lần xuất hiện mặt ngửa là' % (n, k), m, 2 ** n, r'Có $%d$ kết quả thuận lợi trong $%d$ kết quả.' % (m, 2 ** n)) if n > 2 or k == 1 else None
@g('b26')
def _(r):
    d, v = r.choice([(4, 0.25), (5, .2), (10, .1), (2, .5), (20, .05)]); a = r.randint(1, d - 1); m = r.randint(2, 6); return Q('Hộp có $%d$ quả bóng, trong đó $%d$ quả có thưởng. Lấy ngẫu nhiên một quả. Xác suất trúng thưởng (viết dạng số thập phân) là' % (d * m, a * m), a / d, [1 - a / d, a / d + .05, a * m / 100], r'$\dfrac{%d}{%d}$.' % (a * m, d * m))
@g('b26')
def _(r):
    n = r.randint(3, 8); m = n * n; k = r.randint(1, n); return S(*(lambda ok: ('Quay hai lần một vòng chia đều $%d$ phần đánh số $1$ đến $%d$. Xác suất cả hai lần đều được số $%d$ là $%s$.' % (n, n, k, fr(1, m) if ok else fr(2, n)), ok, r'Có $1$ kết quả thuận lợi trong $%d$.' % m))(r.random() < .5))
@g('b26')
def _(r):
    a, b = r.randint(2, 9), r.randint(2, 9); ok = r.random() < .5; w = fr(a, a + b) if ok else fr(a, b); return S('Hộp có $%d$ bi đỏ và $%d$ bi vàng cùng kích thước. Lấy ngẫu nhiên một bi, xác suất được bi đỏ là $%s$.' % (a, b, w), ok, r'$\dfrac{%d}{%d}$.' % (a, a + b))
@g('b26')
def _(r):
    n, k = r.choice([100, 200, 300, 500, 600]), r.choice([2, 4, 5, 10]); return Q('Xác suất của biến cố $E$ là $\\dfrac1{%d}$. Thực hiện phép thử $%d$ lần, số lần $E$ xảy ra khoảng' % (k, n), n // k, [n // k + 10, n - n // k if k > 2 else n, k], r'$%d\cdot\dfrac1{%d}$.' % (n, k))
@g('b26')
def _(r):
    n = r.randint(4, 7); B = [(a, b) for a in range(1, n + 1) for b in range(1, n + 1) if a != b]; ev = r.choice([('là số chẵn', lambda a, b: b % 2 == 0), ('lớn hơn $%d$' % (n * 10), lambda a, b: a == n), ('chia hết cho $3$', lambda a, b: (a + b) % 3 == 0), ('có chữ số hàng chục nhỏ hơn hàng đơn vị', lambda a, b: a < b)]); m = sum(1 for x in B if ev[1](*x)); return PP('Lập ngẫu nhiên số có hai chữ số khác nhau từ các chữ số $1,\\dots,%d$. Xác suất số đó %s là' % (n, ev[0]), m, len(B), r'Có $%d$ số thuận lợi trong $%d$ số.' % (m, len(B)))
# ---------- Bài 27 ----------
@g('b27')
def _(r):
    d = r.randint(10, 85); k = r.random() < .5; return Q(r'Trong $(O)$, góc nội tiếp $\widehat{ACB}$ và góc ở tâm $\widehat{AOB}$ cùng chắn cung nhỏ $AB$. Biết $\widehat{%s}=%d^\circ$. Số đo $\widehat{%s}$ là' % (('AOB', 2 * d, 'ACB') if k else ('ACB', d, 'AOB')), d if k else 2 * d, [2 * d if k else d, 4 * d if k else d / 2, 180 - d if k else 180 - 2 * d if d != 45 else 60], 'Góc nội tiếp bằng nửa góc ở tâm cùng chắn cung.', DO)
@g('b27')
def _(r):
    d = r.randint(20, 170); return Q(r'Góc nội tiếp chắn cung có số đo $%d^\circ$ thì có số đo' % d, d / 2, [d, 2 * d, 180 - d if d != 120 else 70], r'$\dfrac{%d^\circ}2$.' % d, DO)
@g('b27')
def _(r):
    d = r.randint(12, 78); return Q(r'$AB$ là đường kính của $(O)$, $C$ thuộc đường tròn, $\widehat{ABC}=%d^\circ$. Số đo $\widehat{BAC}$ là' % d, 90 - d, [d, 180 - d, 2 * d], r'$\widehat{ACB}=90^\circ$.', DO)
@g('b27')
def _(r):
    a, b, c = r.choice(PYT); return Q(r'$AB$ là đường kính của $(O)$, $C$ thuộc đường tròn, $AC=%d$ cm, $BC=%d$ cm. Bán kính đường tròn (cm) là' % (a, b), c / 2, [c, (a + b) / 2, b], r'Tam giác $ABC$ vuông tại $C$, $AB=%d$ cm.' % c)
@g('b27')
def _(r):
    d = r.randint(15, 80); return Q(r'Bốn điểm $A,B,C,D$ thuộc $(O)$, $C$ và $D$ nằm cùng một phía đối với $AB$. Biết $\widehat{ACB}=%d^\circ$. Số đo $\widehat{ADB}$ là' % d, d, [2 * d, 180 - d, 90 - d], 'Hai góc nội tiếp cùng chắn một cung.', DO)
@g('b27')
def _(r):
    a, b = r.randint(20, 80), r.randint(20, 80); return Q(r'Tam giác $ABC$ nội tiếp $(O)$ có $\widehat B=%d^\circ$, $\widehat C=%d^\circ$. Số đo cung $BC$ không chứa $A$ là' % (a, b), 2 * (180 - a - b), [180 - a - b, a + b, 2 * a], r'$\widehat A=%d^\circ$.' % (180 - a - b), DO)
@g('b27')
def _(r):
    d = r.randint(10, 80); return Q(r'Tam giác $ABC$ nhọn nội tiếp $(O)$, $\widehat{OBC}=%d^\circ$. Số đo $\widehat{BAC}$ là' % d, 90 - d, [d, 180 - 2 * d, 180 - d], r'$\widehat{BOC}=%d^\circ$.' % (180 - 2 * d), DO)
@g('b27')
def _(r):
    p = r.choice([('Góc nội tiếp chắn nửa đường tròn là góc vuông', 1), ('Hai góc nội tiếp cùng chắn một cung thì bằng nhau', 1), ('Góc nội tiếp bằng hai lần góc ở tâm cùng chắn một cung', 0), ('Góc có đỉnh nằm trên đường tròn luôn là góc nội tiếp', 0), ('Hai góc nội tiếp bằng nhau của một đường tròn chắn hai cung bằng nhau', 1), ('Số đo góc nội tiếp bằng nửa số đo cung bị chắn', 1), ('Góc nội tiếp chắn cung lớn hơn nửa đường tròn là góc nhọn', 0), ('Góc nội tiếp chắn cung nhỏ là góc nhọn', 1)])
    return S(p[0] + '.', bool(p[1]), 'Góc nội tiếp: đỉnh nằm trên đường tròn, hai cạnh chứa hai dây; số đo bằng nửa cung bị chắn.')
@g('b27')
def _(r):
    d = r.randint(20, 170); ok = r.random() < .5; return S(r'Góc nội tiếp chắn cung $%d^\circ$ có số đo $%s^\circ$.' % (d, N(d / 2 if ok else d)), ok, 'Bằng nửa số đo cung bị chắn.')
@g('b27')
def _(r):
    n = r.choice([5, 6, 8, 9, 10, 12, 18]); k = r.randint(1, 3); return Q(r'Chia đường tròn thành $%d$ cung bằng nhau. Góc nội tiếp chắn $%d$ cung liên tiếp có số đo' % (n, k), 180 * k / n, [360 * k / n, 90 * k / n, 180 / n * (k + 1)], r'Cung bị chắn: $%s^\circ$.' % N(360 * k / n), DO)
@g('b27')
def _(r):
    R = r.randint(2, 15); t = r.choice([(30, R, 60), (90, 2 * R, 180)]); return Q(r'Trong đường tròn bán kính $%d$ cm, góc nội tiếp $\widehat{ACB}=%d^\circ$. Độ dài dây $AB$ (cm) là' % (R, t[0]), t[1], [t[1] + 1, 3 * R, R if t[0] == 90 else 2 * R], r'$\widehat{AOB}=%d^\circ$.' % t[2])
@g('b27')
def _(r):
    a, b = r.randint(20, 70), r.randint(20, 70); return Q(r'Hai dây $AC$ và $BD$ của $(O)$ cắt nhau tại $I$ nằm trong đường tròn. Biết $\widehat{CAD}=%d^\circ$, $\widehat{ADB}=%d^\circ$. Số đo $\widehat{AIB}$ là' % (a, b), a + b, [180 - a - b if a + b != 90 else 80, 2 * (a + b), abs(a - b) if a != b else a], r'Góc ngoài của tam giác $AID$ tại $I$: $\widehat{IAD}+\widehat{IDA}$.', DO)
# ---------- Bài 28 ----------
@g('b28')
def _(r):
    a, b, c = r.choice(PYT); return Q(r'Tam giác vuông có hai cạnh góc vuông $%d$ cm và $%d$ cm. Bán kính đường tròn ngoại tiếp (cm) là' % (a, b), c / 2, [c, (a + b - c) / 2, (a + b) / 2], r'Bằng nửa cạnh huyền $%d$ cm.' % c)
@g('b28')
def _(r):
    a, b, c = r.choice(PYT); v = (a + b - c) // 2; return Q(r'Tam giác vuông có ba cạnh $%d,%d,%d$ (cm). Bán kính đường tròn nội tiếp (cm) là' % (a, b, c), v, [c / 2, a + b - c, v + 1], r'$r=\dfrac{2S}{P}=\dfrac{%d}{%d}$.' % (a * b, a + b + c))
@g('b28')
def _(r):
    k = r.randint(1, 12); t = r.random() < .5; return A(r'Tam giác đều cạnh $%d$ cm có bán kính đường tròn %s là' % (6 * k, 'ngoại tiếp' if t else 'nội tiếp'), '$%s$ cm' % rt(2 * k if t else k, 3), ['$%s$ cm' % rt(k if t else 2 * k, 3), '$%s$ cm' % rt(3 * k, 3), '$%d$ cm' % (3 * k)], r'$R=\dfrac{a\sqrt3}3$, $r=\dfrac{a\sqrt3}6$.')
@g('b28')
def _(r):
    k = r.randint(2, 20); t = r.random() < .5; return Q(r'Tam giác đều có bán kính đường tròn %s bằng $%d$ cm. Bán kính đường tròn %s (cm) là' % (('ngoại tiếp', 2 * k, 'nội tiếp') if t else ('nội tiếp', k, 'ngoại tiếp')), k if t else 2 * k, [2 * k if t else k, 4 * k if t else 3 * k, k + 1 if t else 2 * k + 1], 'Với tam giác đều: $R=2r$.')
@g('b28')
def _(r):
    P = r.randint(6, 30) * 2; q = r.randint(1, 5); return Q(r'Tam giác có chu vi $%d$ cm, bán kính đường tròn nội tiếp $%d$ cm. Diện tích (cm²) là' % (P, q), P * q // 2, [P * q, P + q, P * q // 4 if P * q % 4 == 0 else P * q // 2 + 2], r'$S=\dfrac12Pr$.')
@g('b28')
def _(r):
    P = r.randint(6, 30) * 2; q = r.randint(1, 6); return Q(r'Tam giác có diện tích $%d$ cm² và chu vi $%d$ cm. Bán kính đường tròn nội tiếp (cm) là' % (P * q // 2, P), q, [2 * q, q / 2, q + 1], r'$r=\dfrac{2S}P$.')
@g('b28')
def _(r):
    d = r.randint(20, 80); return Q(r'$I$ là tâm đường tròn nội tiếp tam giác $ABC$, $\widehat A=%d^\circ$. Số đo $\widehat{BIC}$ là' % (2 * d - 20 if 2 * d - 20 > 10 else 40), 90 + (2 * d - 20 if 2 * d - 20 > 10 else 40) / 2, [180 - (2 * d - 20 if 2 * d - 20 > 10 else 40), 2 * (2 * d - 20 if 2 * d - 20 > 10 else 40), 90], r'$\widehat{BIC}=90^\circ+\dfrac{\widehat A}2$.', DO)
@g('b28')
def _(r):
    d = r.randint(20, 85); return Q(r'$O$ là tâm đường tròn ngoại tiếp tam giác nhọn $ABC$, $\widehat A=%d^\circ$. Số đo $\widehat{BOC}$ là' % d, 2 * d, [d, 90 + d / 2, 180 - d if d != 60 else 100], 'Góc ở tâm gấp đôi góc nội tiếp.', DO)
@g('b28')
def _(r):
    p = r.choice([('Tâm đường tròn ngoại tiếp tam giác là giao điểm ba đường trung trực', 1), ('Tâm đường tròn nội tiếp tam giác là giao điểm ba đường phân giác', 1), ('Tâm đường tròn ngoại tiếp tam giác là giao điểm ba đường phân giác', 0), ('Tâm đường tròn ngoại tiếp luôn nằm trong tam giác', 0), ('Tâm đường tròn nội tiếp luôn nằm trong tam giác', 1), ('Tâm đường tròn ngoại tiếp tam giác vuông là trung điểm cạnh huyền', 1), ('Tâm đường tròn nội tiếp cách đều ba đỉnh của tam giác', 0), ('Trong tam giác đều, tâm đường tròn nội tiếp và ngoại tiếp trùng nhau', 1), ('Mỗi tam giác có đúng một đường tròn ngoại tiếp', 1)])
    return S(p[0] + '.', bool(p[1]), 'Ngoại tiếp: trung trực, cách đều ba đỉnh. Nội tiếp: phân giác, cách đều ba cạnh.')
@g('b28')
def _(r):
    a, b, c = r.choice(PYT); ok = r.random() < .5; return S(r'Tam giác có ba cạnh $%d,%d,%d$ có bán kính đường tròn ngoại tiếp bằng $%s$.' % (a, b, c, N(c / 2 if ok else c)), ok, r'$%d^2+%d^2=%d^2$: tam giác vuông, $R=\dfrac{%d}2$.' % (a, b, c, c))
@g('b28')
def _(r):
    b, h, l = r.choice([(6, 4, 5), (8, 3, 5), (12, 8, 10), (10, 12, 13), (16, 6, 10), (24, 5, 13), (16, 15, 17), (18, 12, 15)]); v = Fr(b * h, b + 2 * l); return Q(r'Tam giác cân có đáy $%d$ cm, cạnh bên $%d$ cm. Bán kính đường tròn nội tiếp là bao nhiêu xentimét?' % (b, l), v, [h, Fr(b * h, 2 * (b + 2 * l)), v + 1], r'Đường cao $%d$ cm, $r=\dfrac{2S}P=\dfrac{%d}{%d}$.' % (h, b * h, b + 2 * l)) 
@g('b28')
def _(r):
    a, b, c = r.choice(PYT[:9]); k = r.randint(1, 2); return A(r'Khu đất hình tam giác vuông có hai cạnh góc vuông $%d$ m, $%d$ m. Vị trí đặt cột đèn cách đều ba đỉnh là' % (a, b), 'trung điểm cạnh huyền', ['đỉnh góc vuông', 'giao điểm ba đường phân giác', 'trọng tâm tam giác'], r'Khoảng cách đến mỗi đỉnh là $%s$ m.' % N(c / 2))
# ---------- Bài 29 ----------
@g('b29')
def _(r):
    d = r.randint(30, 150)
    if d == 90: return None
    k = r.choice([('A', 'C'), ('C', 'A'), ('B', 'D'), ('D', 'B')]); return Q(r'Tứ giác $ABCD$ nội tiếp đường tròn, $\widehat %s=%d^\circ$. Số đo $\widehat %s$ là' % (k[0], d, k[1]), 180 - d, [d, 360 - d, abs(90 - d)], r'Tổng hai góc đối bằng $180^\circ$.', DO)
@g('b29')
def _(r):
    a, b = r.randint(50, 130), r.randint(50, 130)
    if a == b or 90 in (a, b): return None
    return Q(r'Tứ giác nội tiếp $ABCD$ có $\widehat A=%d^\circ$, $\widehat B=%d^\circ$. Giá trị $\widehat C+2\widehat D$ là' % (a, b), 180 - a + 2 * (180 - b), [360 - a - b, a + 2 * b, 180 - b + 2 * (180 - a)], r'$\widehat C=%d^\circ$, $\widehat D=%d^\circ$.' % (180 - a, 180 - b), DO)
@g('b29')
def _(r):
    a = r.randint(55, 125); k = r.random() < .5; b = 180 - a if k else 180 - a + r.choice([5, 10, -10, -5]); return S(r'Tứ giác $ABCD$ có $\widehat A=%d^\circ$, $\widehat C=%d^\circ$. Tứ giác này %s' % (a, b, 'có thể nội tiếp đường tròn.'), k, r'$\widehat A+\widehat C=%d^\circ$.' % (a + b))
@g('b29')
def _(r):
    a, b, c = r.choice(PYT); return Q(r'Hình chữ nhật có hai kích thước $%d$ cm và $%d$ cm. Đường kính đường tròn ngoại tiếp (cm) là' % (a, b), c, [c / 2, a + b, b], r'Bằng đường chéo $\sqrt{%d^2+%d^2}$.' % (a, b))
@g('b29')
def _(r):
    k = r.randint(1, 15); return A(r'Hình vuông cạnh $%d$ cm có bán kính đường tròn ngoại tiếp là' % (2 * k), '$%s$ cm' % rt(k, 2), ['$%s$ cm' % rt(2 * k, 2), '$%d$ cm' % k, '$%d$ cm' % (2 * k)], r'$R=\dfrac{a\sqrt2}2$.')
@g('b29')
def _(r):
    d = r.randint(50, 130)
    if d == 90: return None
    return Q(r'Tứ giác $ABCD$ nội tiếp đường tròn, $\widehat{A}=%d^\circ$. Góc ngoài tại đỉnh $C$ có số đo' % d, d, [180 - d, 2 * d, abs(90 - d)], r'Góc ngoài tại một đỉnh bằng góc trong ở đỉnh đối diện.', DO)
@g('b29')
def _(r):
    x = r.randint(10, 35); m = r.randint(2, 4); 
    if 180 % (m + 1): return None
    v = 180 // (m + 1); return Q(r'Tứ giác nội tiếp $ABCD$ có $\widehat %s=%d\widehat %s$. Số đo $\widehat %s$ là' % (*(('A', m, 'C', 'C') if x % 2 else ('B', m, 'D', 'D')),), v, [180 - v, v / 2, v + 10], r'$%d\widehat{X}=180^\circ$ với $X$ là góc nhỏ.' % (m + 1), DO)
@g('b29')
def _(r):
    a, b = r.randint(20, 70), r.randint(20, 70)
    if a + b >= 150: return None
    return Q(r'Tứ giác $ABCD$ nội tiếp đường tròn, $\widehat{DAC}=%d^\circ$, $\widehat{ACD}=%d^\circ$. Số đo $\widehat{ABC}$ là' % (a, b), a + b, [180 - a - b, a, 90], r'$\widehat{ADC}=%d^\circ$, hai góc đối bù nhau.' % (180 - a - b), DO)
@g('b29')
def _(r):
    d = r.randint(40, 150); return Q(r'Tứ giác $ABCD$ nội tiếp $(O)$, $\widehat{BOD}=%d^\circ$ (góc ở tâm chắn cung nhỏ $BD$), $A$ thuộc cung lớn $BD$. Số đo $\widehat{BCD}$ là' % d, 180 - d / 2, [d / 2, 180 - d if d != 120 else 70, d], r'$\widehat{BAD}=%s^\circ$.' % N(d / 2), DO)
@g('b29')
def _(r):
    p = r.choice([('Mọi hình chữ nhật đều nội tiếp được đường tròn', 1), ('Mọi hình thoi đều nội tiếp được đường tròn', 0), ('Hình thang cân nội tiếp được đường tròn', 1), (r'Tổng hai góc đối của tứ giác nội tiếp bằng $180^\circ$', 1), (r'Tổng hai góc kề một cạnh của tứ giác nội tiếp luôn bằng $180^\circ$', 0), ('Tâm đường tròn ngoại tiếp hình vuông là giao điểm hai đường chéo', 1), ('Mọi tứ giác đều có đường tròn ngoại tiếp', 0), ('Hình bình hành nội tiếp được đường tròn thì là hình chữ nhật', 1)])
    return S(p[0] + '.', bool(p[1]), r'Tứ giác nội tiếp có tổng hai góc đối bằng $180^\circ$.')
@g('b29')
def _(r):
    d = r.randint(20, 80); return Q(r'Từ $M$ nằm ngoài $(O)$ kẻ hai tiếp tuyến $MA,MB$. Tứ giác $MAOB$ nội tiếp đường tròn đường kính $MO$. Biết $\widehat{AMB}=%d^\circ$, số đo $\widehat{AOB}$ là' % d, 180 - d, [d, 2 * d, 90 - d], r'Hai góc đối bù nhau.', DO)
@g('b29')
def _(r):
    a = r.randint(3, 9); b = r.randint(2, 8); k = r.randint(1, 3); q = [(a, b, 'A', 'C')][0]
    if 180 % (a + b) or a == b or gcd(a, b) > 1: return None
    v = 180 // (a + b) * a; return Q(r'Tứ giác nội tiếp $ABCD$ có $\widehat A:\widehat C=%d:%d$. Số đo $\widehat A$ là' % (a, b), v, [180 - v, v / 2, v + 10], r'$180^\circ:%d\cdot%d$.' % (a + b, a), DO)
# ---------- Bài 30 ----------
NM = {3: 'tam giác đều', 4: 'hình vuông', 5: 'ngũ giác đều', 6: 'lục giác đều', 8: 'bát giác đều', 9: 'đa giác đều $9$ cạnh', 10: 'đa giác đều $10$ cạnh', 12: 'đa giác đều $12$ cạnh', 15: 'đa giác đều $15$ cạnh', 18: 'đa giác đều $18$ cạnh', 20: 'đa giác đều $20$ cạnh', 24: 'đa giác đều $24$ cạnh', 36: 'đa giác đều $36$ cạnh'}
@g('b30')
def _(r):
    n = r.choice(list(NM)); return Q('Số đo mỗi góc của %s là' % NM[n], Fr(180 * (n - 2), n), [360 // n, 180 * (n - 2) // n + 12, 180 * (n - 2) // n - 15], r'$\dfrac{(%d-2)\cdot180^\circ}{%d}$.' % (n, n), DO)
@g('b30')
def _(r):
    n = r.choice(list(NM)); return Q('Số đo góc ở tâm chắn một cạnh của %s là' % NM[n], 360 // n, [180 * (n - 2) // n if n != 4 else 45, 180 // n, 360 // n + 5], r'$360^\circ:%d$.' % n, DO)
@g('b30')
def _(r):
    n = r.choice(list(NM)); v = 180 * (n - 2) // n; return Q(r'Đa giác đều có mỗi góc bằng $%d^\circ$. Số cạnh là' % v, n, [n + 1, n - 1, n + 2], r'Góc ngoài $%d^\circ$, $360:%d$.' % (180 - v, 180 - v))
@g('b30')
def _(r):
    k = r.randint(2, 30); t = r.random() < .5; return Q('Lục giác đều nội tiếp đường tròn bán kính $%d$ cm có %s (cm) là' % (k, 'cạnh' if t else 'chu vi'), k if t else 6 * k, [2 * k if t else 3 * k, k + 1 if t else 12 * k, k + 2 if t else 5 * k], 'Cạnh lục giác đều bằng bán kính đường tròn ngoại tiếp.')
@g('b30')
def _(r):
    n = r.choice(list(NM)); return Q('Tổng số đo các góc của %s là' % NM[n], 180 * (n - 2), [180 * n, 180 * (n - 1), 360 if n != 4 else 720], r'$(%d-2)\cdot180^\circ$.' % n, DO)
@g('b30')
def _(r):
    n = r.choice(list(NM)); m = r.randint(1, 4); a = 360 * m / n; k = r.random() < .5; b = a if k else a + r.choice([7, 11, 13]); return S(r'Phép quay thuận chiều $%s^\circ$ quanh tâm biến %s thành chính nó.' % (N(b), NM[n]), k, r'Góc quay phải là bội của $%d^\circ$.' % (360 // n))
@g('b30')
def _(r):
    n = r.choice([4, 5, 6, 8, 9, 10, 12]); return Q('Góc quay nhỏ nhất (thuận chiều, lớn hơn $0^\\circ$) quanh tâm để %s trùng với chính nó là' % NM[n], 360 // n, [180 // n, 180, 720 // n], r'$360^\circ:%d$.' % n, DO)
@g('b30')
def _(r):
    n, a = r.choice([3, 4, 5, 6, 8, 10, 12]), r.randint(2, 20); return Q('Chu vi của %s cạnh $%d$ cm (cm) là' % (NM[n], a), n * a, [n + a, n * a + a, (n - 1) * a], r'$%d\cdot%d$.' % (n, a))
@g('b30')
def _(r):
    n = r.choice([5, 6, 8, 9, 10, 12]); k = r.randint(1, n // 2); d = 360 * k // n; return Q(r'%s $A_1A_2\dots A_{%d}$ tâm $O$ (đánh số theo chiều thuận). Phép quay thuận chiều tâm $O$ biến $A_1$ thành $A_{%d}$ có góc quay' % (NM[n][0].upper() + NM[n][1:], n, k + 1), 360 * k / n, [360 * (k + 1) / n, 180 * k / n, 360 - 360 * k / n if 2 * k != n else 90], r'$%d\cdot\dfrac{360^\circ}{%d}$.' % (k, n), DO)
@g('b30')
def _(r):
    p = r.choice([('Đa giác đều có tất cả các cạnh bằng nhau và các góc bằng nhau', 1), ('Hình thoi là đa giác đều', 0), ('Hình chữ nhật là đa giác đều', 0), ('Hình vuông là đa giác đều', 1), ('Các đỉnh của đa giác đều cùng thuộc một đường tròn', 1), ('Đa giác có các cạnh bằng nhau thì luôn là đa giác đều', 0), ('Phép quay giữ nguyên khoảng cách từ tâm quay đến điểm được quay', 1), (r'Phép quay $180^\circ$ biến tam giác đều thành chính nó', 0), (r'Phép quay $360^\circ$ giữ nguyên mọi điểm', 1)])
    return S(p[0] + '.', bool(p[1]), 'Dựa vào định nghĩa đa giác đều và phép quay.')
@g('b30')
def _(r):
    k = r.randint(1, 10); return A(r'Lục giác đều cạnh $%d$ cm có diện tích là' % (2 * k), '$%s$ cm²' % rt(6 * k * k, 3), ['$%s$ cm²' % rt(3 * k * k, 3), '$%s$ cm²' % rt(12 * k * k, 3), '$%d$ cm²' % (6 * k * k)], r'Gồm $6$ tam giác đều cạnh $%d$ cm.' % (2 * k))
@g('b30')
def _(r):
    x, y = nz(r, -8, 8), nz(r, -8, 8); f = lambda a, b: '$(%s;%s)$' % (N(a), N(b)); return A(r'Trong mặt phẳng tọa độ, phép quay $180^\circ$ tâm $O$ biến $A(%s;%s)$ thành điểm' % (N(x), N(y)), f(-x, -y), [f(-x, y), f(x, -y), f(y, x)], 'Điểm đối xứng qua $O$.')
# ---------- Bài 31 ----------
P_ = lambda v: term(v, r'\pi', True)
def V3(q, v, w, u, e): return A(q, '$%s$ %s' % (P_(v), u), ['$%s$ %s' % (P_(x), u) for x in w if x != v and x > 0], e)
@g('b31')
def _(r):
    a, h = r.randint(2, 12), r.randint(2, 20); return V3('Hình trụ có bán kính đáy $%d$ cm, chiều cao $%d$ cm. Thể tích là' % (a, h), a * a * h, [2 * a * h, a * h, 2 * a * a * h, a * a * h + h], 'cm³', r'$V=\pi\cdot%d^2\cdot%d$.' % (a, h))
@g('b31')
def _(r):
    a, h = r.randint(2, 12), r.randint(2, 20); return V3('Hình trụ có bán kính đáy $%d$ cm, chiều cao $%d$ cm. Diện tích xung quanh là' % (a, h), 2 * a * h, [a * h, a * a * h, 2 * a * h + 2 * a * a, 4 * a * h], 'cm²', r'$S_{xq}=2\pi\cdot%d\cdot%d$.' % (a, h))
@g('b31')
def _(r):
    a, h = r.randint(1, 10), r.randint(1, 12) * 3; return V3('Hình nón có bán kính đáy $%d$ cm, chiều cao $%d$ cm. Thể tích là' % (a, h), a * a * h // 3, [a * a * h, a * h, a * a * h // 3 * 2, a * h // 3 + 1], 'cm³', r'$V=\dfrac13\pi\cdot%d^2\cdot%d$.' % (a, h))
@g('b31')
def _(r):
    a, b, c = r.choice(PYT); return V3('Hình nón có bán kính đáy $%d$ cm, đường sinh $%d$ cm. Diện tích xung quanh là' % (a, c), a * c, [2 * a * c, a * b, a * a * c, a * c + a * a], 'cm²', r'$S_{xq}=\pi\cdot%d\cdot%d$.' % (a, c))
@g('b31')
def _(r):
    a, b, c = r.choice(PYT); k = r.randint(0, 2); X = [('bán kính đáy $%d$ cm, chiều cao $%d$ cm' % (a, b), 'đường sinh', c, a + b), ('bán kính đáy $%d$ cm, đường sinh $%d$ cm' % (a, c), 'chiều cao', b, c - a), ('chiều cao $%d$ cm, đường sinh $%d$ cm' % (b, c), 'bán kính đáy', a, c - b)][k]; return Q('Hình nón có %s. Độ dài %s (cm) là' % X[:2], X[2], [X[3], X[2] + 1, X[2] + 3], '$l^2=r^2+h^2$.')
@g('b31')
def _(r):
    a, h = r.randint(2, 10), r.randint(5, 30); v = rd(3.14 * a * a * h, 1); return Q(r'Lấy $\pi\approx3{,}14$. Bể nước hình trụ có bán kính đáy $%d$ dm, chiều cao $%d$ dm chứa được nhiều nhất số lít nước (làm tròn đến hàng phần mười) là' % (a, h), v, [rd(v / 3), rd(2 * 3.14 * a * h), rd(2 * v)], r'$3{,}14\cdot%d^2\cdot%d$ dm³.' % (a, h))
@g('b31')
def _(r):
    a, h = r.randint(2, 10), r.randint(2, 15); return Q(r'Hình trụ có bán kính đáy $%d$ cm, thể tích $%s$ cm³. Chiều cao (cm) là' % (a, P_(a * a * h)), h, [a * h, 3 * h, h + 1], r'$h=\dfrac{V}{\pi r^2}$.')
@g('b31')
def _(r):
    v = r.randint(3, 60) * 3; t = r.random() < .5; return Q('Hình trụ và hình nón có cùng đáy, cùng chiều cao. Thể tích hình %s là $%d$ cm³. Thể tích hình %s (cm³) là' % (('trụ', v, 'nón') if t else ('nón', v, 'trụ')), v // 3 if t else 3 * v, [3 * v if t else v // 3, v, 2 * v], r'$V_{nón}=\dfrac13V_{trụ}$.'.replace('nón', r'\text{nón}').replace('trụ', r'\text{trụ}'))
@g('b31')
def _(r):
    a, h = r.randint(2, 12), r.randint(2, 20); return V3('Quay hình chữ nhật $ABCD$ quanh cạnh $AB=%d$ cm, biết $BC=%d$ cm. Khối trụ tạo thành có thể tích' % (h, a), a * a * h, [a * h * h if h != a else a * h, 2 * a * h, a * a * h + a], 'cm³', r'$r=%d$, $h=%d$.' % (a, h))
@g('b31')
def _(r):
    a, h = r.randint(2, 9), r.randint(2, 15); return V3('Diện tích toàn phần của hình trụ có bán kính đáy $%d$ cm, chiều cao $%d$ cm là' % (a, h), 2 * a * h + 2 * a * a, [2 * a * h, 2 * a * h + a * a, a * h + a * a, 2 * a * h + 4 * a * a], 'cm²', r'$2\pi rh+2\pi r^2$.')
@g('b31')
def _(r):
    p = r.choice([('Khi quay tam giác vuông quanh một cạnh góc vuông ta được hình nón', 1), ('Khi quay hình chữ nhật quanh một cạnh ta được hình trụ', 1), ('Hình trụ có hai đáy là hai hình tròn bằng nhau', 1), ('Đường sinh của hình nón bằng chiều cao của hình nón', 0), ('Đường sinh của hình trụ bằng chiều cao của hình trụ', 1), ('Khai triển mặt xung quanh của hình nón là một hình tam giác', 0), ('Khai triển mặt xung quanh của hình trụ (cắt theo đường sinh) là hình chữ nhật', 1), ('Hình nón có hai mặt đáy', 0)])
    return S(p[0] + '.', bool(p[1]), 'Dựa vào cách tạo thành hình trụ, hình nón và hình khai triển.')
@g('b31')
def _(r):
    k = r.randint(2, 5); t = r.random() < .5; return Q('Bán kính đáy của một hình trụ tăng gấp $%d$ lần, chiều cao giữ nguyên. %s tăng gấp số lần là' % (k, 'Thể tích' if t else 'Diện tích xung quanh'), k * k if t else k, [k if t else k * k, k ** 3, k + 1], '$V=\\pi r^2h$, $S_{xq}=2\\pi rh$.')
@g('b31')
def _(r):
    a, l = r.randint(5, 20), r.randint(20, 40); v = round(pi * a * l); return Q('Chiếc nón lá có bán kính đáy $%d$ cm, đường sinh $%d$ cm. Diện tích lá phủ mặt ngoài (làm tròn đến cm²) là' % (a, l), v, [round(2 * pi * a * l), round(pi * a * a), v + 100], r'$\pi\cdot%d\cdot%d$.' % (a, l))
# ---------- Bài 32 ----------
@g('b32')
def _(r):
    a = r.randint(1, 20); return V3('Diện tích mặt cầu bán kính $%d$ cm là' % a, 4 * a * a, [2 * a * a, a * a, 4 * a if a > 1 else 3, 8 * a * a], 'cm²', r'$S=4\pi\cdot%d^2$.' % a)
@g('b32')
def _(r):
    a = r.randint(1, 6) * 3; return V3('Thể tích hình cầu bán kính $%d$ cm là' % a, 4 * a ** 3 // 3, [a ** 3, 4 * a ** 3, 4 * a * a, a ** 3 // 3], 'cm³', r'$V=\dfrac43\pi\cdot%d^3$.' % a)
@g('b32')
def _(r):
    a = r.randint(1, 6) * 6; b = a // 2; return V3('Thể tích hình cầu đường kính $%d$ cm là' % a, 4 * b ** 3 // 3, [4 * a ** 3 // 3, b ** 3, 4 * b * b, 4 * b ** 3], 'cm³', r'Bán kính $%d$ cm.' % b)
@g('b32')
def _(r):
    a = r.randint(1, 20); return Q(r'Mặt cầu có diện tích $%s$ cm² thì bán kính (cm) là' % P_(4 * a * a), a, [2 * a, a * a if a > 2 else a + 3, a + 1], r'$R^2=\dfrac{S}{4\pi}=%d$.' % (a * a))
@g('b32')
def _(r):
    a = r.randint(1, 5) * 3; return Q(r'Hình cầu có thể tích $%s$ cm³ thì bán kính (cm) là' % P_(4 * a ** 3 // 3), a, [2 * a, a + 1, 3 * a], r'$R^3=\dfrac{3V}{4\pi}=%d$.' % a ** 3)
@g('b32')
def _(r):
    k = r.randint(2, 6); t = r.random() < .5; return Q('Bán kính hình cầu tăng gấp $%d$ lần thì %s tăng gấp số lần là' % (k, 'thể tích' if t else 'diện tích mặt cầu'), k ** 3 if t else k * k, [k * k if t else k ** 3, k, 3 * k if t else 4 * k if k != 4 else 15], r'Diện tích tỉ lệ $R^2$, thể tích tỉ lệ $R^3$.')
@g('b32')
def _(r):
    a = r.randint(3, 40); v = round(4 * pi * a * a); return Q('Quả bóng hình cầu bán kính $%d$ cm. Diện tích bề mặt (làm tròn đến cm²) là' % a, v, [round(2 * pi * a * a), round(pi * a * a), v + 40], r'$4\pi\cdot%d^2$.' % a)
@g('b32')
def _(r):
    a = r.randint(2, 15); v = rd(4 / 3 * pi * a ** 3); return Q('Thể tích hình cầu bán kính $%d$ cm (cm³, làm tròn đến hàng phần mười) là' % a, v, [rd(v / 4), rd(v * 3), rd(4 * pi * a * a) if a != 3 else rd(v + 10)], r'$\dfrac43\pi\cdot%d^3$.' % a)
@g('b32')
def _(r):
    a, b, c = r.choice(PYT); return Q('Mặt phẳng cách tâm hình cầu bán kính $%d$ cm một khoảng $%d$ cm cắt hình cầu theo hình tròn có bán kính (cm)' % (c, a), b, [c - a, c, b + 1], r'$\sqrt{%d^2-%d^2}$.' % (c, a))
@g('b32')
def _(r):
    a = r.randint(1, 10) * 3; t = r.randint(0, 1); return V3('Nửa hình cầu bán kính $%d$ cm có %s là' % (a, 'thể tích' if t else 'diện tích phần mặt cong'), 2 * a ** 3 // 3 if t else 2 * a * a, [4 * a ** 3 // 3, a ** 3, 2 * a ** 3] if t else [4 * a * a, a * a, 3 * a * a], 'cm³' if t else 'cm²', 'Bằng nửa của cả hình cầu.')
@g('b32')
def _(r):
    p = r.choice([('Mọi mặt phẳng cắt hình cầu đều tạo ra phần chung là một hình tròn', 1), ('Hình tròn lớn của hình cầu có bán kính bằng bán kính hình cầu', 1), ('Quay nửa hình tròn quanh đường kính ta được hình cầu', 1), (r'Diện tích mặt cầu bằng hai lần diện tích hình tròn lớn', 0), ('Diện tích mặt cầu bằng bốn lần diện tích hình tròn lớn', 1), ('Hai hình cầu có diện tích mặt cầu bằng nhau thì thể tích bằng nhau', 1), ('Bán kính tăng gấp đôi thì thể tích hình cầu tăng gấp đôi', 0), (r'Thể tích hình cầu bán kính $R$ là $\dfrac13\pi R^3$', 0)])
    return S(p[0] + '.', bool(p[1]), r'$S=4\pi R^2$, $V=\dfrac43\pi R^3$.')
@g('b32')
def _(r):
    a = r.randint(1, 10) * 3; ok = r.random() < .5; return S(r'Hình cầu vừa khít trong hình trụ có bán kính đáy $%d$ cm, chiều cao $%d$ cm. Thể tích hình cầu bằng $%s$ thể tích hình trụ.' % (a, 2 * a, r'\dfrac23' if ok else r'\dfrac12'), ok, r'$\dfrac43\pi R^3:(2\pi R^3)=\dfrac23$.')
@g('b32')
def _(r):
    b, k = r.randint(1, 5), r.randint(2, 5); return Q('Nấu chảy một viên bi hình cầu bán kính $%d$ cm để đúc các viên bi nhỏ bán kính $%d$ cm (không hao hụt). Số viên bi nhỏ là' % (b * k, b), k ** 3, [k, k * k, 3 * k], r'$\left(\dfrac{%d}{%d}\right)^3$.' % (b * k, b))
