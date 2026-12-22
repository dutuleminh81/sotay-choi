from core import *
G = {}
V = ['x', 'y', 'z']
def mono(r, maxe=4):
    ex = [r.randint(0, maxe) for _ in range(3)]
    if sum(ex) == 0: ex[0] = 1
    return ex
def mstr(ex):
    s = ''
    for v, e in zip(V, ex):
        if e == 1: s += v
        elif e > 1: s += '%s^%d' % (v, e)
    return s
def mono_s(c, ex): return term(c, mstr(ex), True)

# ---------- Bài 1. Đơn thức ----------
def b1_deg(r):
    c = nz(r, -9, 9); ex = mono(r)
    return dict(q=r'Bậc của đơn thức $%s$ là' % mono_s(c, ex), num=sum(ex), wrong=[max(ex), sum(ex) + 1, c if c > 0 and c != sum(ex) else sum(ex) + 2], e='Bậc bằng tổng số mũ của các biến.')
def b1_coef(r):
    a, b = nz(r, -6, 6), nz(r, -6, 6); e1, e2 = mono(r, 3), mono(r, 3)
    return dict(q=r'Hệ số của đơn thức thu gọn của $%s\cdot(%s)$ là' % (mono_s(a, e1), mono_s(b, e2)), num=a * b, wrong=[a + b, -a * b, a * b + 1], e=r'Nhân các hệ số: $%s\cdot %s=%s$.' % (N(a), N(b, True), N(a * b)))
def b1_val(r):
    c = nz(r, -5, 5); p, q = r.randint(1, 3), r.randint(1, 2); x, y = nz(r, -3, 3), nz(r, -3, 3)
    v = c * x ** p * y ** q
    return dict(q=r'Giá trị của đơn thức $%s$ tại $x=%s$, $y=%s$ là' % (mono_s(c, [p, q, 0]), N(x), N(y)), num=v, wrong=[-v, c * x * p * (y * q if q else 1), v + c], e=r'Thay số: $%s\cdot%s^{%d}\cdot%s^{%d}=%s$.' % (N(c), N(x, True), p, N(y, True), q, N(v)))
def b1_sum(r):
    ex = mono(r, 3); a, b, c = nz(r, -9, 9), nz(r, -9, 9), nz(r, -9, 9); m = mstr(ex)
    s = a + b - c
    if s == 0: return None
    return dict(q=r'Thu gọn $%s%s%s$ được' % (term(a, m, True), term(b, m), term(-c, m)), a='$' + term(s, m, True) + '$',
                wrong=['$' + term(a + b + c, m, True) + '$' if a + b + c else '$0$', '$' + term(s, m + 'x' if 'x' not in m else m + 'y', True) + '$', '$' + term(-s, m, True) + '$'], e='Cộng, trừ các hệ số, giữ nguyên phần biến.')
def b1_mul(r):
    a, b = nz(r, -5, 5), nz(r, -5, 5); e1, e2 = mono(r, 3), mono(r, 3); e = [i + j for i, j in zip(e1, e2)]
    return dict(q=r'Tích $%s\cdot %s$ bằng' % (mono_s(a, e1), mono_s(b, e2) if b > 0 else '(' + mono_s(b, e2) + ')'), a='$' + mono_s(a * b, e) + '$',
                wrong=['$' + mono_s(a + b if a + b else 1, e) + '$', '$' + mono_s(a * b, [i * j for i, j in zip(e1, e2)] if any(i * j for i, j in zip(e1, e2)) else [1, 1, 1]) + '$', '$' + mono_s(-a * b, e) + '$'], e='Nhân hệ số với hệ số, cộng số mũ của cùng biến.')
def b1_like(r):
    ex = mono(r, 3); m = mstr(ex); c = nz(r, -7, 7)
    sw = ex[:]; i = r.randrange(3); sw[i] += 1; ok = r.random() < .5
    other = term(nz(r, -7, 7), m if ok else mstr(sw), True)
    return dict(stmt=r'Hai đơn thức $%s$ và $%s$ đồng dạng.' % (term(c, m, True), other), truth=ok, e='Đồng dạng khi có cùng phần biến (hệ số khác 0).')
G['b1'] = [b1_deg, b1_coef, b1_val, b1_sum, b1_mul, b1_like]

# ---------- Bài 2. Đa thức ----------
def b2_deg(r):
    terms = [(nz(r, -7, 7), mono(r, 4)) for _ in range(3)]
    d = max(sum(e) for c, e in terms)
    s = ''.join(term(c, mstr(e), i == 0) for i, (c, e) in enumerate(terms))
    if len(set(mstr(e) for c, e in terms)) < 3: return None
    return dict(q=r'Bậc của đa thức $%s$ là' % s, num=d, wrong=[d + 1, d - 1, sum(sum(e) for c, e in terms)], e='Bậc của đa thức thu gọn là bậc cao nhất của các hạng tử.')
def b2_cancel(r):
    a, b, c = nz(r, -6, 6), nz(r, -6, 6), nz(r, -6, 6); k = r.randint(3, 5)
    s = term(a, 'x^%d' % k, True) + term(b, 'x^2') + term(c, 'x') + term(-a, 'x^%d' % k)
    return dict(q=r'Bậc của đa thức $%s$ (sau khi thu gọn) là' % s, num=2, wrong=[k, k * 2, 1], e=r'Hai hạng tử bậc $%d$ triệt tiêu, còn $%s$.' % (k, poly([b, c, 0])))
def b2_val(r):
    a, b, c = nz(r, -4, 4), r.randint(-6, 6), r.randint(-9, 9); x = nz(r, -3, 3)
    v = a * x * x + b * x + c
    return dict(q=r'Giá trị của đa thức $%s$ tại $x=%s$ là' % (poly([a, b, c]), N(x)), num=v, wrong=[a * x * x - b * x + c, -a * x * x + b * x + c, v + 1], e=r'Thay $x=%s$: $%s$.' % (N(x), N(v)))
def b2_val2(r):
    a, b = nz(r, -4, 4), nz(r, -4, 4); x, y = nz(r, -3, 3), nz(r, -3, 3)
    v = a * x * x * y + b * x * y
    return dict(q=r'Giá trị của $%s%s$ tại $x=%s, y=%s$ là' % (term(a, 'x^2y', True), term(b, 'xy'), N(x), N(y)), num=v, wrong=[-v, v + a, a * x * y + b * x * y], e=r'$=%s$.' % N(v))
def b2_collect(r):
    a, b, c, d = nz(r, -6, 6), nz(r, -6, 6), nz(r, -6, 6), nz(r, -6, 6)
    if a + c == 0 or b + d == 0: return None
    return dict(q=r'Thu gọn $%s%s%s%s$, hệ số của $x$ là' % (term(a, 'x^2', True), term(b, 'x'), term(c, 'x^2'), term(d, 'x')), num=b + d, wrong=[a + c, b - d, a + b + c + d], e=r'$%s$.' % poly([a + c, b + d, 0]))
def b2_stmt(r):
    k = r.randint(2, 5); ok = r.random() < .5
    return dict(stmt=r'Đa thức $x^{%d}-x^{%d}+%d$ có bậc là $%d$.' % (k, k, k, k if not ok else 0), truth=ok, e=r'Sau thu gọn còn hằng số $%d$, đa thức bậc $0$.' % k)
G['b2'] = [b2_deg, b2_cancel, b2_val, b2_val2, b2_collect, b2_stmt]

# ---------- Bài 3. Cộng trừ đa thức ----------
def b3_add(r):
    A = [r.randint(-6, 6) for _ in range(3)]; B = [r.randint(-6, 6) for _ in range(3)]
    if A[0] == 0 or B[0] == 0: return None
    S = [a + b for a, b in zip(A, B)]; D = [a - b for a, b in zip(A, B)]
    return dict(q=r'$(%s)+(%s)$ bằng' % (poly(A), poly(B)), a='$' + poly(S) + '$', wrong=['$' + poly(D) + '$', '$' + poly([S[0], -S[1], S[2]]) + '$', '$' + poly([S[0], S[1], -S[2]]) + '$'], e='Bỏ ngoặc rồi cộng các hạng tử đồng dạng.')
def b3_sub(r):
    A = [r.randint(-6, 6) for _ in range(3)]; B = [r.randint(-6, 6) for _ in range(3)]
    if A[0] == 0 or B[0] == 0: return None
    D = [a - b for a, b in zip(A, B)]; W = [A[0] - B[0], A[1] + B[1], A[2] + B[2]]
    return dict(q=r'$(%s)-(%s)$ bằng' % (poly(A), poly(B)), a='$' + poly(D) + '$', wrong=['$' + poly(W) + '$', '$' + poly([a + b for a, b in zip(A, B)]) + '$', '$' + poly([-d for d in D]) + '$'], e='Trước ngoặc có dấu trừ: đổi dấu mọi hạng tử trong ngoặc.')
def b3_val(r):
    A = [nz(r, -5, 5), r.randint(-5, 5), r.randint(-5, 5)]; B = [nz(r, -5, 5), r.randint(-5, 5), r.randint(-5, 5)]; x = nz(r, -3, 3)
    v = sum((a - b) * x ** (2 - i) for i, (a, b) in enumerate(zip(A, B)))
    return dict(q=r'Cho $A=%s$, $B=%s$. Giá trị của $A-B$ tại $x=%s$ là' % (poly(A), poly(B), N(x)), num=v, wrong=[sum((a + b) * x ** (2 - i) for i, (a, b) in enumerate(zip(A, B))), -v, v + 2], e=r'$A-B=%s$, thay $x=%s$ được $%s$.' % (poly([a - b for a, b in zip(A, B)]), N(x), N(v)))
def b3_find(r):
    A = [nz(r, -5, 5), r.randint(-5, 5), r.randint(-5, 5)]; S = [r.randint(-5, 5) for _ in range(3)]; x = r.randint(-2, 3)
    P = [s - a for s, a in zip(S, A)]; v = sum(p * x ** (2 - i) for i, p in enumerate(P))
    return dict(q=r'Tìm đa thức $P$ biết $P+(%s)=%s$. Giá trị của $P$ tại $x=%s$ là' % (poly(A), poly(S), N(x)), num=v, wrong=[sum((s + a) * x ** (2 - i) for i, (s, a) in enumerate(zip(S, A))), -v, v + 1], e=r'$P=%s$.' % poly(P))
def b3_per(r):
    a, b, c, d = r.randint(1, 5), r.randint(1, 9), r.randint(1, 5), r.randint(1, 9)
    return dict(q=r'Hình chữ nhật có hai cạnh $%s$ và $%s$. Chu vi là $mx+n$ với $m+n=$' % (lin(a, b), lin(c, d)), num=2 * (a + c) + 2 * (b + d), wrong=[a + b + c + d, 2 * (a + c), (a + c) + 2 * (b + d)], e=r'$2(%s)=%s$.' % (lin(a + c, b + d), lin(2 * (a + c), 2 * (b + d))))
G['b3'] = [b3_add, b3_sub, b3_val, b3_find, b3_per]

# ---------- Bài 4. Nhân đa thức ----------
def b4_bin(r):
    a, b = nz(r, -9, 9), nz(r, -9, 9)
    return dict(q=r'$(x%s)(x%s)$ bằng' % (('+' if a > 0 else '') + str(a), ('+' if b > 0 else '') + str(b)), a='$' + poly([1, a + b, a * b]) + '$', wrong=['$' + poly([1, a * b, a + b]) + '$', '$' + poly([1, a + b, -a * b]) + '$', '$' + poly([1, -(a + b), a * b]) + '$'], e='Nhân từng hạng tử rồi thu gọn.')
def b4_coef(r):
    a, b, c, d = nz(r, -5, 5), nz(r, -7, 7), nz(r, -5, 5), nz(r, -7, 7)
    return dict(q=r'Hệ số của $x$ trong khai triển $(%s)(%s)$ là' % (lin(a, b), lin(c, d)), num=a * d + b * c, wrong=[a * c, b * d, a * d - b * c], e=r'Hệ số của $x$: $%s\cdot%s+%s\cdot%s$.' % (N(a), N(d, True), N(b), N(c, True)))
def b4_mono(r):
    k, a, b, c = nz(r, -5, 5), nz(r, -5, 5), r.randint(-6, 6), r.randint(-6, 6)
    return dict(q=r'$%s(%s)$ bằng' % (term(k, 'x', True), poly([a, b, c])), a='$' + poly([k * a, k * b, k * c, 0]) + '$', wrong=['$' + poly([k * a, k * b, k * c]) + '$', '$' + poly([k * a, -k * b, k * c, 0]) + '$', '$' + poly([k * a, b, c, 0]) + '$'], e='Nhân đơn thức với từng hạng tử.')
def b4_val(r):
    a, b = nz(r, -6, 6), nz(r, -6, 6); x = r.randint(-4, 6)
    return dict(q=r'Giá trị của $(x%s)(x%s)$ tại $x=%s$ là' % (('+' if a > 0 else '') + str(a), ('+' if b > 0 else '') + str(b), N(x)), num=(x + a) * (x + b), wrong=[(x + a) + (x + b), x * x + a * b, (x - a) * (x - b)], e=r'$(%s)\cdot(%s)$.' % (N(x + a), N(x + b)))
def b4_const(r):
    a, b = nz(r, 1, 6), nz(r, 1, 6)
    return dict(q=r'Biểu thức $(x+%d)(x+%d)-x(x+%d)$ có giá trị không phụ thuộc $x$, bằng' % (a, b, a + b), num=a * b, wrong=[a + b, a * b + a + b, 0], e=r'$x^2+%dx+%d-x^2-%dx=%d$.' % (a + b, a * b, a + b, a * b))
def b4_area(r):
    a, b, x = r.randint(1, 6), r.randint(1, 6), r.randint(2, 9)
    return dict(q=r'Diện tích hình chữ nhật có cạnh $x+%d$ và $x+%d$ (cm) khi $x=%d$ là' % (a, b, x), num=(x + a) * (x + b), unit=r'\text{ cm}^2', wrong=[2 * (2 * x + a + b), x * x + a * b, (x + a) + (x + b)], e=r'$%d\cdot%d$.' % (x + a, x + b))
G['b4'] = [b4_bin, b4_coef, b4_mono, b4_val, b4_const, b4_area]

# ---------- Bài 5. Chia đa thức cho đơn thức ----------
def b5_mono(r):
    k = nz(r, -4, 4); q_ = nz(r, -5, 5); e2 = mono(r, 2); e1 = [i + r.randint(0, 2) for i in e2]
    e = [i - j for i, j in zip(e1, e2)]
    res = mono_s(q_, e) if any(e) else N(q_)
    return dict(q=r'$%s:%s$ bằng' % (mono_s(k * q_, e1), mono_s(k, e2) if k > 0 else '(' + mono_s(k, e2) + ')'), a='$' + res + '$', wrong=['$' + mono_s(-q_, e) + '$' if any(e) else '$' + N(-q_) + '$', '$' + mono_s(k * q_ * k, e) + '$' if any(e) else '$' + N(q_ + 1) + '$', '$' + mono_s(q_, [i + j for i, j in zip(e1, e2)]) + '$'], e='Chia hệ số, trừ số mũ.')
def b5_exp(r):
    m, n = r.randint(3, 9), r.randint(1, 3)
    return dict(q=r'Số mũ của $x$ trong $x^{%d}:x^{%d}$ là' % (m + n, n), num=m, wrong=[m + 2 * n, (m + n) // n if (m + n) % n == 0 and (m + n) // n != m else m + 1, m - 1], e='Trừ số mũ.')
def b5_poly(r):
    k = nz(r, 1, 4); a, b, c = nz(r, -5, 5), nz(r, -5, 5), nz(r, -5, 5); x = nz(r, -3, 3)
    v = a * x * x + b * x + c
    return dict(q=r'Giá trị của $(%s):%s$ tại $x=%s$ là' % (poly([k * a, k * b, k * c, 0]), term(k, 'x', True), N(x)), num=v, wrong=[v * k, -v, a * x * x + b * x], e=r'Thương là $%s$.' % poly([a, b, c]))
def b5_div(r):
    e2 = mono(r, 2); e1 = [i + r.randint(-1, 2) for i in e2]; ok = all(i >= j for i, j in zip(e1, e2)) and min(e1) >= 0
    if min(e1) < 0: return None
    return dict(stmt=r'Đơn thức $%s$ chia hết cho đơn thức $%s$.' % (mono_s(nz(r, 2, 9), e1), mono_s(nz(r, 1, 3), e2)), truth=ok, e='Chia hết khi mỗi biến của đơn thức chia có số mũ không lớn hơn trong đơn thức bị chia.')
G['b5'] = [b5_mono, b5_exp, b5_poly, b5_div]

# ---------- Bài 6. Bình phương, hiệu hai bình phương ----------
def b6_sq(r):
    a, b = r.randint(1, 5), nz(r, -9, 9)
    return dict(q=r'Khai triển $(%s)^2$ được' % lin(a, b), a='$' + poly([a * a, 2 * a * b, b * b]) + '$', wrong=['$' + poly([a * a, 0, b * b]) + '$', '$' + poly([a * a, a * b, b * b]) + '$', '$' + poly([a * a, -2 * a * b, b * b]) + '$'], e=r'$(A+B)^2=A^2+2AB+B^2$.')
def b6_fast(r):
    n = r.choice([10, 20, 30, 40, 50, 60, 70, 80, 90, 100, 200]); d = r.randint(1, 4) * r.choice([1, -1])
    return dict(q=r'Tính nhanh $%d^2$' % (n + d), num=(n + d) ** 2, wrong=[n * n + d * d, n * n + 2 * n * d, (n + d) ** 2 + 10], e=r'$(%d%+d)^2=%d%+d+%d$.' % (n, d, n * n, 2 * n * d, d * d))
def b6_diff(r):
    n = r.choice([20, 30, 40, 50, 60, 70, 80, 100]); d = r.randint(1, 5)
    return dict(q=r'Tính nhanh $%d\cdot%d$' % (n + d, n - d), num=n * n - d * d, wrong=[n * n + d * d, n * n - d, n * n], e=r'$(%d+%d)(%d-%d)=%d^2-%d^2$.' % (n, d, n, d, n, d))
def b6_fac(r):
    a = r.randint(1, 12)
    return dict(q=r'$x^2-%d$ bằng' % (a * a), a='$(x-%d)(x+%d)$' % (a, a), wrong=['$(x-%d)^2$' % a, '$(x-%d)(x+%d)$' % (a * a, a * a) if a > 1 else '$(x+1)^2$', '$(x+%d)^2$' % a], e='Hiệu hai bình phương.')
def b6_val(r):
    a = r.randint(1, 9); x = r.choice([100 - a, 1000 - a, 50 - a, 20 - a])
    return dict(q=r'Giá trị của $x^2+%dx+%d$ tại $x=%d$ là' % (2 * a, a * a, x), num=(x + a) ** 2, wrong=[(x + a) ** 2 - 1, x * x + a * a, (x + a) * 2], e=r'$=(x+%d)^2=%d^2$.' % (a, x + a))
def b6_ab(r):
    s, p = r.randint(2, 9), r.randint(1, 9)
    return dict(q=r'Cho $a+b=%d$, $ab=%d$. Giá trị $a^2+b^2$ là' % (s, p), num=s * s - 2 * p, wrong=[s * s - p, s * s + 2 * p, s * s], e=r'$a^2+b^2=(a+b)^2-2ab$.')
def b6_tf(r):
    a = r.randint(2, 9); ok = r.random() < .5
    return dict(stmt=r'$(x+%d)^2=x^2+%s$ với mọi $x$.' % (a, ('%dx+%d' % (2 * a, a * a)) if ok else str(a * a)), truth=ok, e=r'$(x+%d)^2=x^2+%dx+%d$.' % (a, 2 * a, a * a))
G['b6'] = [b6_sq, b6_fast, b6_diff, b6_fac, b6_val, b6_ab, b6_tf]

# ---------- Bài 7. Lập phương ----------
def b7_exp(r):
    b = nz(r, -4, 4)
    return dict(q=r'Khai triển $(x%+d)^3$ được' % b, a='$' + poly([1, 3 * b, 3 * b * b, b ** 3]) + '$', wrong=['$' + poly([1, 0, 0, b ** 3]) + '$', '$' + poly([1, 3 * b, 3 * b, b ** 3]) + '$', '$' + poly([1, -3 * b, 3 * b * b, b ** 3]) + '$'], e=r'$(a+b)^3=a^3+3a^2b+3ab^2+b^3$.')
def b7_coef(r):
    a, b = r.randint(1, 3), nz(r, -4, 4)
    return dict(q=r'Hệ số của $x^2$ trong khai triển $(%s)^3$ là' % lin(a, b), num=3 * a * a * b, wrong=[3 * a * b, a * a * b, 3 * a * a * b * b], e=r'$3\cdot(%dx)^2\cdot%s$.' % (a, N(b, True)))
def b7_fast(r):
    n = r.choice([10, 20, 100]); d = r.choice([1, -1, 2])
    return dict(q=r'Tính $%d^3$ bằng hằng đẳng thức' % (n + d), num=(n + d) ** 3, wrong=[n ** 3 + d ** 3, (n + d) ** 3 + 3 * n, (n + d) ** 2], e=r'$(%d%+d)^3$.' % (n, d))
def b7_val(r):
    b = nz(r, -3, 3); x = r.choice([10 - b, 20 - b, 100 - b, 1 - b])
    return dict(q=r'Giá trị của $%s$ tại $x=%d$ là' % (poly([1, 3 * b, 3 * b * b, b ** 3]), x), num=(x + b) ** 3, wrong=[(x + b) ** 2, (x + b) ** 3 + 1, x ** 3 + b ** 3], e=r'$=(x%+d)^3=%d^3$.' % (b, x + b))
def b7_tf(r):
    b = r.randint(1, 5); ok = r.random() < .5
    return dict(stmt=r'$(x-%d)^3=x^3-%d$.' % (b, b ** 3) if not ok else r'$(x-%d)^3=-(%d-x)^3$.' % (b, b), truth=ok, e=r'$(x-%d)^3=x^3-%dx^2+%dx-%d$; lập phương hai số đối thì đối nhau.' % (b, 3 * b, 3 * b * b, b ** 3))
G['b7'] = [b7_exp, b7_coef, b7_fast, b7_val, b7_tf]

# ---------- Bài 8. Tổng, hiệu hai lập phương ----------
def b8_fac(r):
    a = r.randint(1, 6); plus = r.random() < .5
    if plus: return dict(q=r'$x^3+%d$ bằng' % a ** 3, a='$(x+%d)(x^2-%dx+%d)$' % (a, a, a * a), wrong=['$(x+%d)(x^2+%dx+%d)$' % (a, a, a * a), '$(x+%d)^3$' % a, '$(x-%d)(x^2+%dx+%d)$' % (a, a, a * a)], e='Tổng hai lập phương.')
    return dict(q=r'$x^3-%d$ bằng' % a ** 3, a='$(x-%d)(x^2+%dx+%d)$' % (a, a, a * a), wrong=['$(x-%d)(x^2-%dx+%d)$' % (a, a, a * a), '$(x-%d)^3$' % a, '$(x+%d)(x^2-%dx+%d)$' % (a, a, a * a)], e='Hiệu hai lập phương.')
def b8_val(r):
    a = r.randint(1, 5); x = r.randint(-4, 6)
    return dict(q=r'Giá trị của $(x+%d)(x^2-%dx+%d)$ tại $x=%d$ là' % (a, a, a * a, x), num=x ** 3 + a ** 3, wrong=[x ** 3 - a ** 3, (x + a) ** 3, x ** 3 + a ** 3 + 1], e=r'$=x^3+%d$.' % a ** 3)
def b8_simp(r):
    a = r.randint(1, 6)
    return dict(q=r'Rút gọn $(x-%d)(x^2+%dx+%d)-x^3$ được' % (a, a, a * a), num=-a ** 3, wrong=[a ** 3, -3 * a, 0], e=r'$x^3-%d-x^3$.' % a ** 3)
def b8_ab(r):
    s, p = r.randint(2, 7), r.randint(1, 6)
    return dict(q=r'Cho $a+b=%d$, $ab=%d$. Giá trị $a^3+b^3$ là' % (s, p), num=s ** 3 - 3 * p * s, wrong=[s ** 3 - p * s, s ** 3, s ** 3 + 3 * p * s], e=r'$a^3+b^3=(a+b)^3-3ab(a+b)$.')
def b8_tf(r):
    a = r.randint(2, 6); ok = r.random() < .5
    return dict(stmt=(r'$x^3+%d=(x+%d)^3$.' % (a ** 3, a)) if not ok else (r'$x^3+%d=(x+%d)(x^2-%dx+%d)$.' % (a ** 3, a, a, a * a)), truth=ok, e='Tổng hai lập phương: $(a+b)(a^2-ab+b^2)$.')
G['b8'] = [b8_fac, b8_val, b8_simp, b8_ab, b8_tf]

# ---------- Bài 9. Phân tích nhân tử ----------
def b9_common(r):
    k, a, b = r.randint(2, 9), nz(r, -7, 7), nz(r, -7, 7)
    from math import gcd
    if gcd(abs(a), abs(b)) != 1: return None
    return dict(q=r'Phân tích $%s$ thành nhân tử' % poly([k * a, k * b, 0]), a='$%dx(%s)$' % (k, lin(a, b)), wrong=['$%d(%s)$' % (k, poly([a, b, 0])), '$x(%s)$' % lin(k * a, b), '$%dx(%s)$' % (k, lin(a, -b))], e='Đặt nhân tử chung.')
def b9_root(r):
    a = r.randint(1, 12)
    return dict(q=r'Nghiệm dương của $x^2-%d=0$ là' % (a * a), num=a, wrong=[a * a, a / 2 if a % 2 == 0 else a + 1, 2 * a], e=r'$(x-%d)(x+%d)=0$.' % (a, a))
def b9_root2(r):
    a = nz(r, -12, 12)
    return dict(q=r'Nghiệm khác $0$ của $%s=0$ là' % poly([1, -a, 0]), num=a, wrong=[-a, a * a, a + 1], e=r'$x(x%+d)=0$.' % (-a))
def b9_fast(r):
    k = r.randint(11, 99); a = r.randint(11, 89)
    return dict(q=r'Tính nhanh $%d\cdot%d+%d\cdot%d$' % (k, a, k, 100 - a), num=k * 100, wrong=[k * 100 + a, k * a, 100 * a], e=r'$%d\cdot(%d+%d)=%d\cdot100$.' % (k, a, 100 - a, k))
def b9_sq(r):
    a = r.randint(1, 9)
    return dict(q=r'Nghiệm của $x^2-%dx+%d=0$ là' % (2 * a, a * a), num=a, wrong=[-a, 2 * a, a * a], e=r'$(x-%d)^2=0$.' % a)
def b9_group(r):
    a, b = r.randint(1, 9), r.randint(1, 9)
    return dict(q=r'$xy+%dx+%dy+%d$ bằng' % (b, a, a * b), a='$(x+%d)(y+%d)$' % (a, b), wrong=['$(x+%d)(y+%d)$' % (b, a), '$(x+y)(%d+%d)$' % (a, b), '$(x+%d)(y-%d)$' % (a, b)], e='Nhóm hạng tử.')
def b9_diff(r):
    n = r.randint(51, 99); m = 100 - n
    return dict(q=r'Tính nhanh $%d^2-%d^2$' % (n, m), num=n * n - m * m, wrong=[(n - m) ** 2, n * n + m * m, (n - m) * 10], e=r'$(%d-%d)(%d+%d)=%d\cdot100$.' % (n, m, n, m, n - m))
G['b9'] = [b9_common, b9_root, b9_root2, b9_fast, b9_sq, b9_group, b9_diff]
