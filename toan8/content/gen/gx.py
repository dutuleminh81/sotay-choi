"""Các dạng câu hỏi bổ sung (ưu tiên vận dụng thực tế) cho Bài 1–39."""
from core import *
from g345 import TRIPLES
import math
G = {}
def add(lid, *fs): G.setdefault(lid, []).extend(fs)
def ch(r, pool): return r.choice(pool)

# ===== Bài 1 =====
def x1_box(r):
    a, b, c = r.randint(2, 9), r.randint(2, 9), r.randint(2, 9)
    return dict(q=r'Một hộp hình hộp chữ nhật có các kích thước $%dx$, $%dy$, $%dx$ (cm). Thể tích là $kx^2y$ với $k=$' % (a, b, c), num=a * b * c, wrong=[a + b + c, a * b, a * c], e=r'$%dx\cdot%dy\cdot%dx=%dx^2y$.' % (a, b, c, a * b * c))
def x1_rect(r):
    a, b = r.randint(2, 9), r.randint(2, 9)
    return dict(q=r'Mảnh vườn hình chữ nhật có chiều dài $%dx$ m, chiều rộng $%dy$ m. Diện tích vườn là' % (a, b), a='$%dxy$ m²' % (a * b), wrong=['$%dxy$ m²' % (a + b), '$%d(x+y)$ m²' % (2 * (a + b)), '$%dx^2y$ m²' % (a * b)], e='Nhân hai đơn thức.')
def x1_money(r):
    p, n = r.randint(3, 20), r.randint(2, 9); x = r.randint(2, 10)
    return dict(q=r'Mỗi quyển vở giá $%dx$ nghìn đồng. Mua $%d$ quyển hết $%s$ nghìn đồng. Với $x=%d$, số tiền là' % (p, n, mono_(p * n), x), num=p * n * x, unit=r'\text{ nghìn đồng}', wrong=[p * n, p * x, (p + n) * x], e=r'$%d\cdot%d=%d$.' % (p * n, x, p * n * x))
def mono_(k): return '%dx' % k
def x1_deg2(r):
    a, b = r.randint(1, 5), r.randint(1, 5); c, d = r.randint(1, 5), r.randint(1, 5)
    return dict(q=r'Bậc của tích $(x^{%d}y^{%d})\cdot(x^{%d}y^{%d})$ là' % (a, b, c, d), num=a + b + c + d, wrong=[max(a + c, b + d), a * c + b * d, a + b + c + d + 1], e='Cộng số mũ rồi tính tổng.')
def x1_find(r):
    k, a, b = nz(r, -9, 9), r.randint(1, 5), r.randint(1, 5); m = nz(r, -6, 6)
    if m == k: return None
    return dict(q=r'Tìm hệ số $c$ biết $%s+c\,x^{%d}y^{%d}=%s$.' % (term(k, 'x^{%d}y^{%d}' % (a, b), True), a, b, term(m, 'x^{%d}y^{%d}' % (a, b), True)), num=m - k, wrong=[m + k, k - m, m], e=r'$c=%d-(%d)$.' % (m, k))
def x1_area_sq(r):
    a = r.randint(2, 9)
    return dict(q=r'Hình vuông cạnh $%dxy$ (cm) có diện tích là $kx^2y^2$ với $k=$' % a, num=a * a, wrong=[2 * a, 4 * a, a], e=r'$(%dxy)^2$.' % a)
add('b1', x1_box, x1_rect, x1_money, x1_deg2, x1_find, x1_area_sq)

# ===== Bài 2 =====
def x2_profit(r):
    p, c, f = r.randint(20, 60), r.randint(5, 19), r.randint(50, 300); x = r.choice([10, 20, 30, 50, 100])
    return dict(q=r'Lợi nhuận bán $x$ sản phẩm là $P=%dx-%dx-%d$ (nghìn đồng). Với $x=%d$, lợi nhuận là' % (p, c, f, x), num=(p - c) * x - f, unit=r'\text{ nghìn đồng}', wrong=[(p - c) * x, (p + c) * x - f, p * x - f], e=r'$P=%dx-%d$.' % (p - c, f))
def x2_terms(r):
    k = r.randint(2, 5); cs = [nz(r, -6, 6) for _ in range(k)]; es = r.sample(range(0, 7), k)
    s = ''.join(term(c, ('x^{%d}' % e if e > 1 else ('x' if e == 1 else '')), i == 0) for i, (c, e) in enumerate(zip(cs, es)))
    return dict(q=r'Đa thức $%s$ có bao nhiêu hạng tử?' % s, num=k, wrong=[k + 1, k - 1 if k > 2 else k + 2, 2 * k], e='Đếm các đơn thức.')
def x2_lead(r):
    cs = [nz(r, -7, 7) for _ in range(3)]; es = sorted(r.sample(range(1, 7), 3), reverse=True); perm = [0, 1, 2]; r.shuffle(perm)
    s = ''.join(term(cs[i], 'x^{%d}' % es[i] if es[i] > 1 else 'x', j == 0) for j, i in enumerate(perm))
    return dict(q=r'Hệ số của hạng tử có bậc cao nhất trong $%s$ là' % s, num=cs[0], wrong=[cs[perm[0]] if cs[perm[0]] != cs[0] else cs[0] + 1, es[0], -cs[0]], e=r'Hạng tử bậc cao nhất là $%s$.' % term(cs[0], 'x^{%d}' % es[0], True))
def x2_perim(r):
    a, b, c = r.randint(1, 5), r.randint(1, 9), r.randint(1, 9); x = r.randint(2, 8)
    return dict(q=r'Tam giác có ba cạnh $%s$, $x+%d$, $%dx$ (cm). Với $x=%d$, chu vi là' % (lin(a, b), c, a + 1, x), num=(2 * a + 2) * x + b + c, unit=r'\text{ cm}', wrong=[(2 * a + 1) * x + b + c, (2 * a + 2) * x, (2 * a + 2) * x + b], e=r'Chu vi $=%s$.' % lin(2 * a + 2, b + c))
def x2_temp(r):
    a, b = r.randint(2, 6), r.randint(15, 25); t = r.randint(1, 6)
    return dict(q=r'Nhiệt độ một chất lỏng sau $t$ phút là $T=%dt+%d$ (°C). Sau $%d$ phút nhiệt độ là' % (a, b, t), num=a * t + b, unit=r'^\circ\text{C}', wrong=[a + b, a * t, (a + b) * t], e='Thay giá trị $t$.')
def x2_free(r):
    k = r.randint(1, 9); a = nz(r, -5, 5); b = nz(r, -5, 5)
    return dict(q=r'Hạng tử tự do (không chứa biến) của đa thức $%s%s%+d%s$ (sau thu gọn) là' % (term(a, 'x^2', True), term(b, 'x'), k, term(-b, 'x')), num=k, wrong=[k + b, a, -k], e='Hạng tử không chứa biến.')
add('b2', x2_profit, x2_terms, x2_lead, x2_perim, x2_temp, x2_free)

# ===== Bài 3 =====
def x3_fence(r):
    a, b, c, d = r.randint(2, 9), r.randint(1, 9), r.randint(2, 9), r.randint(1, 9)
    return dict(q=r'Hai đoạn hàng rào dài $%s$ m và $%s$ m. Tổng chiều dài là' % (lin(a, b), lin(c, d)), a='$%s$ m' % lin(a + c, b + d), wrong=['$%s$ m' % lin(a + c, abs(b - d) if b != d else b + d + 1), '$%s$ m' % lin(a * c, b * d), '$%s$ m' % lin(a + b, c + d) if a + b != a + c else '$%s$ m' % lin(a + c + 1, b + d)], e='Cộng các hạng tử đồng dạng.')
def x3_sales(r):
    a, b, c, d = r.randint(3, 9), r.randint(10, 50), r.randint(1, 5), r.randint(5, 30); x = r.choice([10, 20, 50])
    return dict(q=r'Doanh thu tháng 1 là $%s$, tháng 2 là $%s$ (triệu đồng, $x$ là số đơn vị). Tháng 1 hơn tháng 2 bao nhiêu khi $x=%d$?' % (lin(a, b), lin(c, d), x), num=(a - c) * x + b - d, unit=r'\text{ triệu đồng}', wrong=[(a + c) * x + b + d, (a - c) * x + b + d, (a - c) * x], e=r'Hiệu $=%s$.' % lin(a - c, b - d))
def x3_coef(r):
    A = [nz(r, -6, 6) for _ in range(3)]; B = [nz(r, -6, 6) for _ in range(3)]; i = r.randrange(3); nm = ['x^2', 'x', 'hạng tử tự do'][i]
    return dict(q=r'Cho $A=%s$, $B=%s$. Trong $A-B$, hệ số của %s là' % (poly(A), poly(B), '$' + nm + '$' if i < 2 else nm), num=A[i] - B[i], wrong=[A[i] + B[i], B[i] - A[i] if A[i] != B[i] else 1, A[i]], e='Trừ từng hệ số.')
def x3_triple(r):
    A, B, C = [[r.randint(-5, 5) for _ in range(2)] for _ in range(3)]
    S = [a + b - c for a, b, c in zip(A, B, C)]; x = r.randint(-3, 3)
    return dict(q=r'Tính giá trị của $(%s)+(%s)-(%s)$ tại $x=%d$.' % (lin(*A), lin(*B), lin(*C), x), num=S[0] * x + S[1], wrong=[(A[0] + B[0] + C[0]) * x + A[1] + B[1] + C[1], S[0] * x - S[1], S[0] + S[1]], e=r'Thu gọn được $%s$.' % lin(*S))
def x3_tf(r):
    a, b = nz(r, -6, 6), nz(r, -6, 6); ok = r.random() < .5
    return dict(stmt=r'$(%s)-(x%+d)=%s$.' % (lin(2, a), b, lin(1, a - b if ok else a + b)), truth=ok or b == 0, e='Dấu trừ trước ngoặc đổi dấu mọi hạng tử.')
add('b3', x3_fence, x3_sales, x3_coef, x3_triple, x3_tf)

# ===== Bài 4 =====
def x4_garden(r):
    a, b, w = r.randint(2, 8), r.randint(1, 4), r.randint(1, 3)
    return dict(q=r'Mảnh vườn hình chữ nhật dài $x+%d$ m, rộng $x$ m; người ta mở rộng mỗi chiều thêm $%d$ m. Diện tích tăng thêm (theo $x$) có hệ số của $x$ là' % (a, w), num=2 * w, wrong=[w, a + w, 2 * w + a], e=r'$(x+%d)(x+%d)-(x+%d)x=%dx+%d$.' % (a + w, w, a, 2 * w, w * (a + w)))
def x4_box(r):
    a = r.randint(1, 5); x = r.randint(2, 6)
    return dict(q=r'Hộp có kích thước $x$, $x+%d$, $x+%d$ (dm). Thể tích khi $x=%d$ là' % (a, 2 * a, x), num=x * (x + a) * (x + 2 * a), unit=r'\text{ dm}^3', wrong=[x * (x + a), 3 * x + 3 * a, x * (x + a) * (x + a)], e=r'$%d\cdot%d\cdot%d$.' % (x, x + a, x + 2 * a))
def x4_x2(r):
    a, b, c, d = nz(r, -5, 5), nz(r, -6, 6), nz(r, -5, 5), nz(r, -6, 6)
    return dict(q=r'Hệ số của $x^2$ trong khai triển $(%s)(%s)$ là' % (lin(a, b), lin(c, d)), num=a * c, wrong=[a + c, a * d + b * c, b * d], e='Tích các hệ số của $x$.')
def x4_free(r):
    a, b, c, d = nz(r, -5, 5), nz(r, -6, 6), nz(r, -5, 5), nz(r, -6, 6)
    return dict(q=r'Hạng tử tự do trong khai triển $(%s)(%s)$ là' % (lin(a, b), lin(c, d)), num=b * d, wrong=[b + d, a * c, -b * d], e='Tích các hạng tử tự do.')
def x4_solve(r):
    a, b = r.randint(1, 6), r.randint(1, 6); x = r.randint(-5, 6)
    rhs = (a + b) * x + a * b
    return dict(q=r'Tìm $x$ biết $(x+%d)(x+%d)-x^2=%d$.' % (a, b, rhs), num=x, wrong=[x + 1, -x if x else 2, Fr(rhs, a + b)], e=r'$%dx+%d=%d$.' % (a + b, a * b, rhs))
def x4_tf(r):
    a, b = r.randint(1, 7), r.randint(1, 7); ok = r.random() < .5
    return dict(stmt=r'$(x+%d)(x+%d)=x^2+%d$.' % (a, b, a * b) if not ok else r'$(x+%d)(x+%d)=x^2+%dx+%d$.' % (a, b, a + b, a * b), truth=ok, e='Nhân từng hạng tử.')
add('b4', x4_garden, x4_box, x4_x2, x4_free, x4_solve, x4_tf)

# ===== Bài 5 =====
def x5_area(r):
    k, a, b = r.randint(2, 6), r.randint(1, 6), r.randint(1, 9); x = r.randint(2, 7)
    return dict(q=r'Hình chữ nhật có diện tích $%s$ (m²) và chiều rộng $%dx$ (m). Với $x=%d$, chiều dài là' % (poly([k * a, k * b, 0]), k, x), num=a * x + b, unit=r'\text{ m}', wrong=[k * a * x + k * b, a * x, a + b], e=r'Chiều dài $=%s$.' % lin(a, b))
def x5_share(r):
    k = r.randint(2, 6); a, b = r.randint(1, 9), r.randint(1, 9); x = r.randint(2, 9)
    return dict(q=r'Chia đều $%s$ cái kẹo cho $%dx$ bạn. Mỗi bạn được bao nhiêu cái khi $x=%d$?' % (poly([k * a, k * b, 0]), k, x), num=a * x + b, wrong=[a * x, (a + b) * x, a + b * x], e=r'$(%s):%dx=%s$.' % (poly([k * a, k * b, 0]), k, lin(a, b)))
def x5_coef(r):
    k = nz(r, -5, 5); cs = [nz(r, -5, 5) for _ in range(3)]
    return dict(q=r'Trong thương $(%s):(%s)$, hệ số của $x$ là' % (poly([k * c for c in cs] + [0]), term(k, 'x', True)), num=cs[1], wrong=[cs[1] * k, cs[0], -cs[1]], e=r'Thương $=%s$.' % poly(cs))
def x5_y(r):
    k = r.randint(2, 6); a, b = r.randint(1, 5), r.randint(1, 5)
    return dict(q=r'$(%dx^{%d}y^{%d}):(%dxy)$, số mũ của $y$ trong kết quả là' % (k * 3, a + 1, b + 1, k), num=b, wrong=[b + 1, b + 2, a], e='Trừ số mũ.')
def x5_tf(r):
    a, b = r.randint(2, 9), r.randint(1, 4); ok = r.random() < .5
    return dict(stmt=r'$x^{%d}:x^{%d}=x^{%d}$.' % (a + b, b, a if ok else (a + b) // b if (a + b) % b == 0 and (a + b) // b != a else a + 1), truth=ok, e='Trừ số mũ.')
add('b5', x5_area, x5_share, x5_coef, x5_y, x5_tf)

# ===== Bài 6 =====
def x6_frame(r):
    a, w = r.randint(5, 30), r.randint(1, 4)
    return dict(q=r'Một bức tranh hình vuông cạnh $%d$ cm, có viền rộng $%d$ cm bao quanh. Diện tích phần viền là' % (a, w), num=(a + 2 * w) ** 2 - a * a, unit=r'\text{ cm}^2', wrong=[(a + w) ** 2 - a * a, 4 * a * w, (a + 2 * w) ** 2], e=r'$(%d+%d)^2-%d^2$.' % (a, 2 * w, a))
def x6_min(r):
    a, c = nz(r, -9, 9), r.randint(-9, 9)
    return dict(q=r'Giá trị nhỏ nhất của $x^2%+dx%+d$ là' % (2 * a, a * a + c), num=c, wrong=[a * a + c, -c, c - a * a], e=r'$=(x%+d)^2%+d\ge%d$.' % (a, c, c))
def x6_sq_minus(r):
    a, b = r.randint(1, 4), nz(r, 1, 9)
    return dict(q=r'Khai triển $(%dx-%d)^2$ được' % (a, b), a='$' + poly([a * a, -2 * a * b, b * b]) + '$', wrong=['$' + poly([a * a, 0, -b * b]) + '$', '$' + poly([a * a, -a * b, b * b]) + '$', '$' + poly([a * a, 2 * a * b, b * b]) + '$'], e=r'$(A-B)^2=A^2-2AB+B^2$.')
def x6_diff_ab(r):
    s, d = r.randint(2, 12), r.randint(1, 9)
    return dict(q=r'Cho $a+b=%d$, $a-b=%d$. Giá trị $a^2-b^2$ là' % (s, d), num=s * d, wrong=[s * s - d * d, s + d, s * s], e='$a^2-b^2=(a+b)(a-b)$.')
def x6_ab2(r):
    d, p = r.randint(1, 9), r.randint(1, 12)
    return dict(q=r'Cho $a-b=%d$, $ab=%d$. Giá trị $(a+b)^2$ là' % (d, p), num=d * d + 4 * p, wrong=[d * d + 2 * p, d * d - 4 * p, d * d], e=r'$(a+b)^2=(a-b)^2+4ab$.')
def x6_rect(r):
    n, d = r.randint(10, 60), r.randint(1, 9)
    return dict(q=r'Một mảnh đất hình chữ nhật có hai cạnh $%d$ m và $%d$ m. Dùng hằng đẳng thức, diện tích là' % (n + d, n - d), num=n * n - d * d, unit=r'\text{ m}^2', wrong=[n * n, n * n + d * d, (n + d) * (n - d) + d], e=r'$%d^2-%d^2$.' % (n, d))
add('b6', x6_frame, x6_min, x6_sq_minus, x6_diff_ab, x6_ab2, x6_rect)

# ===== Bài 7 =====
def x7_cube(r):
    a, d = r.randint(3, 12), r.randint(1, 3)
    return dict(q=r'Một khối gỗ lập phương cạnh $%d$ cm được làm to thêm mỗi cạnh $%d$ cm. Thể tích tăng thêm là' % (a, d), num=(a + d) ** 3 - a ** 3, unit=r'\text{ cm}^3', wrong=[d ** 3, 3 * a * a * d, (a + d) ** 3], e=r'$(%d+%d)^3-%d^3$.' % (a, d, a))
def x7_free(r):
    a, b = r.randint(1, 3), nz(r, -5, 5)
    return dict(q=r'Hạng tử tự do trong khai triển $(%s)^3$ là' % lin(a, b), num=b ** 3, wrong=[3 * b, b * b, -b ** 3], e=r'$%s^3$.' % N(b, True))
def x7_x(r):
    a, b = r.randint(1, 3), nz(r, -4, 4)
    return dict(q=r'Hệ số của $x$ trong khai triển $(%s)^3$ là' % lin(a, b), num=3 * a * b * b, wrong=[3 * a * b, a * b * b, 3 * a * a * b], e=r'$3\cdot%dx\cdot%s^2$.' % (a, N(b, True)))
def x7_rec(r):
    b = nz(r, -4, 4)
    s = poly([1, 3 * b, 3 * b * b, b ** 3])
    return dict(q=r'Viết $%s$ dưới dạng lập phương' % s, a='$(x%+d)^3$' % b, wrong=['$(x%+d)^3$' % (-b), '$(x%+d)^3$' % (3 * b), '$(x^3%+d)$' % b], e='Nhận dạng $(a+b)^3$.')
def x7_ab(r):
    s, p = r.randint(2, 7), r.randint(1, 6)
    return dict(q=r'Cho $a+b=%d$, $ab=%d$. Giá trị $(a+b)^3-3ab(a+b)$ là' % (s, p), num=s ** 3 - 3 * p * s, wrong=[s ** 3, s ** 3 - p * s, 3 * p * s], e='Thay số.')
add('b7', x7_cube, x7_free, x7_x, x7_rec, x7_ab)

# ===== Bài 8 =====
def x8_vol(r):
    a, b = r.randint(4, 12), r.randint(1, 3)
    if b >= a: return None
    return dict(q=r'Từ khối lập phương cạnh $%d$ cm, khoét đi khối lập phương nhỏ cạnh $%d$ cm ở một góc. Thể tích còn lại là' % (a, b), num=a ** 3 - b ** 3, unit=r'\text{ cm}^3', wrong=[(a - b) ** 3, a ** 3 - 3 * b, a ** 3], e=r'$%d^3-%d^3$.' % (a, b))
def x8_eval(r):
    a = r.randint(1, 6); x = r.randint(-3, 9)
    return dict(q=r'Giá trị của $(x-%d)(x^2+%dx+%d)$ tại $x=%d$ là' % (a, a, a * a, x), num=x ** 3 - a ** 3, wrong=[x ** 3 + a ** 3, (x - a) ** 3, x ** 3 - a], e=r'$=x^3-%d$.' % a ** 3)
def x8_fac2(r):
    a, b = r.randint(1, 3), r.randint(1, 5)
    return dict(q=r'$%dx^3+%d$ bằng' % (a ** 3, b ** 3), a='$(%s)(%s)$' % (lin(a, b), poly([a * a, -a * b, b * b])), wrong=['$(%s)(%s)$' % (lin(a, b), poly([a * a, a * b, b * b])), '$(%s)^3$' % lin(a, b), '$(%s)(%s)$' % (lin(a, -b), poly([a * a, a * b, b * b]))], e='Tổng hai lập phương.')
def x8_diff(r):
    s, d = r.randint(2, 6), r.randint(1, 5); p = r.randint(1, 6)
    return dict(q=r'Cho $a-b=%d$, $ab=%d$. Giá trị $a^3-b^3$ là' % (d, p), num=d ** 3 + 3 * p * d, wrong=[d ** 3, d ** 3 - 3 * p * d, d ** 3 + p * d], e=r'$a^3-b^3=(a-b)^3+3ab(a-b)$.')
def x8_num(r):
    n = r.choice([10, 20, 100]); a = r.randint(1, 3)
    return dict(q=r'Tính nhanh $(%d+%d)(%d^2-%d\cdot%d+%d)$' % (n, a, n, n, a, a * a), num=n ** 3 + a ** 3, wrong=[(n + a) ** 3, n ** 3 - a ** 3, n ** 3], e=r'$=%d^3+%d^3$.' % (n, a))
add('b8', x8_vol, x8_eval, x8_fac2, x8_diff, x8_num)

# ===== Bài 9 =====
def x9_rect(r):
    p, q = r.randint(1, 8), r.randint(1, 8)
    if p == q: return None
    return dict(q=r'Hình chữ nhật có diện tích $x^2+%dx+%d$ (m²), một cạnh là $x+%d$ (m). Cạnh còn lại là' % (p + q, p * q, p), a='$x+%d$ m' % q, wrong=['$x+%d$ m' % (p + q), '$x-%d$ m' % q, '$x+%d$ m' % (p * q)], e=r'$x^2+%dx+%d=(x+%d)(x+%d)$.' % (p + q, p * q, p, q))
def x9_two(r):
    a, b = r.sample(range(-9, 10), 2)
    if 0 in (a, b): return None
    return dict(q=r'Tổng các nghiệm của phương trình $(x%+d)(x%+d)=0$ là' % (-a, -b), num=a + b, wrong=[-(a + b), a * b, a - b], e=r'Nghiệm $x=%d$ và $x=%d$.' % (a, b))
def x9_cube(r):
    a = r.randint(1, 9)
    return dict(q=r'Phương trình $x^3-%dx=0$ có bao nhiêu nghiệm?' % (a * a), num=3, wrong=[1, 2, 4], e=r'$x(x-%d)(x+%d)=0$.' % (a, a))
def x9_eval(r):
    a = r.randint(1, 9); x = r.choice([100 - a, 1000 - a, 10 + a])
    return dict(q=r'Tính nhanh giá trị của $x^2-%d$ tại $x=%d$ (dùng phân tích nhân tử).' % (a * a, x + a), num=(x + a) ** 2 - a * a, wrong=[x * x, (x + a) ** 2, x * (x + a)], e=r'$(x-%d)(x+%d)=%d\cdot%d$.' % (a, a, x, x + 2 * a))
def x9_common2(r):
    a, b = r.randint(1, 9), r.randint(1, 9)
    return dict(q=r'Phân tích $x(x-%d)+%d(x-%d)$ thành nhân tử' % (a, b, a), a='$(x-%d)(x+%d)$' % (a, b), wrong=['$(x+%d)(x+%d)$' % (a, b), '$x(x-%d)$' % a, '$(x-%d)(x-%d)$' % (a, b)], e=r'Nhân tử chung $(x-%d)$.' % a)
add('b9', x9_rect, x9_two, x9_cube, x9_eval, x9_common2)

def x5_vol(r):
    k, a, b = r.randint(2, 5), r.randint(1, 6), r.randint(1, 6); x = r.randint(2, 6)
    return dict(q=r'Bể nước hình hộp có thể tích $%s$ (dm³), diện tích đáy $%dx^2$ (dm²). Với $x=%d$, chiều cao mực nước tối đa là' % (poly([k * a, k * b, 0, 0]), k, x), num=a * x + b, unit=r'\text{ dm}', wrong=[a * x, k * (a * x + b), a + b * x], e=r'Chiều cao $=%s$.' % lin(a, b))
def x5_deg(r):
    m, n = r.randint(4, 9), r.randint(1, 3)
    return dict(q=r'Bậc của thương $(5x^{%d}y^{3}):(x^{%d}y)$ là' % (m, n), num=m - n + 2, wrong=[m - n, m + 3, m - n + 3], e='Thương là $5x^{%d}y^2$.' % (m - n))
add('b5', x5_vol, x5_deg)
def x7_tf2(r):
    b = r.randint(1, 4); ok = r.random() < .5
    return dict(stmt=r'$(x+%d)^3=x^3+%dx^2+%dx+%d$.' % (b, 3 * b, 3 * b * b if ok else 3 * b, b ** 3), truth=ok or b == 1, e='Hệ số $1,3,3,1$.')
add('b7', x7_tf2)
def x8_tf2(r):
    a = r.randint(2, 6); ok = r.random() < .5
    return dict(stmt=r'$x^3-%d=(x-%d)(x^2%sx+%d)$.' % (a ** 3, a, '+%d' % a if ok else '-%d' % a, a * a), truth=ok, e='Hiệu hai lập phương: $(a-b)(a^2+ab+b^2)$.')
add('b8', x8_tf2)
def x3_val2(r):
    a, b = r.randint(1, 9), r.randint(1, 9); x, y = r.randint(-3, 4), r.randint(-3, 4)
    return dict(q=r'Giá trị của $(%dx+%dy)-(%dx-%dy)$ tại $x=%d$, $y=%d$ là' % (a, b, a, b, x, y), num=2 * b * y, wrong=[2 * a * x, 0, 2 * a * x + 2 * b * y], e=r'Thu gọn được $%dy$.' % (2 * b))
add('b3', x3_val2)

# ===== Bài 10 =====
def x10_kite(r):
    a, b = r.randint(60, 130), r.randint(40, 100); c = 360 - 2 * a - b
    if not 20 < c < 170: return None
    return dict(q=r'Một chiếc diều có dạng tứ giác $ABCD$ với $\hat B=\hat D=%d^\circ$, $\hat A=%d^\circ$. Số đo $\hat C$ là' % (a, b), num=c, unit=r'^\circ', wrong=[180 - b, c + 10, 360 - a - b], e=r'$360^\circ-2\cdot%d^\circ-%d^\circ$.' % (a, b))
def x10_xs(r):
    k = r.randint(2, 4); d = r.randint(10, 40)
    # góc: x, kx, x+d, x+d  => (k+3)x + 2d = 360
    if (360 - 2 * d) % (k + 3): return None
    x = (360 - 2 * d) // (k + 3)
    return dict(q=r'Tứ giác có các góc $x$, $%dx$, $x+%d^\circ$, $x+%d^\circ$. Giá trị $x$ là' % (k, d, d), num=x, unit=r'^\circ', wrong=[x + d, k * x, 360 // (k + 3)], e=r'$%dx+%d=360$.' % (k + 3, 2 * d))
def x10_diag(r):
    n = r.choice([4]); return dict(q='Từ một đỉnh của tứ giác, kẻ được bao nhiêu đường chéo?', num=1, wrong=[2, 3, 4], e='Đỉnh $A$ chỉ nối với đỉnh đối diện $C$.')
def x10_ext(r):
    a, b, c = r.randint(60, 120), r.randint(60, 120), r.randint(60, 120); d = 360 - a - b - c
    if not 30 < d < 170: return None
    return dict(q=r'Tứ giác có ba góc $%d^\circ, %d^\circ, %d^\circ$. Góc ngoài tại đỉnh thứ tư bằng' % (a, b, c), num=180 - d, unit=r'^\circ', wrong=[d, 360 - d, 180 - d + 10], e=r'Góc thứ tư $=%d^\circ$, góc ngoài $=180^\circ-%d^\circ$.' % (d, d))
def x10_right(r):
    a = r.randint(40, 140); b = 360 - 180 - a
    return dict(q=r'Tứ giác $ABCD$ có $\hat A=\hat C=90^\circ$, $\hat B=%d^\circ$. Số đo $\hat D$ là' % a, num=b, unit=r'^\circ', wrong=[a, 90, 360 - a], e=r'$360^\circ-180^\circ-%d^\circ$.' % a)
def x10_tf(r):
    a, b, c, d = [r.randint(50, 130) for _ in range(4)]; ok = a + b + c + d == 360
    if r.random() < .5: d = 360 - a - b - c; ok = 0 < d < 180
    if d <= 0: return None
    return dict(stmt=r'Có tứ giác lồi với bốn góc $%d^\circ, %d^\circ, %d^\circ, %d^\circ$.' % (a, b, c, d), truth=ok, e=r'Tổng phải bằng $360^\circ$ và mỗi góc nhỏ hơn $180^\circ$.')
add('b10', x10_kite, x10_xs, x10_ext, x10_right, x10_tf)

# ===== Bài 11 =====
def x11_roof(r):
    a, b, c = r.choice(TRIPLES); k = r.choice([Fr(1, 2), 1, Fr(1, 10)]); top = r.randint(2, 8)
    return dict(q=r'Mặt cắt một con mương có dạng hình thang cân: đáy nhỏ $%s$ m, sâu $%s$ m, mỗi bên mở rộng ra $%s$ m. Chiều dài mỗi mái bờ là' % (N(top), N(b * k), N(a * k)), num=c * k, unit=r'\text{ m}', wrong=[(a + b) * k, b * k, c * k + 1], e=r'$\sqrt{%s^2+%s^2}$.' % (N(a * k), N(b * k)))
def x11_area(r):
    a, b, h = r.randint(2, 10), r.randint(11, 20), r.randint(2, 12)
    return dict(q=r'Hình thang cân có hai đáy $%d$ cm, $%d$ cm, chiều cao $%d$ cm. Diện tích là' % (a, b, h), num=Fr((a + b) * h, 2), unit=r'\text{ cm}^2', wrong=[(a + b) * h, Fr((b - a) * h, 2), a * b], e=r'$\dfrac{(%d+%d)\cdot%d}{2}$.' % (a, b, h))
def x11_per(r):
    a, b, c = r.choice(TRIPLES); s = r.randint(2, 9)
    return dict(q=r'Hình thang cân có đáy nhỏ $%d$, đáy lớn $%d$, chiều cao $%d$. Chu vi là' % (s, s + 2 * a, b), num=2 * s + 2 * a + 2 * c, wrong=[2 * s + 2 * a + 2 * b, 2 * s + 2 * a + c, s + c], e=r'Cạnh bên $=%d$.' % c)
def x11_diag(r):
    d = r.randint(3, 20); return dict(q=r'Hình thang cân $ABCD$ có đường chéo $AC=%d$ cm. Độ dài $BD$ là' % d, num=d, unit=r'\text{ cm}', wrong=[2 * d, Fr(d, 2), d + 1], e='Hai đường chéo bằng nhau.')
add('b11', x11_roof, x11_area, x11_per, x11_diag)

# ===== Bài 12 =====
def x12_area(r):
    a, h = r.randint(3, 20), r.randint(2, 15)
    return dict(q=r'Hình bình hành có cạnh đáy $%d$ cm, chiều cao tương ứng $%d$ cm. Diện tích là' % (a, h), num=a * h, unit=r'\text{ cm}^2', wrong=[Fr(a * h, 2), 2 * (a + h), a + h], e='$S=a\\cdot h$.')
def x12_h2(r):
    a, b, h = r.randint(4, 15), r.randint(4, 15), r.randint(2, 12)
    S = a * h
    if Fr(S, b).denominator not in (1, 2): return None
    return dict(q=r'Hình bình hành có hai cạnh $%d$ cm, $%d$ cm; chiều cao ứng với cạnh $%d$ cm là $%d$ cm. Chiều cao ứng với cạnh $%d$ cm là' % (a, b, a, h, b), num=Fr(S, b), unit=r'\text{ cm}', wrong=[h, Fr(S, a + b), Fr(b * h, a)], e=r'Diện tích $=%d$.' % S)
def x12_xy(r):
    x, y = r.randint(2, 9), r.randint(2, 9)
    return dict(q=r'Hình bình hành $ABCD$ có $AB=%dx$ ... cho $AB=2x+%d$, $CD=%d$. Giá trị $x$ là' % (2, y, 2 * x + y) if False else r'Hình bình hành $ABCD$ có $AB=2x+%d$ (cm) và $CD=%d$ (cm). Giá trị $x$ là' % (y, 2 * x + y), num=x, wrong=[2 * x, x + y, Fr(2 * x + y, 2)], e='Cạnh đối bằng nhau.')
def x12_ang3(r):
    k = r.choice([2, 3, 4, 5, 8]); a = Fr(180, k + 1)
    if a.denominator != 1: return None
    return dict(q=r'Hình bình hành có một góc bằng $%d$ lần góc kề với nó. Góc nhỏ bằng' % k, num=int(a), unit=r'^\circ', wrong=[int(a) * k, 180 // k, 90], e=r'Hai góc kề bù: $%dx=180^\circ$.' % (k + 1))
add('b12', x12_area, x12_h2, x12_xy, x12_ang3)

# ===== Bài 13 =====
def x13_tv(r):
    a, b, c = r.choice(TRIPLES); k = r.randint(1, 3)
    return dict(q=r'Một tấm kính hình chữ nhật có đường chéo $%d$ dm, chiều rộng $%d$ dm. Chiều dài là' % (c * k, a * k), num=b * k, unit=r'\text{ dm}', wrong=[(c - a) * k, (c + a) * k, b * k + 1], e=r'$\sqrt{%d^2-%d^2}$.' % (c * k, a * k))
def x13_field(r):
    a, b = r.randint(10, 60), r.randint(10, 60)
    return dict(q=r'Sân hình chữ nhật dài $%d$ m, rộng $%d$ m. Đi theo đường chéo thay vì đi theo hai cạnh thì đường đi ngắn hơn (làm tròn đến m)' % (a, b), num=round(a + b - math.hypot(a, b)), unit=r'\text{ m}', wrong=[round(math.hypot(a, b)), a + b, abs(a - b) if abs(a - b) != round(a + b - math.hypot(a, b)) else a], e=r'$%d+%d-\sqrt{%d^2+%d^2}$.' % (a, b, a, b))
def x13_mid(r):
    a, b, c = r.choice(TRIPLES); k = r.randint(1, 3)
    return dict(q=r'$\triangle ABC$ vuông tại $A$, $AB=%d$, $AC=%d$, $M$ là trung điểm $BC$. Độ dài $AM$ là' % (a * k, b * k), num=Fr(c * k, 2), wrong=[c * k, Fr((a + b) * k, 2), Fr(a * k, 2)], e=r'$BC=%d$, $AM=\dfrac{BC}{2}$.' % (c * k))
def x13_per(r):
    a, b = r.randint(2, 20), r.randint(2, 20)
    return dict(q=r'Hình chữ nhật có diện tích $%d$ cm², chiều dài $%d$ cm. Chu vi là' % (a * b, a), num=2 * (a + b), unit=r'\text{ cm}', wrong=[a + b, a * b, 4 * a], e=r'Chiều rộng $=%d$.' % b)
add('b13', x13_tv, x13_field, x13_mid, x13_per)

# ===== Bài 14 =====
def x14_tile(r):
    a, n = r.choice([20, 25, 30, 40, 50, 60]), r.randint(3, 9) * 10
    return dict(q=r'Lát sàn hình chữ nhật $%d\,\text{m}\times%d\,\text{m}$ bằng gạch vuông cạnh $%d$ cm. Cần bao nhiêu viên gạch?' % (n // 10, n // 10 + 2, a), num=(n * 10 // a) * ((n + 20) * 10 // a) if (n * 10) % a == 0 and ((n + 20) * 10) % a == 0 else None, wrong=[], e='Số viên mỗi chiều nhân với nhau.') if (n * 10) % a == 0 and ((n + 20) * 10) % a == 0 else None
def x14_kite(r):
    d1, d2 = r.randint(4, 30), r.randint(4, 30)
    return dict(q=r'Một tấm biển hình thoi có hai đường chéo $%d$ dm và $%d$ dm. Cần bao nhiêu dm² sơn để sơn một mặt?' % (d1, d2), num=Fr(d1 * d2, 2), unit=r'\text{ dm}^2', wrong=[d1 * d2, d1 + d2, Fr(d1 * d2, 4)], e=r'$\dfrac{%d\cdot%d}{2}$.' % (d1, d2))
def x14_per(r):
    a, b, c = r.choice(TRIPLES)
    return dict(q=r'Hình thoi có hai đường chéo $%d$ và $%d$. Chu vi là' % (2 * a, 2 * b), num=4 * c, wrong=[2 * (a + b) * 2, 4 * (a + b), c * 2], e=r'Cạnh $=%d$.' % c)
def x14_sqdiag(r):
    a = r.randint(1, 12); ok = r.random() < .5
    return dict(stmt=r'Hình vuông cạnh $%d$ cm có đường chéo bằng $%d\sqrt2$ cm.' % (a, a if ok else 2 * a), truth=ok, e=r'Đường chéo $=a\sqrt2$.')
def x14_ang(r):
    a = r.randint(30, 150)
    if a == 90: return None
    return dict(q=r'Hình thoi $ABCD$ có $\hat A=%d^\circ$. Số đo $\widehat{ABD}$ là' % a, num=Fr(180 - a, 2), unit=r'^\circ', wrong=[180 - a, Fr(a, 2), a], e=r'$\triangle ABD$ cân tại $A$.')
add('b14', x14_tile, x14_kite, x14_per, x14_sqdiag, x14_ang)

# ===== Bài 15 =====
def x15_river(r):
    k = r.randint(2, 5); bd, de = r.randint(10, 40), r.randint(5, 20); ab = k * bd
    # A, B bờ; điểm: AB/AD = BC/DE ... dạng: AD = AB+BD, BC ∥ DE: BC/DE = AB/AD
    AB = r.randint(10, 60); BD = r.randint(5, 30); DE = r.randint(5, 40); BC = Fr(AB * DE, AB + BD)
    if BC.denominator not in (1, 2, 4): return None
    return dict(q=r'Đo khoảng cách $BC$ qua sông: chọn $A$, $D$ thẳng hàng với $B$ ($B$ nằm giữa $A$ và $D$), kẻ $DE\parallel BC$ ($E$ thuộc tia $AC$). Đo được $AB=%d$ m, $BD=%d$ m, $DE=%d$ m. Khoảng cách $BC$ là' % (AB, BD, DE), num=BC, unit=r'\text{ m}', wrong=[Fr(DE * (AB + BD), AB), Fr(DE * BD, AB + BD), DE], e=r'$\dfrac{BC}{DE}=\dfrac{AB}{AD}$.')
def x15_ratio2(r):
    ad, db = r.randint(1, 7), r.randint(1, 7)
    return dict(q=r'$DE\parallel BC$, $\dfrac{AD}{DB}=\dfrac{%d}{%d}$. Tỉ số $\dfrac{AE}{AC}$ bằng' % (ad, db), num=Fr(ad, ad + db), wrong=[Fr(ad, db) if ad != db else Fr(1, 3), Fr(db, ad + db), Fr(ad + db, ad)], e='Hệ quả Thalès.')
def x15_ec(r):
    ae, ec = r.randint(2, 10), r.randint(2, 10); k = r.randint(1, 3); ab = (ae + ec) * k
    return dict(q=r'$DE\parallel BC$, $AE=%d$, $EC=%d$, $AB=%d$. Độ dài $AD$ là' % (ae, ec, ab), num=ae * k, wrong=[ec * k, Fr(ab * ae, ec), ab - ae], e=r'$\dfrac{AD}{AB}=\dfrac{AE}{AC}$.')
def x15_tower(r):
    e, d1, d2 = r.choice([1.5, 1.6]), r.choice([2, 3, 4]), r.choice([18, 20, 24, 30, 36])
    h = e * d2 / d1
    return dict(q=r'Người đứng cách gương đặt trên mặt đất $%d$ m, mắt cao $%s$ m, thấy đỉnh cột trong gương; gương cách chân cột $%d$ m. Cột cao' % (d1, N(e), d2), num=round(h, 2), unit=r'\text{ m}', wrong=[round(d2 / e, 2), round(h + e, 2), round(e * d1, 2)], e=r'$\dfrac{h}{%s}=\dfrac{%d}{%d}$.' % (N(e), d2, d1))
add('b15', x15_river, x15_ratio2, x15_ec, x15_tower)

# ===== Bài 16 =====
def x16_roof(r):
    w = r.randint(4, 20); return dict(q=r'Một mái nhà hình tam giác có chân mái rộng $%d$ m. Thanh giằng nối trung điểm hai cạnh mái dài' % w, num=Fr(w, 2), unit=r'\text{ m}', wrong=[w, Fr(w, 3), Fr(w, 4)], e='Đường trung bình bằng nửa cạnh đáy.')
def x16_quad(r):
    d1, d2 = r.randint(4, 20), r.randint(4, 20)
    return dict(q=r'Tứ giác có hai đường chéo $%d$ cm và $%d$ cm. Tứ giác nối trung điểm bốn cạnh có chu vi' % (d1, d2), num=d1 + d2, unit=r'\text{ cm}', wrong=[2 * (d1 + d2), Fr(d1 + d2, 2), d1 * d2], e='Mỗi cạnh bằng nửa một đường chéo.')
def x16_area(r):
    S = r.randint(2, 30) * 4
    return dict(q=r'Tam giác có diện tích $%d$ cm². Tam giác tạo bởi ba đường trung bình có diện tích' % S, num=S // 4, unit=r'\text{ cm}^2', wrong=[S // 2, S // 3 if S % 3 == 0 else S // 4 + 1, S], e='Ba đường trung bình chia tam giác thành 4 tam giác bằng nhau.')
def x16_iso(r):
    a, b = r.randint(4, 20), r.randint(3, 15)
    if 2 * a <= b: return None
    return dict(q=r'Tam giác cân có cạnh bên $%d$ cm, đáy $%d$ cm. Đường trung bình song song với cạnh bên dài' % (a, b), num=Fr(a, 2), unit=r'\text{ cm}', wrong=[Fr(b, 2), a, Fr(a + b, 2)], e='Bằng nửa cạnh bên.')
add('b16', x16_roof, x16_quad, x16_area, x16_iso)

# ===== Bài 17 =====
def x17_per(r):
    p, q = r.randint(2, 6), r.randint(2, 6); k = r.randint(1, 3); m = k + r.randint(1, 2)
    AB, AC, BC = p * m, q * m, (p + q) * k
    if p == q or not (BC < AB + AC and BC > abs(AB - AC)): return None
    return dict(q=r'$\triangle ABC$ có $AB=%d$, $AC=%d$, $BC=%d$, $AD$ là phân giác. Tỉ số $\dfrac{DB}{BC}$ bằng' % (AB, AC, BC), num=Fr(p, p + q), wrong=[Fr(p, q), Fr(q, p + q), Fr(1, 2) if Fr(p, p + q) != Fr(1, 2) else Fr(1, 3)], e=r'$\dfrac{DB}{BC}=\dfrac{AB}{AB+AC}$.')
def x17_right(r):
    a, b, c = r.choice(TRIPLES)
    return dict(q=r'$\triangle ABC$ vuông tại $A$, $AB=%d$, $AC=%d$, $AD$ là phân giác. Độ dài $DB$ là' % (a, b), num=Fr(a * c, a + b), wrong=[Fr(b * c, a + b), Fr(c, 2), Fr(a * c, b)], e=r'$BC=%d$; $DB=\dfrac{%d}{%d}\cdot%d$.' % (c, a, a + b, c))
def x17_iso(r):
    a, b = r.randint(4, 15), r.randint(3, 12)
    if 2 * a <= b: return None
    return dict(q=r'Tam giác $ABC$ cân tại $A$, $AB=AC=%d$, $BC=%d$, $AD$ là phân giác. Độ dài $DB$ là' % (a, b), num=Fr(b, 2), wrong=[b, Fr(a, 2), Fr(b, 3)], e='$D$ là trung điểm $BC$.')
add('b17', x17_per, x17_right, x17_iso)

# ===== Bài 18 =====
def x18_sample(r):
    N_, n = r.choice([600, 800, 1000, 1200]), r.choice([40, 50, 60, 80, 100]); k = r.randint(5, n - 5)
    v = Fr(k * N_, n)
    if v.denominator != 1: return None
    return dict(q=r'Khảo sát ngẫu nhiên $%d$ học sinh trong trường $%d$ học sinh, có $%d$ bạn thích bóng rổ. Ước tính số học sinh cả trường thích bóng rổ là' % (n, N_, k), num=int(v), wrong=[k, N_ - int(v), int(v) // 2], e=r'$\dfrac{%d}{%d}\cdot%d$.' % (k, n, N_))
def x18_table(r):
    v = [r.randint(2, 15) for _ in range(4)]
    return dict(q=r'Phiếu khảo sát phương tiện đến trường: đi bộ $%d$, xe đạp $%d$, xe buýt $%d$, bố mẹ đưa $%d$. Số học sinh tham gia khảo sát là' % tuple(v), num=sum(v), wrong=[sum(v) - v[0], max(v), sum(v) + 1], e='Cộng các số liệu.')
def x18_pct(r):
    n = r.choice([20, 25, 40, 50]); k = r.randint(1, n - 1)
    return dict(q=r'Trong $%d$ phiếu hỏi có $%d$ phiếu chọn "Có". Tỉ lệ phiếu chọn "Có" là' % (n, k), num=Fr(100 * k, n), unit=r'\%', wrong=[k, Fr(100 * (n - k), n), Fr(k, n)], e=r'$\dfrac{%d}{%d}\cdot100\%%$.' % (k, n))
add('b18', x18_sample, x18_table, x18_pct)

# ===== Bài 19 =====
def x19_from(r):
    v = [r.randint(1, 10) * 2 for _ in range(3)]; s = sum(v)
    a = Fr(v[0] * 360, s)
    if a.denominator != 1: return None
    return dict(q=r'Lớp có $%d$ bạn thích Toán, $%d$ bạn thích Văn, $%d$ bạn thích Anh. Góc ở tâm của hình quạt "Toán" là' % tuple(v), num=int(a), unit=r'^\circ', wrong=[v[0], Fr(v[0] * 100, s), 360 - int(a)], e=r'$\dfrac{%d}{%d}\cdot360^\circ$.' % (v[0], s))
def x19_line(r):
    v = [r.randint(20, 35) for _ in range(4)]; i = r.randrange(3)
    return dict(q=r'Nhiệt độ trung bình 4 tháng lần lượt là $%d, %d, %d, %d$ (°C). Từ tháng %d sang tháng %d nhiệt độ thay đổi' % (*v, i + 1, i + 2), num=v[i + 1] - v[i], unit=r'^\circ\text{C}', wrong=[v[i] - v[i + 1] if v[i] != v[i + 1] else 1, v[i + 1], v[i + 1] + v[i]], e='Lấy tháng sau trừ tháng trước (âm là giảm).')
def x19_double(r):
    a, b = [r.randint(5, 20) for _ in range(2)], [r.randint(5, 20) for _ in range(2)]
    return dict(q=r'Biểu đồ cột kép: lớp 8A có $%d$ nam, $%d$ nữ; lớp 8B có $%d$ nam, $%d$ nữ. Tổng số nữ hai lớp là' % (a[0], a[1], b[0], b[1]), num=a[1] + b[1], wrong=[a[0] + b[0], a[1] + b[0], sum(a) + sum(b)], e='Cộng hai cột "nữ".')
def x19_tf(r):
    pool = [('Biểu đồ đoạn thẳng thích hợp để biểu diễn tỉ lệ các phần trong tổng thể.', False), ('Biểu đồ cột kép dùng để so sánh hai bộ dữ liệu cùng loại.', True),
            ('Tổng các góc ở tâm của biểu đồ quạt tròn bằng $360^\\circ$.', True), ('Có thể chuyển dữ liệu từ bảng thống kê sang biểu đồ cột.', True), ('Biểu đồ quạt tròn thích hợp để biểu diễn nhiệt độ theo từng tháng.', False)]
    s, t = r.choice(pool); return dict(stmt=s, truth=t, e='Đặc điểm từng loại biểu đồ.')
add('b19', x19_from, x19_line, x19_double, x19_tf)

# ===== Bài 20 =====
def x20_avg(r):
    v = [r.randint(5, 20) * 5 for _ in range(4)]
    if sum(v) % 4: return None
    return dict(q=r'Số sách bán được 4 tuần: $%d, %d, %d, %d$. Trung bình mỗi tuần bán' % tuple(v), num=sum(v) // 4, wrong=[sum(v), max(v), sum(v) // 2], e='Tổng chia 4.')
def x20_share(r):
    a = r.choice([20, 25, 30, 40]); T = r.choice([200, 400, 500, 800, 1000])
    return dict(q=r'Biểu đồ quạt cho thấy chi tiêu cho ăn uống chiếm $%d\%%$ của $%d$ nghìn đồng mỗi tuần. Số tiền ăn uống là' % (a, T), num=a * T // 100, unit=r'\text{ nghìn đồng}', wrong=[T - a * T // 100, a, a * T // 10], e=r'$%d\%%\cdot%d$.' % (a, T))
def x20_two(r):
    a, p1, p2 = r.choice([100, 200, 400]), r.choice([10, 20, 25]), r.choice([10, 20, 50])
    v = a * (100 + p1) * (100 + p2) // 10000
    if a * (100 + p1) * (100 + p2) % 10000: return None
    return dict(q=r'Số khách năm đầu là $%d$, năm sau tăng $%d\%%$, năm sau nữa tăng tiếp $%d\%%$. Số khách năm thứ ba là' % (a, p1, p2), num=v, wrong=[a * (100 + p1 + p2) // 100, a + p1 + p2, v + a // 10], e='Tăng liên tiếp: nhân hai lần.')
add('b20', x20_avg, x20_share, x20_two)

def x17_find_ac(r):
    p, q = r.randint(2, 7), r.randint(2, 7); k = r.randint(1, 3)
    if p == q: return None
    return dict(q=r'$AD$ là phân giác của $\triangle ABC$, $DB=%d$, $DC=%d$, $AB=%d$. Độ dài $AC$ là' % (p * k, q * k, p * (k + 1)), num=q * (k + 1), wrong=[Fr(p * p * (k + 1), q), p * (k + 1), q * k], e=r'$\dfrac{AC}{AB}=\dfrac{DC}{DB}$.')
def x17_tf(r):
    ab, ac = r.randint(3, 9), r.randint(3, 9); ok = r.random() < .5
    if ab == ac: return None
    return dict(stmt=r'Trong $\triangle ABC$ có $AB=%d$, $AC=%d$, phân giác $AD$ chia $BC$ theo tỉ số $\dfrac{DB}{DC}=\dfrac{%d}{%d}$.' % (ab, ac, ab if ok else ac, ac if ok else ab), truth=ok, e=r'$\dfrac{DB}{DC}=\dfrac{AB}{AC}$.')
add('b17', x17_find_ac, x17_tf)
def x18_wrong(r):
    pool = [('Chiều cao học sinh lớp 8 là 3,5 m', False), ('Một bạn ngủ 8 giờ mỗi đêm', True), ('Lớp có 42 học sinh', True), ('Nhiệt độ cơ thể một bạn là 52 °C', False), ('Điểm kiểm tra là 12 (thang 10)', False), ('Một bạn nặng 45 kg', True)]
    s, t = r.choice(pool); return dict(stmt='Dữ liệu "%s" là hợp lí.' % s, truth=t, e='Đối chiếu với thực tế.')
def x18_count(r):
    k = r.randint(3, 8); return dict(q=r'Trong các dữ liệu: tên, tuổi, chiều cao, màu tóc, cân nặng, nơi ở, có bao nhiêu dữ liệu định lượng?', num=3, wrong=[2, 4, 6], e='Tuổi, chiều cao, cân nặng.')
add('b18', x18_wrong, x18_count)

# ===== Bài 21 =====
def x21_speed(r):
    s, v = r.choice([60, 90, 120, 150, 180]), r.choice([30, 40, 45, 50, 60])
    t = Fr(s, v)
    return dict(q=r'Thời gian đi quãng đường $%d$ km với vận tốc $x$ km/h là $\dfrac{%d}{x}$ giờ. Khi $x=%d$, thời gian là' % (s, s, v), num=t, unit=r'\text{ giờ}', wrong=[t + 1, Fr(v, s), Fr(s, v + 10)], e=r'$%d:%d$.' % (s, v))
def x21_avg(r):
    c, f = r.randint(5, 20), r.choice([100, 200, 300, 500]); x = r.choice([10, 20, 25, 50, 100])
    return dict(q=r'Chi phí trung bình cho mỗi sản phẩm khi làm $x$ sản phẩm là $\dfrac{%dx+%d}{x}$ (nghìn đồng). Với $x=%d$, chi phí trung bình là' % (c, f, x), num=Fr(c * x + f, x), unit=r'\text{ nghìn đồng}', wrong=[c, c * x + f, Fr(f, x)], e='Thay số.')
def x21_cnt(r):
    a, b = r.sample(range(-9, 10), 2)
    if 0 in (a, b): return None
    return dict(q=r'Có bao nhiêu giá trị của $x$ làm phân thức $\dfrac{x+1}{(x%+d)(x%+d)}$ không xác định?' % (-a, -b), num=2, wrong=[1, 0, 3], e=r'$x=%d$ hoặc $x=%d$.' % (a, b))
def x21_eq(r):
    a, k = r.randint(1, 9), r.randint(2, 6)
    return dict(q=r'Đa thức $A$ thỏa mãn $\dfrac{A}{x+%d}=\dfrac{%d(x-%d)}{x^2-%d}$ là' % (a, k, a, a * a), a='$%d$' % k, wrong=['$%dx$' % k, '$x+%d$' % a, '$%d(x-%d)$' % (k, a)], e=r'$\dfrac{%d(x-%d)}{(x-%d)(x+%d)}=\dfrac{%d}{x+%d}$.' % (k, a, a, a, k, a))
add('b21', x21_speed, x21_avg, x21_cnt, x21_eq)

# ===== Bài 22 =====
def x22_mtc2(r):
    a = r.randint(1, 9)
    return dict(q=r'Mẫu thức chung của $\dfrac{1}{x-%d}$ và $\dfrac{1}{x^2-%d}$ là' % (a, a * a), a='$x^2-%d$' % (a * a), wrong=['$(x-%d)(x^2-%d)$' % (a, a * a), '$x-%d$' % a, '$(x-%d)^2$' % a], e=r'$x^2-%d=(x-%d)(x+%d)$.' % (a * a, a, a))
def x22_factor(r):
    a = r.randint(1, 9); k = r.randint(2, 6)
    return dict(q=r'Nhân tử phụ của phân thức $\dfrac{1}{%dx}$ khi quy đồng với mẫu chung $%dx^2(x+%d)$ là' % (k, k, a), a='$x(x+%d)$' % a, wrong=['$x+%d$' % a, '$%dx$' % k, '$x^2$'], e=r'$%dx^2(x+%d):%dx$.' % (k, a, k))
def x22_red3(r):
    k, a = r.randint(2, 6), r.randint(1, 9); x = r.randint(2, 9)
    return dict(q=r'Rút gọn $\dfrac{%dx^2-%dx}{%dx}$ rồi tính tại $x=%d$' % (k, k * a, k, x), num=x - a, wrong=[k * (x - a), x, x - k * a], e=r'$=x-%d$.' % a)
def x22_tf(r):
    a = r.randint(2, 9); ok = r.random() < .5
    return dict(stmt=r'$\dfrac{x+%d}{x+%d}=%s$ với mọi $x\ne-%d$.' % (a, a + 1, r'\dfrac{%d}{%d}' % (a, a + 1) if not ok else r'\dfrac{2x+%d}{2x+%d}' % (2 * a, 2 * a + 2), a + 1), truth=ok, e='Chỉ được nhân hoặc chia cả tử và mẫu với cùng một đa thức khác 0.')
add('b22', x22_mtc2, x22_factor, x22_red3, x22_tf)

# ===== Bài 23 =====
def x23_work(r):
    a, b = r.sample([2, 3, 4, 5, 6, 8, 10, 12], 2)
    v = Fr(1, a) + Fr(1, b)
    return dict(q=r'Vòi thứ nhất chảy đầy bể trong $%d$ giờ, vòi thứ hai trong $%d$ giờ. Trong 1 giờ cả hai vòi chảy được bao nhiêu phần bể?' % (a, b), num=v, wrong=[Fr(2, a + b), Fr(1, a + b), Fr(1, a) * Fr(1, b)], e=r'$\dfrac1{%d}+\dfrac1{%d}$.' % (a, b))
def x23_trip(r):
    s, v = r.choice([60, 120, 180]), r.choice([30, 40, 60])
    w = r.choice([10, 20])
    t = Fr(s, v) + Fr(s, v + w)
    return dict(q=r'Đi $%d$ km với $x$ km/h, về với $x+%d$ km/h. Tổng thời gian là $\dfrac{%d}{x}+\dfrac{%d}{x+%d}$. Khi $x=%d$ tổng thời gian (giờ) là' % (s, w, s, s, w, v), num=t, wrong=[Fr(2 * s, v), Fr(2 * s, 2 * v + w), t + 1], e='Thay số rồi cộng.')
def x23_mixed(r):
    a = r.randint(1, 6); x = r.randint(2, 9)
    if x == a: return None
    v = Fr(2 * x, x * x - a * a)
    return dict(q=r'Giá trị của $\dfrac{1}{x-%d}+\dfrac{1}{x+%d}$ tại $x=%d$ là' % (a, a, x), num=v, wrong=[Fr(2, x), Fr(2 * a, x * x - a * a), Fr(1, x - a)], e=r'$=\dfrac{2x}{x^2-%d}$.' % (a * a))
add('b23', x23_work, x23_trip, x23_mixed)

# ===== Bài 24 =====
def x24_area(r):
    a, b = r.randint(1, 9), r.randint(1, 9); x = r.randint(2, 9)
    return dict(q=r'Hình chữ nhật có hai cạnh $\dfrac{x+%d}{x}$ và $\dfrac{x}{x+%d}\cdot%d$ (m). Diện tích là' % (a, a, b), num=b, unit=r'\text{ m}^2', wrong=[b * a, Fr(b, x), b + a], e='Rút gọn hết, còn $%d$.' % b)
def x24_div2(r):
    a, k = r.randint(1, 9), r.randint(2, 6); x = r.randint(2, 9)
    return dict(q=r'Tính $\dfrac{%dx}{x+%d}:\dfrac{x}{x^2-%d}$ tại $x=%d$' % (k, a, a * a, x), num=k * (x - a), wrong=[k * (x + a), Fr(k, x - a) if x != a else 1, k * x], e=r'$=%d(x-%d)$.' % (k, a))
def x24_pow(r):
    a, n = r.randint(2, 5), r.randint(2, 3)
    return dict(q=r'$\left(\dfrac{x}{%d}\right)^{%d}$ bằng' % (a, n), a=r'$\dfrac{x^{%d}}{%d}$' % (n, a ** n), wrong=[r'$\dfrac{x^{%d}}{%d}$' % (n, a), r'$\dfrac{%dx}{%d}$' % (n, a), r'$\dfrac{x}{%d}$' % (a ** n)], e='Lũy thừa cả tử và mẫu.')
def x24_speed(r):
    s, t = r.choice([100, 120, 150, 200]), r.choice([2, 3, 4, 5])
    return dict(q=r'Quãng đường $\dfrac{%dx}{x+1}$ km đi hết $\dfrac{%d}{x+1}$ giờ. Vận tốc là $kx$ km/h với $k=$' % (s, t), num=Fr(s, t), wrong=[s * t, Fr(t, s), s], e='Vận tốc = quãng đường : thời gian.')
add('b24', x24_area, x24_div2, x24_pow, x24_speed)

# ===== Bài 25 =====
def x25_dec(r):
    a, x = r.choice([0.5, 1.5, 2.5, 0.2]), r.randint(-6, 10); b = r.randint(-9, 9)
    c = a * x + b
    return dict(q=r'Nghiệm của phương trình $%sx%+d=%s$ là' % (N(a), b, N(c)), num=x, wrong=[-x, x + 1, round((c + b) / a, 2)], e='Chuyển vế rồi chia cho hệ số.')
def x25_m(r):
    m, x = nz(r, -5, 5), nz(r, -5, 5); b = r.randint(-6, 6)
    return dict(q=r'Tìm $m$ để phương trình $mx%+d=%d$ có nghiệm $x=%d$.' % (b, m * x + b, x), num=m, wrong=[-m, m * x + b, m + 1], e=r'Thay $x=%d$.' % x)
def x25_both(r):
    a, b, x = r.randint(2, 5), r.randint(2, 5), r.randint(-5, 6)
    if a == b: return None
    c = r.randint(-5, 5); d = a * (x - c) - b * x
    return dict(q=r'Giải phương trình $%d(x%+d)=%dx%+d$.' % (a, -c, b, d), num=x, wrong=[-x, x + 1, Fr(d + a * c, a + b)], e='Bỏ ngoặc, chuyển vế.')
def x25_count(r):
    pool = [(r'$2x+1=2x+3$', 'vô nghiệm'), (r'$3(x-1)=3x-3$', 'vô số nghiệm'), (r'$4x-8=0$', 'một nghiệm'), (r'$x+5=x+5$', 'vô số nghiệm'), (r'$5x=5x+1$', 'vô nghiệm'), (r'$2x-6=x$', 'một nghiệm')]
    s, k = r.choice(pool)
    return dict(q='Phương trình %s' % s, a='có ' + k if k == 'một nghiệm' else k, wrong=[x for x in ['vô nghiệm', 'vô số nghiệm', 'có một nghiệm', 'có hai nghiệm'] if x != ('có ' + k if k == 'một nghiệm' else k)], e='Thu gọn hai vế rồi so sánh.')
add('b25', x25_dec, x25_m, x25_both, x25_count)

# ===== Bài 26 =====
def x26_mix(r):
    a, b = r.choice([(5000, 3000), (8000, 5000), (10000, 6000), (12000, 7000)]); n = r.randint(10, 40); x = r.randint(1, n - 1)
    T = a * x + b * (n - x)
    return dict(q=r'Mua $%d$ quyển vở gồm hai loại giá $%d$ đ và $%d$ đ, hết $%d$ đ. Số quyển loại giá $%d$ đ là' % (n, a, b, T, a), num=x, wrong=[n - x, x + 1, T // a], e=r'$%dx+%d(%d-x)=%d$.' % (a, b, n, T))
def x26_work(r):
    a, b = r.choice([(3, 6), (4, 12), (6, 12), (10, 15), (12, 24), (6, 3)]); t = Fr(a * b, a + b)
    return dict(q=r'Đội A làm xong công việc trong $%d$ ngày, đội B trong $%d$ ngày. Hai đội cùng làm thì xong sau' % (a, b), num=t, unit=r'\text{ ngày}', wrong=[Fr(a + b, 2), a + b, abs(a - b)], e=r'$\dfrac{x}{%d}+\dfrac{x}{%d}=1$.' % (a, b))
def x26_river(r):
    v, c, t1 = r.choice([15, 18, 20, 25]), r.choice([2, 3, 5]), r.randint(2, 5)
    s = (v + c) * t1
    return dict(q=r'Ca nô xuôi dòng hết $%d$ giờ, vận tốc ca nô khi nước yên là $%d$ km/h, vận tốc dòng nước $%d$ km/h. Quãng đường là' % (t1, v, c), num=s, unit=r'\text{ km}', wrong=[(v - c) * t1, v * t1, (v + c) * (t1 + 1)], e=r'$(%d+%d)\cdot%d$.' % (v, c, t1))
def x26_pct(r):
    T, p = r.choice([40, 45, 50]), r.choice([20, 40, 60])
    girls = T * p // 100
    if T * p % 100: return None
    return dict(q=r'Lớp có $%d$ học sinh, số nữ bằng $%d\%%$ số học sinh. Số nam là' % (T, p), num=T - girls, wrong=[girls, T - p, T // 2], e=r'Số nữ $=%d$.' % girls)
add('b26', x26_mix, x26_work, x26_river, x26_pct)

# ===== Bài 27 =====
def x27_table(r):
    a, b = nz(r, -3, 4), r.randint(-5, 5); xs = r.sample(range(-3, 5), 3)
    return dict(q=r'Bảng giá trị của hàm $y=f(x)$: $x=%d\to y=%d$; $x=%d\to y=%d$; $x=%d\to y=?$. Biết $f(x)=%s$, giá trị còn thiếu là' % (xs[0], a * xs[0] + b, xs[1], a * xs[1] + b, xs[2], lin(a, b)), num=a * xs[2] + b, wrong=[a * xs[2] - b, a + b, xs[2]], e='Thay $x$.')
def x27_taxi(r):
    p = r.choice([15, 18, 20, 25]); x = r.randint(2, 12)
    return dict(q=r'Giá vé gửi xe $y$ (nghìn đồng) phụ thuộc số giờ $x$: $y=%d+%dx$. Gửi $%d$ giờ phải trả' % (p // 5, p // 5, x), num=p // 5 * (1 + x), unit=r'\text{ nghìn đồng}', wrong=[p // 5 * x, p // 5 + x, p * x], e='Thay số.')
def x27_dist(r):
    x, y = nz(r, -9, 9), nz(r, -9, 9); w = r.choice(['trục hoành', 'trục tung'])
    return dict(q=r'Khoảng cách từ điểm $M(%d;%d)$ đến %s là' % (x, y, w), num=abs(y) if w == 'trục hoành' else abs(x), wrong=[abs(x) if w == 'trục hoành' else abs(y), abs(x) + abs(y), 0] if abs(x) != abs(y) else [abs(x) + 1, abs(x) + abs(y), 0], e='Trục hoành: dùng $|y|$; trục tung: dùng $|x|$.')
def x27_sym(r):
    x, y = nz(r, -9, 9), nz(r, -9, 9)
    return dict(q=r'Điểm đối xứng với $M(%d;%d)$ qua gốc tọa độ có hoành độ là' % (x, y), num=-x, wrong=[x, -y if -y != -x else y + 1, y], e='Đổi dấu cả hai tọa độ.')
add('b27', x27_table, x27_taxi, x27_dist, x27_sym)

# ===== Bài 28 =====
def x28_phone(r):
    a, b = r.choice([50, 60, 70, 100]), r.choice([1, 2, 3]); x = r.choice([30, 60, 90, 120, 150])
    return dict(q=r'Gói cước điện thoại: $%d$ nghìn đồng/tháng cộng $%d$ nghìn đồng mỗi phút gọi. Gọi $%d$ phút phải trả' % (a, b, x), num=a + b * x, unit=r'\text{ nghìn đồng}', wrong=[b * x, a * x, a + x], e=r'$y=%d+%dx$.' % (a, b))
def x28_tank(r):
    v0, v, t = r.choice([200, 300, 500]), r.choice([10, 15, 20, 25]), r.randint(2, 12)
    return dict(q=r'Bể có $%d$ lít nước, mỗi phút chảy ra $%d$ lít. Lượng nước sau $t$ phút: $y=%d-%dt$. Sau $%d$ phút còn' % (v0, v, v0, v, t), num=v0 - v * t, unit=r'\text{ lít}', wrong=[v0 + v * t, v * t, v0 - v], e='Thay $t$.')
def x28_area(r):
    a = nz(r, 1, 6) * r.choice([1, -1]); b = r.randint(1, 8) * (1 if r.random() < .5 else -1)
    if Fr(b * b, 2 * abs(a)).denominator not in (1, 2, 4): return None
    return dict(q=r'Đường thẳng $y=%s$ cùng hai trục tọa độ tạo thành tam giác có diện tích' % lin(a, b), num=Fr(b * b, 2 * abs(a)), wrong=[Fr(b * b, abs(a)), abs(b), Fr(abs(b), 2)], e=r'Hai cạnh góc vuông $|b|=%d$ và $\left|\dfrac{b}{a}\right|=%s$.' % (abs(b), N(Fr(abs(b), abs(a)))))
def x28_find_ab(r):
    a, b = nz(r, -4, 4), r.randint(-6, 6); x1, x2 = r.sample(range(-3, 4), 2)
    return dict(q=r'Đồ thị $y=ax+b$ đi qua $(%d;%d)$ và $(%d;%d)$. Giá trị $a$ là' % (x1, a * x1 + b, x2, a * x2 + b), num=a, wrong=[b, -a, a + 1], e=r'$a=\dfrac{y_2-y_1}{x_2-x_1}$.')
add('b28', x28_phone, x28_tank, x28_area, x28_find_ab)

# ===== Bài 29 =====
def x29_cut(r):
    a, b = nz(r, -5, 5), r.randint(-6, 6); m = r.randint(-5, 5)
    return dict(q=r'Đường thẳng $y=%s$ cắt trục tung tại cùng một điểm với đường thẳng $y=3x+m$ khi $m=$' % lin(a, b), num=b, wrong=[-b, a, b + 1], e='Cùng tung độ gốc.')
def x29_slope_pts(r):
    x1, y1 = r.randint(-4, 4), r.randint(-4, 4); a = nz(r, -4, 4); dx = r.randint(1, 4)
    return dict(q=r'Hệ số góc của đường thẳng đi qua $A(%d;%d)$ và $B(%d;%d)$ là' % (x1, y1, x1 + dx, y1 + a * dx), num=a, wrong=[-a, a * dx, Fr(dx, a)], e=r'$\dfrac{y_B-y_A}{x_B-x_A}$.')
def x29_par_pt(r):
    a, x, y = nz(r, -4, 4), r.randint(-3, 3), r.randint(-5, 5)
    return dict(q=r'Đường thẳng song song với $y=%s$ và đi qua $(%d;%d)$ có tung độ gốc $b=$' % (lin(a, 100), x, y), num=y - a * x, wrong=[y + a * x, y, a], e=r'$%d=%d\cdot%s+b$.' % (y, a, N(x, True)))
add('b29', x29_cut, x29_slope_pts, x29_par_pt)

# ===== Bài 30–32 =====
def x30_two_coin(r):
    pool = [('ít nhất một mặt ngửa', 3), ('hai mặt giống nhau', 2), ('đúng một mặt ngửa', 2), ('không có mặt ngửa nào', 1)]
    s, k = r.choice(pool)
    return dict(q=r'Tung hai đồng xu. Số kết quả thuận lợi cho biến cố "%s" là' % s, num=k, wrong=[4 - k if 4 - k != k else 3, k + 1, 4], e='Liệt kê SS, SN, NS, NN.')
def x30_two_dice(r):
    s = r.randint(2, 12); k = sum(1 for a in range(1, 7) for b in range(1, 7) if a + b == s)
    return dict(q=r'Gieo hai con xúc xắc. Số kết quả thuận lợi cho biến cố "tổng số chấm bằng $%d$" là' % s, num=k, wrong=[k + 1, 36 - k, s], e='Liệt kê các cặp $(a;b)$.')
def x30_word(r):
    w = r.choice(['TOÁN', 'HỌC', 'SÁCH', 'TRƯỜNG', 'LỚP TÁM'.replace(' ', '')])
    vow = set('AĂÂEÊIOÔƠUƯYÁÀẢÃẠ'); n = len(w); k = sum(c in vow for c in w)
    return dict(q=r'Chọn ngẫu nhiên một chữ cái trong từ "%s" (mỗi chữ là một kết quả). Số kết quả có thể là' % w, num=n, wrong=[n - 1, k, n + 1], e='Đếm các chữ cái.')
def x30_tf(r):
    pool = [('Tung một đồng xu có 2 kết quả có thể.', True), ('Gieo một xúc xắc có 6 kết quả có thể.', True), ('Gieo hai xúc xắc có 12 kết quả có thể.', False), ('Gieo hai xúc xắc có 36 kết quả có thể.', True), ('Tung hai đồng xu có 3 kết quả có thể.', False)]
    s, t = r.choice(pool); return dict(stmt=s, truth=t, e='Đếm theo quy tắc nhân.')
add('b30', x30_two_coin, x30_two_dice, x30_word, x30_tf)
def x31_coin2(r):
    pool = [('ít nhất một mặt ngửa', 3), ('hai mặt khác nhau', 2), ('cả hai mặt sấp', 1)]
    s, k = r.choice(pool)
    return dict(q=r'Tung hai đồng xu cân đối. Xác suất của biến cố "%s" là' % s, num=Fr(k, 4), wrong=[Fr(k, 3), Fr(4 - k, 4) if k != 2 else Fr(1, 4), Fr(1, 2) if k != 2 else Fr(3, 4)], e=r'$\dfrac{%d}{4}$.' % k)
def x31_lottery(r):
    n, w = r.choice([50, 100, 200, 500]), r.randint(1, 10)
    return dict(q=r'Một hộp có $%d$ phiếu, trong đó $%d$ phiếu trúng thưởng. Rút ngẫu nhiên 1 phiếu, xác suất trúng thưởng là' % (n, w), num=Fr(w, n), wrong=[Fr(n - w, n), Fr(1, n), Fr(w, n - w)], e=r'$\dfrac{%d}{%d}$.' % (w, n))
def x31_comp(r):
    p = r.choice([Fr(1, 4), Fr(2, 5), Fr(3, 10), Fr(1, 3), Fr(5, 8)])
    return dict(q=r'Xác suất trời mưa ngày mai là $%s$. Xác suất ngày mai không mưa là' % N(p), num=1 - p, wrong=[p, Fr(1, 2) if 1 - p != Fr(1, 2) else Fr(1, 4), 1 - p + Fr(1, 10)], e='Hai biến cố đối có tổng xác suất bằng 1.')
add('b31', x31_coin2, x31_lottery, x31_comp)
def x32_quality(r):
    n, k = r.choice([200, 400, 500, 1000]), r.choice([2, 4, 5, 8, 10, 20]); M = r.choice([5000, 10000, 20000])
    v = Fr(k * M, n)
    return dict(q=r'Kiểm tra $%d$ bóng đèn thấy $%d$ bóng hỏng. Một lô $%d$ bóng ước tính có bao nhiêu bóng hỏng?' % (n, k, M), num=v, wrong=[k, v * 2, M - v], e=r'$\dfrac{%d}{%d}\cdot%d$.' % (k, n, M))
def x32_fish(r):
    m, n, k = r.choice([50, 100, 200]), r.choice([100, 200]), r.choice([5, 10, 20, 25])
    v = Fr(m * n, k)
    return dict(q=r'Bắt $%d$ con cá, đánh dấu rồi thả lại hồ. Lần sau bắt $%d$ con thấy $%d$ con có dấu. Ước tính số cá trong hồ là' % (m, n, k), num=v, unit=r'\text{ con}', wrong=[m + n, m * k, Fr(n * k, m)], e=r'$\dfrac{%d}{x}\approx\dfrac{%d}{%d}$.' % (m, k, n))
def x32_free(r):
    n = r.choice([20, 40, 50, 100]); k = r.randint(1, n - 1)
    return dict(q=r'Một cầu thủ sút $%d$ quả phạt đền, vào $%d$ quả. Xác suất thực nghiệm sút trượt là' % (n, k), num=Fr(n - k, n), wrong=[Fr(k, n), Fr(n - k, k), Fr(1, n)], e=r'$\dfrac{%d}{%d}$.' % (n - k, n))
add('b32', x32_quality, x32_fish, x32_free)

# ===== Bài 33–37 =====
def x33_map(r):
    k, a = r.choice([2, 3, 4, 5]), r.randint(2, 10)
    return dict(q=r'Mô hình tam giác $ABC$ được phóng to thành $\triangle A^\prime B^\prime C^\prime\backsim\triangle ABC$ với tỉ số $%d$. Nếu $AB=%d$ cm thì $A^\prime B^\prime$ dài' % (k, a), num=k * a, unit=r'\text{ cm}', wrong=[a + k, Fr(a, k), k * k * a], e=r'$%d\cdot%d$.' % (k, a))
def x33_ang(r):
    a, b = r.randint(30, 90), r.randint(30, 80)
    if a + b >= 170: return None
    return dict(q=r"$\triangle A'B'C'\backsim\triangle ABC$, $\hat A=%d^\circ$, $\hat B=%d^\circ$. Số đo $\hat C'$ là" % (a, b), num=180 - a - b, unit=r'^\circ', wrong=[a, b, 180 - a], e='Góc tương ứng bằng nhau.')
def x33_k(r):
    a, b = r.randint(2, 9), r.randint(2, 9)
    if a == b: return None
    return dict(q=r"$\triangle A'B'C'\backsim\triangle ABC$, $A'B'=%d$, $AB=%d$. Tỉ số đồng dạng của $\triangle A'B'C'$ so với $\triangle ABC$ là" % (a, b), num=Fr(a, b), wrong=[Fr(b, a), Fr(a, a + b), a - b if a > b else b - a], e=r"$k=\dfrac{A'B'}{AB}$.")
def x33_per2(r):
    sides = sorted(r.sample(range(3, 12), 3))
    if sides[0] + sides[1] <= sides[2]: return None
    k = r.choice([2, 3, Fr(1, 2), Fr(3, 2)])
    return dict(q=r"$\triangle ABC$ có ba cạnh $%d, %d, %d$; $\triangle A'B'C'\backsim\triangle ABC$ theo tỉ số $%s$. Chu vi $\triangle A'B'C'$ là" % (*sides, N(k)), num=k * sum(sides), wrong=[sum(sides), k * k * sum(sides), sum(sides) / k], e='Chu vi nhân $k$.')
add('b33', x33_map, x33_ang, x33_k, x33_per2)
def x34_shadow(r):
    h, s, S = r.choice([1.5, 1.6, 1.8, 2]), r.choice([1, 1.2, 2, 2.5]), r.randint(4, 30)
    H = round(h * S / s, 2)
    if abs(H * 10 - round(H * 10)) > 1e-9: return None
    return dict(q=r'Một người cao $%s$ m có bóng dài $%s$ m; cùng lúc bóng tòa nhà dài $%d$ m. Hai tam giác tạo bởi vật và bóng đồng dạng (g.g). Tòa nhà cao' % (N(h), N(s), S), num=H, unit=r'\text{ m}', wrong=[round(S * s / h, 2), round(H + h, 2), S], e=r'$\dfrac{H}{%s}=\dfrac{%d}{%s}$.' % (N(h), S, N(s)))
def x34_trap(r):
    a, b = r.randint(2, 8), r.randint(9, 16); k = r.randint(1, 3)
    # hình thang AB // CD, giao điểm đường chéo O: OA/OC = AB/CD
    oc = b * k
    return dict(q=r'Hình thang $ABCD$ ($AB\parallel CD$), $AB=%d$, $CD=%d$, $O$ là giao điểm hai đường chéo, $OC=%d$. Độ dài $OA$ là' % (a, b, oc), num=a * k, wrong=[Fr(oc * b, a), oc - a, b * k - a], e=r'$\triangle OAB\backsim\triangle OCD$ (g.g).')
def x34_tf(r):
    a, b = r.randint(40, 80), r.randint(40, 80); c = 180 - a - b; ok = r.random() < .5
    d = b if ok else b + r.choice([5, 10])
    if 180 - a - d <= 0: return None
    return dict(stmt=r'$\triangle ABC$ có $\hat A=%d^\circ, \hat B=%d^\circ$ và $\triangle DEF$ có $\hat D=%d^\circ, \hat F=%d^\circ$ thì hai tam giác đồng dạng.' % (a, b, a, 180 - a - d), truth=ok, e='Kiểm tra hai cặp góc bằng nhau.')
add('b34', x34_shadow, x34_trap, x34_tf)
def x35_tree(r):
    a, b, c = r.choice(TRIPLES); k = r.choice([Fr(1, 2), 1])
    return dict(q=r'Một cây bị gió bẻ gãy, ngọn chạm đất cách gốc $%s$ m, chỗ gãy cách gốc $%s$ m. Chiều cao ban đầu của cây là' % (N(b * k), N(a * k)), num=(a + c) * k, unit=r'\text{ m}', wrong=[c * k, (a + b) * k, (b + c) * k], e=r'Đoạn gãy $=\sqrt{%s^2+%s^2}=%s$.' % (N(a * k), N(b * k), N(c * k)))
def x35_boat(r):
    a, b, c = r.choice(TRIPLES); k = r.randint(1, 5)
    return dict(q=r'Một tàu đi về hướng Đông $%d$ km rồi hướng Bắc $%d$ km. Khoảng cách từ tàu đến điểm xuất phát là' % (a * k, b * k), num=c * k, unit=r'\text{ km}', wrong=[(a + b) * k, c * k + k, (b - a) * k], e=r'$\sqrt{%d^2+%d^2}$.' % (a * k, b * k))
def x35_diag(r):
    a = r.randint(1, 12)
    return dict(q=r'Bình phương độ dài đường chéo của hình vuông cạnh $%d$ cm là' % a, num=2 * a * a, unit=r'\text{ cm}^2', wrong=[a * a, 4 * a * a, 2 * a], e=r'$%d^2+%d^2$.' % (a, a))
def x35_iso(r):
    a, b, c = r.choice(TRIPLES)
    return dict(q=r'Tam giác cân có cạnh bên $%d$ và đường cao ứng với đáy bằng $%d$. Độ dài đáy là' % (c, b), num=2 * a, wrong=[a, c - b, 2 * c], e=r'Nửa đáy $=\sqrt{%d^2-%d^2}=%d$.' % (c, b, a))
add('b35', x35_tree, x35_boat, x35_diag, x35_iso)
def x36_pole(r):
    h, d, D = r.choice([1.5, 1.6, 2]), r.choice([1, 2, 3]), r.randint(5, 30)
    H = round(h * (D + d) / d, 2)
    return dict(q=r'Cọc cao $%s$ m đặt cách đèn đường $%d$ m, bóng cọc dài $%d$ m (đầu bóng trùng đầu bóng do đèn tạo ra). Đèn cao' % (N(h), D, d), num=H, unit=r'\text{ m}', wrong=[round(h * D / d, 2), round(H + 1, 2), D], e=r'$\dfrac{H}{%s}=\dfrac{%d}{%d}$.' % (N(h), D + d, d))
def x36_ratio(r):
    k = r.choice([2, 3, 4, Fr(1, 2), Fr(2, 3)]); h = r.randint(2, 12)
    return dict(q=r'Hai tam giác vuông đồng dạng tỉ số $%s$. Đường cao của tam giác thứ hai là $%d$ cm. Đường cao tương ứng của tam giác thứ nhất là' % (N(k), h), num=k * h, unit=r'\text{ cm}', wrong=[k * k * h, h / k, h + k], e='Tỉ số đường cao bằng $k$.')
def x36_hyp(r):
    a, b, c = r.choice(TRIPLES)
    return dict(q=r'$\triangle ABC$ vuông tại $A$, đường cao $AH$, $AB=%d$, $BC=%d$. Độ dài $BH$ là' % (a, c), num=Fr(a * a, c), wrong=[Fr(b * b, c), Fr(a * b, c), Fr(c, 2)], e=r'$AB^2=BH\cdot BC$.')
add('b36', x36_pole, x36_ratio, x36_hyp)
def x37_model(r):
    s, L = r.choice([50, 100, 200, 500]), r.choice([20, 40, 60, 80, 100])
    return dict(q=r'Mô hình ô tô tỉ lệ $1:%d$ dài $%s$ cm. Chiều dài thật của ô tô là' % (s, N(Fr(L * 100, s))), num=Fr(L, 10), unit=r'\text{ m}', wrong=[L, Fr(L, 100), Fr(L * 10, s)], e=r'$%s\cdot%d$ cm.' % (N(Fr(L * 100, s)), s))
def x37_area(r):
    k, S = r.choice([2, 3, Fr(1, 2), Fr(3, 2)]), r.randint(4, 40)
    return dict(q=r'Phóng to một bức ảnh diện tích $%d$ cm² theo tỉ số $%s$. Diện tích ảnh mới là' % (S, N(k)), num=k * k * S, unit=r'\text{ cm}^2', wrong=[k * S, S + k, 2 * k * S], e='Diện tích nhân $k^2$.')
def x37_k(r):
    a, b = r.randint(2, 9), r.randint(2, 9)
    if a == b: return None
    return dict(q=r"Phép vị tự tâm $O$ biến $M$ thành $M'$ với $OM=%d$, $OM'=%d$. Tỉ số vị tự là" % (a, b), num=Fr(b, a), wrong=[Fr(a, b), b - a if b > a else a - b, Fr(b, a + b)], e=r"$k=\dfrac{OM'}{OM}$.")
add('b37', x37_model, x37_area, x37_k)

# ===== Bài 38–39 =====
def x38_tent(r):
    a, d = r.randint(2, 6), r.choice([2, 2.5, 3, 3.5, 4])
    return dict(q=r'Một chiếc lều hình chóp tam giác đều có cạnh đáy $%d$ m, trung đoạn $%s$ m. Diện tích vải làm ba mặt bên là' % (a, N(d)), num=round(1.5 * a * d, 2), unit=r'\text{ m}^2', wrong=[round(3 * a * d, 2), round(a * d, 2), round(1.5 * a * d + a, 2)], e=r'$S_{xq}=p\cdot d$.')
def x38_tp(r):
    a, d = r.choice([2, 4, 6, 8]), r.randint(3, 12)
    # dùng S đáy cho sẵn
    Sd = r.randint(2, 30)
    return dict(q=r'Hình chóp tam giác đều có cạnh đáy $%d$ cm, trung đoạn $%d$ cm, diện tích đáy $%d$ cm². Diện tích toàn phần là' % (a, d, Sd), num=Fr(3 * a * d, 2) + Sd, unit=r'\text{ cm}^2', wrong=[Fr(3 * a * d, 2), 3 * a * d + Sd, a * d + Sd], e=r'$S_{xq}+S_{đáy}$.')
def x38_h(r):
    Sd, h = r.randint(3, 20), r.randint(2, 12)
    return dict(q=r'Hình chóp tam giác đều có thể tích $%s$ cm³, diện tích đáy $%d$ cm². Chiều cao là' % (N(Fr(Sd * h, 3)), Sd), num=h, unit=r'\text{ cm}', wrong=[Fr(Sd * h, 3 * Sd) if h % 3 else h + 1, 3 * h, Fr(h, 3)], e=r'$h=\dfrac{3V}{S}$.')
def x38_sum(r):
    a = r.randint(2, 15); return dict(q=r'Tổng độ dài tất cả các cạnh của hình chóp tam giác đều có cạnh đáy và cạnh bên đều bằng $%d$ cm là' % a, num=6 * a, unit=r'\text{ cm}', wrong=[3 * a, 4 * a, 8 * a], e='6 cạnh bằng nhau.')
add('b38', x38_tent, x38_tp, x38_h, x38_sum)
def x39_pyr(r):
    a, b, c = r.choice([(5, 12, 13), (3, 4, 5), (8, 15, 17)]); k = r.choice([1, 2, 10])
    A, h = 2 * a * k, b * k
    return dict(q=r'Một kim tự tháp mô hình dạng chóp tứ giác đều, cạnh đáy $%d$ cm, cao $%d$ cm. Thể tích là' % (A, h), num=Fr(A * A * h, 3), unit=r'\text{ cm}^3', wrong=[A * A * h, Fr(A * h, 3), Fr(A * A * h, 2)], e=r'$\dfrac13\cdot%d^2\cdot%d$.' % (A, h))
def x39_roof(r):
    a, d = r.randint(4, 12), r.randint(3, 10); p = r.choice([100, 120, 150, 200])
    return dict(q=r'Mái che hình chóp tứ giác đều có cạnh đáy $%d$ m, trung đoạn $%d$ m. Lợp mái giá $%d$ nghìn đồng/m², chi phí là' % (a, d, p), num=2 * a * d * p, unit=r'\text{ nghìn đồng}', wrong=[4 * a * d * p, a * d * p, (2 * a * d + a * a) * p], e=r'$S_{xq}=%d$ m².' % (2 * a * d))
def x39_sand(r):
    a, h = r.randint(2, 6), r.randint(2, 9)
    return dict(q=r'Đống cát hình chóp tứ giác đều có cạnh đáy $%d$ m, cao $%d$ m. Cần bao nhiêu chuyến xe chở $2$ m³ mỗi chuyến để chở hết?' % (a, h), num=math.ceil(a * a * h / 6), unit=r'\text{ chuyến}', wrong=[math.ceil(a * a * h / 2), a * a * h, math.ceil(a * a * h / 6) + 1], e=r'$V=%s$ m³, chia cho $2$ rồi làm tròn lên.' % N(Fr(a * a * h, 3)))
def x39_lat(r):
    a, d = r.randint(2, 10), r.randint(2, 10); ok = r.random() < .5
    return dict(stmt=r'Hình chóp tứ giác đều cạnh đáy $%d$, trung đoạn $%d$ có diện tích xung quanh bằng $%d$.' % (a, d, 2 * a * d if ok else 4 * a * d), truth=ok, e=r'$S_{xq}=2a\cdot d$.')
add('b39', x39_pyr, x39_roof, x39_sand, x39_lat)

# bổ sung cho bài còn ít dạng
def x18_sum(r):
    a, b, c = r.randint(5, 30), r.randint(5, 30), r.randint(5, 30)
    return dict(q=r'Kết quả khảo sát: $%d$ bạn chọn A, $%d$ bạn chọn B, $%d$ bạn chọn C. Lựa chọn A chiếm bao nhiêu phần (phân số) tổng số phiếu?' % (a, b, c), num=Fr(a, a + b + c), wrong=[Fr(a, b + c), Fr(b, a + b + c), Fr(1, 3) if Fr(a, a + b + c) != Fr(1, 3) else Fr(1, 2)], e=r'$\dfrac{%d}{%d}$.' % (a, a + b + c))
add('b18', x18_sum)
def x30_ball(r):
    a, b = r.randint(1, 9), r.randint(1, 9)
    return dict(q=r'Hộp có $%d$ bi đỏ đánh số và $%d$ bi xanh đánh số. Lấy 1 bi. Số kết quả thuận lợi cho biến cố "lấy được bi xanh" là' % (a, b), num=b, wrong=[a, a + b, b + 1], e='Mỗi bi xanh là một kết quả thuận lợi.')
add('b30', x30_ball)
