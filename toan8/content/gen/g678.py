from core import *
G = {}
def bin_(a, var='x'): return 'x' + ('+%d' % a if a > 0 else '%d' % a) if a else 'x'

# ---------- Bài 21. Phân thức ----------
def b21_val(r):
    a, b, c, d = nz(r, -5, 5), r.randint(-9, 9), 1, nz(r, -9, 9); x = r.randint(-5, 6)
    den = x + d
    if den == 0: return None
    v = Fr(a * x + b, den)
    return dict(q=r'Giá trị của phân thức $\dfrac{%s}{%s}$ tại $x=%d$ là' % (lin(a, b), bin_(d), x), num=v, wrong=[Fr(a * x + b, x - d) if x != d else v + 1, Fr(a * x - b, den), v + 1], e=r'$\dfrac{%d}{%d}$.' % (a * x + b, den))
def b21_undef(r):
    d = nz(r, -12, 12); a = r.randint(1, 9)
    return dict(q=r'Phân thức $\dfrac{%d}{%s}$ không xác định khi $x$ bằng' % (a, bin_(-d)), num=d, wrong=[-d, a, 0 if d else 1], e='Mẫu bằng $0$.')
def b21_dk(r):
    a = r.randint(1, 9)
    return dict(q=r'Điều kiện xác định của $\dfrac{1}{x^2-%d}$ là' % (a * a), a=r'$x\ne%d$ và $x\ne-%d$' % (a, a), wrong=[r'$x\ne%d$' % a, r'$x\ne%d$' % (a * a), r'$x\ne-%d$' % a], e=r'$x^2-%d=(x-%d)(x+%d)\ne0$.' % (a * a, a, a))
def b21_zero(r):
    a, d = nz(r, -9, 9), nz(r, -9, 9)
    if a == -d: return None
    return dict(q=r'Giá trị của $x$ để phân thức $\dfrac{%s}{%s}$ bằng $0$ là' % (bin_(-a), bin_(d)), num=a, wrong=[-a, -d, d], e='Tử bằng $0$, mẫu khác $0$.')
def b21_eq(r):
    k = r.randint(2, 9); ok = r.random() < .5
    return dict(stmt=r'$\dfrac{x}{%d}=\dfrac{x^2}{%dx}$ với mọi $x\ne0$.' % (k, k if ok else k + 1), truth=ok, e=r'So sánh tích chéo $A\cdot D$ và $B\cdot C$.')
def b21_eq2(r):
    a = r.randint(1, 9); ok = r.random() < .5
    return dict(stmt=r'$\dfrac{x-%d}{x^2-%d}=\dfrac{1}{x%s}$ (với $x\ne\pm%d$).' % (a, a * a, '+%d' % a if ok else '-%d' % a, a), truth=ok, e=r'$x^2-%d=(x-%d)(x+%d)$.' % (a * a, a, a))
G['b21'] = [b21_val, b21_undef, b21_dk, b21_zero, b21_eq, b21_eq2]

# ---------- Bài 22. Tính chất cơ bản ----------
def b22_red(r):
    a = nz(r, -9, 9); x = r.randint(-5, 9)
    if x == a: return None
    return dict(q=r'Rút gọn $\dfrac{x^2-%d}{%s}$ rồi tính giá trị tại $x=%d$, được' % (a * a, bin_(-a), x), num=x + a, wrong=[x - a, x * x - a * a, x + a + 1], e=r'$=x%+d$.' % a)
def b22_red2(r):
    k, a = r.randint(2, 9), nz(r, -9, 9)
    return dict(q=r'Rút gọn $\dfrac{%dx%+d}{x^2%+dx}$ được' % (k, k * a, a), a=r'$\dfrac{%d}{x}$' % k, wrong=[r'$\dfrac{%d}{x%+d}$' % (k, a), r'$%d$' % k, r'$\dfrac{%d}{%d}$' % (k * a, a) if a != 1 else r'$\dfrac{%d}{x^2}$' % k], e=r'$\dfrac{%d(x%+d)}{x(x%+d)}$.' % (k, a, a))
def b22_sq(r):
    a = nz(r, -9, 9); x = r.randint(-5, 15)
    if x + a == 0: return None
    return dict(q=r'Rút gọn $\dfrac{x^2%+dx+%d}{%s}$ rồi tính tại $x=%d$, được' % (2 * a, a * a, bin_(a), x), num=x + a, wrong=[(x + a) ** 2, x - a, x + 2 * a], e=r'$=x%+d$.' % a)
def b22_mtc(r):
    a, b = r.randint(2, 6), r.randint(2, 6); m, n = r.randint(1, 3), r.randint(1, 3)
    import math
    l = a * b // math.gcd(a, b); e = max(m, n)
    def xs(k): return 'x' if k == 1 else 'x^%d' % k
    return dict(q=r'Mẫu thức chung của $\dfrac{1}{%d%s}$ và $\dfrac{1}{%d%s}$ là' % (a, xs(m), b, xs(n)), a='$%d%s$' % (l, xs(e)), wrong=['$%d%s$' % (a * b + 1 if a * b == l else a * b, xs(m + n)), '$%d%s$' % (l, xs(m + n)) if m + n != e else '$%d%s$' % (l + 1, xs(e)), '$%d%s$' % (a + b, xs(e))], e='BCNN của hệ số, lũy thừa lớn nhất.')
def b22_sign(r):
    a = r.randint(1, 9); ok = r.random() < .5
    return dict(stmt=r'$\dfrac{%d}{x-%d}=\dfrac{%s%d}{%d-x}$.' % (a, a + 1, '-' if ok else '', a, a + 1), truth=ok, e=r'Quy tắc đổi dấu: $\dfrac AB=\dfrac{-A}{-B}$.')
def b22_cube(r):
    a = r.randint(1, 5); x = r.randint(-3, 12)
    return dict(q=r'Rút gọn $\dfrac{x^3-%d}{x^2+%dx+%d}$ rồi tính tại $x=%d$, được' % (a ** 3, a, a * a, x), num=x - a, wrong=[x + a, x ** 3 - a ** 3, x - a + 1], e=r'$=x-%d$.' % a)
G['b22'] = [b22_red, b22_red2, b22_sq, b22_mtc, b22_sign, b22_cube]

# ---------- Bài 23. Cộng trừ ----------
def b23_same(r):
    a, b, c = r.randint(1, 9), r.randint(1, 9), nz(r, -9, 9); x = r.randint(-5, 9)
    if x + c == 0: return None
    v = Fr(a * x + b + (x - b) , x + c)
    return dict(q=r'Giá trị của $\dfrac{%s}{%s}+\dfrac{x-%d}{%s}$ tại $x=%d$ là' % (lin(a, b), bin_(c), b, bin_(c), x), num=v, wrong=[Fr(a * x + b - (x - b), x + c), v + 1, Fr((a + 1) * x, 2 * (x + c)) if x + c else v + 2], e=r'Cùng mẫu: $\dfrac{%s}{%s}$.' % (lin(a + 1, 0), bin_(c)))
def b23_one(r):
    a = nz(r, -9, 9)
    return dict(q=r'$\dfrac{x}{%s}-\dfrac{%d}{%s}$ bằng' % (bin_(-a), a, bin_(-a)) if a > 0 else r'$\dfrac{x}{%s}+\dfrac{%d}{%s}$ bằng' % (bin_(-a), -a, bin_(-a)), num=1, wrong=[0, -1, 2], e='Tử bằng mẫu.')
def b23_diff(r):
    a = r.randint(1, 9)
    return dict(q=r'$\dfrac{1}{x-%d}-\dfrac{1}{x+%d}$ bằng' % (a, a), a=r'$\dfrac{%d}{x^2-%d}$' % (2 * a, a * a), wrong=[r'$\dfrac{-%d}{x^2-%d}$' % (2 * a, a * a), '$0$', r'$\dfrac{2x}{x^2-%d}$' % (a * a)], e=r'$\dfrac{(x+%d)-(x-%d)}{x^2-%d}$.' % (a, a, a * a))
def b23_val(r):
    a = r.randint(1, 9); x = r.randint(-5, 12)
    if x == a: return None
    return dict(q=r'Giá trị của $\dfrac{x}{x-%d}+\dfrac{%d}{%d-x}$ tại $x=%d$ là' % (a, a, a, x), num=1, wrong=[Fr(x + a, x - a), 0, -1], e=r'$=\dfrac{x-%d}{x-%d}=1$.' % (a, a))
def b23_frac(r):
    a, b = r.randint(1, 9), r.randint(1, 9)
    if a == b: return None
    return dict(q=r'$\dfrac{%d}{x}+\dfrac{%d}{x}$ bằng' % (a, b), a=r'$\dfrac{%d}{x}$' % (a + b), wrong=[r'$\dfrac{%d}{2x}$' % (a + b), r'$\dfrac{%d}{x^2}$' % (a + b), r'$\dfrac{%d}{x}$' % (a * b)], e='Cùng mẫu: cộng tử.')
def b23_tel(r):
    n = r.randint(3, 9)
    return dict(q=r'Tổng $\dfrac{1}{1\cdot2}+\dfrac{1}{2\cdot3}+\dots+\dfrac{1}{%d\cdot%d}$ bằng' % (n, n + 1), num=Fr(n, n + 1), wrong=[Fr(1, n + 1), Fr(n + 1, n), Fr(n - 1, n)], e=r'$\dfrac{1}{k(k+1)}=\dfrac1k-\dfrac{1}{k+1}$.')
def b23_stmt(r):
    pool = [(r'$\dfrac1x+\dfrac1y=\dfrac{2}{x+y}$ với mọi $x,y$ khác $0$.', False), (r'$\dfrac{a}{b}+\dfrac{c}{d}=\dfrac{ad+bc}{bd}$.', True),
            (r'Phân thức đối của $\dfrac{A}{B}$ là $\dfrac{-A}{B}$.', True), (r'$\dfrac{A}{M}-\dfrac{B}{M}=\dfrac{A-B}{M}$.', True), (r'$\dfrac{1}{x}+\dfrac{1}{x}=\dfrac{2}{2x}$.', False)]
    s, t = r.choice(pool); return dict(stmt=s, truth=t, e='Quy tắc cộng, trừ phân thức.')
G['b23'] = [b23_same, b23_one, b23_diff, b23_val, b23_frac, b23_tel, b23_stmt]

# ---------- Bài 24. Nhân chia ----------
def b24_mul(r):
    a, b = r.randint(2, 9), r.randint(2, 9)
    return dict(q=r'Tính $\dfrac{%dx}{%d}\cdot\dfrac{%d}{x}$ (với $x\ne0$)' % (a, b, b * r.choice([1]) ), num=a, wrong=[a * b, Fr(a, b), a + b], e='Rút gọn $x$ và $%d$.' % b)
def b24_div(r):
    a = nz(r, -9, 9); x = r.randint(-5, 9)
    if x == 0 or x == -a: return None
    return dict(q=r'Tính $\dfrac{x^2-%d}{x}:\dfrac{%s}{x}$ tại $x=%d$' % (a * a, bin_(-a), x), num=x + a, wrong=[x - a, Fr((x * x - a * a) * (x - a), x * x), x + a + 1], e=r'$=x%+d$.' % a)
def b24_inv(r):
    a, b = nz(r, -9, 9), nz(r, -9, 9)
    if a == b: return None
    return dict(q=r'Phân thức nghịch đảo của $\dfrac{%s}{%s}$ là' % (bin_(a), bin_(b)), a=r'$\dfrac{%s}{%s}$' % (bin_(b), bin_(a)), wrong=[r'$\dfrac{%s}{%s}$' % (bin_(-a), bin_(b)), r'$-\dfrac{%s}{%s}$' % (bin_(a), bin_(b)), r'$\dfrac{%s}{%s}$' % (bin_(-b), bin_(-a))], e='Đảo tử và mẫu.')
def b24_chain(r):
    x = r.randint(2, 12)
    return dict(q=r'Rút gọn $\dfrac{x+1}{x}\cdot\dfrac{x^2}{x^2-1}\cdot(x-1)$ rồi tính tại $x=%d$' % x, num=x, wrong=[x + 1, x - 1, x * x], e='$=x$.')
def b24_mono(r):
    a, b = r.randint(2, 9), r.randint(2, 9)
    return dict(q=r'$\dfrac{%dx}{y}:\dfrac{%dx^2}{y^2}$ bằng' % (a * b, b), a=r'$\dfrac{%dy}{x}$' % a, wrong=[r'$\dfrac{%dx}{y}$' % a, r'$\dfrac{%dx^3}{y^3}$' % (a * b * b), r'$%dxy$' % a], e='Nhân với nghịch đảo.')
def b24_stmt(r):
    pool = [(r'$\dfrac{a}{b}:\dfrac{c}{d}=\dfrac{ad}{bc}$.', True), (r'$\dfrac{a}{b}:\dfrac{c}{d}=\dfrac{ac}{bd}$.', False),
            (r'$\dfrac{x}{y}\cdot\dfrac{y}{z}\cdot\dfrac{z}{x}=1$ (các biến khác $0$).', True), (r'Phân thức $\dfrac{0}{x}$ có phân thức nghịch đảo.', False)]
    s, t = r.choice(pool); return dict(stmt=s, truth=t, e='Quy tắc nhân, chia phân thức.')
G['b24'] = [b24_mul, b24_div, b24_inv, b24_chain, b24_mono, b24_stmt]

# ---------- Bài 25. Phương trình bậc nhất ----------
def b25_ax(r):
    a = nz(r, -9, 9); x = r.randint(-9, 9); b = -a * x
    return dict(q=r'Nghiệm của phương trình $%s=0$ là' % lin(a, b), num=x, wrong=[-x, Fr(a, -b) if b else x + 1, b], e=r'$x=-\dfrac{b}{a}$.')
def b25_two(r):
    a, c = nz(r, -6, 9), nz(r, -6, 9)
    if a == c: return None
    x = r.randint(-8, 8); b = r.randint(-9, 9); d = (a - c) * x + b
    return dict(q=r'Nghiệm của phương trình $%s=%s$ là' % (lin(a, b), lin(c, d)), num=x, wrong=[-x, Fr(d + b, a - c), x + 1], e=r'$%s=%d$.' % (lin(a - c, 0), d - b))
def b25_par(r):
    k, a, m = r.randint(2, 5), nz(r, -5, 5), r.randint(1, 4); x = r.randint(-5, 8)
    rhs = k * (x + a) - m * x
    return dict(q=r'Nghiệm của phương trình $%d(x%+d)=%s$ là' % (k, a, lin(m, rhs - m * x + m * x - m * x + m * x)) if False else r'Nghiệm của phương trình $%d(x%+d)-%dx=%d$ là' % (k, a, m, rhs), num=x, wrong=[x + 1, -x, Fr(rhs, k)], e='Bỏ ngoặc, chuyển vế.')
def b25_fr(r):
    p, q = r.sample([2, 3, 4, 5, 6], 2); x = p * q * r.randint(1, 6)
    s = x // p + x // q
    return dict(q=r'Nghiệm của phương trình $\dfrac{x}{%d}+\dfrac{x}{%d}=%d$ là' % (p, q, s), num=x, wrong=[s, x // 2, x + p], e=r'Nhân hai vế với $%d$.' % (p * q))
def b25_is(r):
    x, a, b = r.randint(-5, 5), nz(r, -6, 6), r.randint(-9, 9); ok = r.random() < .5
    c = a * x + b if ok else a * x + b + nz(r, -3, 3)
    return dict(stmt=r'$x=%d$ là nghiệm của phương trình $%s=%d$.' % (x, lin(a, b), c), truth=ok, e=r'Thay $x=%d$: vế trái $=%d$.' % (x, a * x + b))
def b25_kind(r):
    pool = [(r'$-2x+5=0$', True), (r'$0x+3=0$', False), (r'$x^2-1=0$', False), (r'$\dfrac{1}{x}+2=0$', False), (r'$\dfrac{x}{3}-1=0$', True), (r'$3-4x=0$', True)]
    s, t = r.choice(pool); return dict(stmt=s + ' là phương trình bậc nhất một ẩn.', truth=t, e=r'Dạng $ax+b=0$ với $a\ne0$.')
G['b25'] = [b25_ax, b25_two, b25_par, b25_fr, b25_is, b25_kind]

# ---------- Bài 26. Lập phương trình ----------
def b26_sum(r):
    k, x = r.randint(2, 6), r.randint(3, 40)
    return dict(q=r'Tổng hai số là $%d$, số lớn gấp $%d$ lần số nhỏ. Số nhỏ là' % ((k + 1) * x, k), num=x, wrong=[k * x, (k + 1) * x // k if (k + 1) * x % k == 0 else x + 1, x + k], e=r'$x+%dx=%d$.' % (k, (k + 1) * x))
def b26_rect(r):
    w, d = r.randint(3, 30), r.randint(1, 15)
    return dict(q=r'Hình chữ nhật có chu vi $%d$ m, chiều dài hơn chiều rộng $%d$ m. Chiều rộng là' % (2 * (2 * w + d), d), num=w, unit=r'\text{ m}', wrong=[w + d, 2 * w + d, w - 1], e=r'$2(x+x+%d)=%d$.' % (d, 2 * (2 * w + d)))
def b26_disc(r):
    p = r.choice([10, 20, 25, 30, 40, 50]); g = r.choice([100, 200, 300, 400, 500, 600, 800])
    return dict(q=r'Giá sau khi giảm $%d\%%$ là $%d$ nghìn đồng. Giá gốc là' % (p, g * (100 - p) // 100), num=g, unit=r'\text{ nghìn đồng}', wrong=[g * (100 - p) // 100 + p, g * (100 - p) * (100 + p) // 10000, g + p], e=r'$%s\,x=%d$.' % (N((100 - p) / 100), g * (100 - p) // 100))
def b26_age(r):
    c, k, y = r.randint(5, 12), r.randint(2, 4), r.randint(1, 10)
    m = k * (c + y) - y
    if m - c < 18: return None
    return dict(q=r'Năm nay mẹ $%d$ tuổi, con $%d$ tuổi. Sau bao nhiêu năm tuổi mẹ gấp $%d$ lần tuổi con?' % (m, c, k), num=y, wrong=[y + 1, m - k * c, y + 2], e=r'$%d+x=%d(%d+x)$.' % (m, k, c))
def b26_chase(r):
    v1, v2, t0 = r.choice([10, 12, 15, 20]), r.choice([30, 36, 40, 45, 60]), r.choice([1, 2])
    t = Fr(v1 * t0, v2 - v1)
    if t.denominator not in (1, 2, 4): return None
    return dict(q=r'Xe đạp đi với $%d$ km/h; sau $%d$ giờ, xe máy xuất phát cùng chỗ đuổi theo với $%d$ km/h. Sau bao lâu (giờ) xe máy đuổi kịp?' % (v1, t0, v2), num=t, wrong=[t + 1, Fr(v1 * t0, v2), Fr(v2, v1)], e=r'$%dt=%d(t+%d)$.' % (v2, v1, t0))
def b26_meet(r):
    v1, v2 = r.choice([30, 40, 45, 50]), r.choice([35, 40, 50, 60]); t = r.randint(1, 4)
    return dict(q=r'Hai xe đi ngược chiều từ hai đầu quãng đường $%d$ km với vận tốc $%d$ và $%d$ km/h, khởi hành cùng lúc. Sau bao nhiêu giờ gặp nhau?' % ((v1 + v2) * t, v1, v2), num=t, wrong=[t + 1, Fr((v1 + v2) * t, abs(v1 - v2)) if v1 != v2 else t * 2, t * 2], e=r'$(%d+%d)t=%d$.' % (v1, v2, (v1 + v2) * t))
def b26_cons(r):
    x = r.randint(5, 60)
    return dict(q=r'Ba số tự nhiên liên tiếp có tổng $%d$. Số lớn nhất là' % (3 * x + 3), num=x + 2, wrong=[x, x + 1, x + 3], e=r'$x+(x+1)+(x+2)=%d$.' % (3 * x + 3))
G['b26'] = [b26_sum, b26_rect, b26_disc, b26_age, b26_chase, b26_meet, b26_cons]

# ---------- Bài 27. Hàm số, đồ thị ----------
def b27_f(r):
    a, b = nz(r, -5, 5), r.randint(-9, 9); x = r.randint(-5, 5)
    return dict(q=r'Cho $f(x)=%s$. Giá trị $f(%d)$ là' % (lin(a, b), x), num=a * x + b, wrong=[a * x - b, -a * x + b, a + b], e=r'$%s\cdot%s%+d$.' % (N(a), N(x, True), b))
def b27_f2(r):
    a, c = nz(r, -3, 3), r.randint(-9, 9); x = nz(r, -4, 4)
    return dict(q=r'Cho $f(x)=%s$. Giá trị $f(%d)$ là' % (poly([a, 0, c]), x), num=a * x * x + c, wrong=[-a * x * x + c, a * x * 2 + c, a * x + c], e=r'$%s\cdot%s^2%+d$.' % (N(a), N(x, True), c))
def b27_q(r):
    x, y = nz(r, -9, 9), nz(r, -9, 9); q = {(1, 1): 'I', (-1, 1): 'II', (-1, -1): 'III', (1, -1): 'IV'}[(1 if x > 0 else -1, 1 if y > 0 else -1)]
    return dict(q=r'Điểm $(%d;%d)$ thuộc góc phần tư thứ' % (x, y), a=q, wrong=[k for k in ['I', 'II', 'III', 'IV'] if k != q], e='Xét dấu hoành độ, tung độ.')
def b27_on(r):
    a, b = nz(r, -5, 5), r.randint(-6, 6); x = r.randint(-4, 4); ok = r.random() < .5
    y = a * x + b if ok else a * x + b + nz(r, -2, 2)
    return dict(stmt=r'Điểm $M(%d;%d)$ thuộc đồ thị hàm số $y=%s$.' % (x, y, lin(a, b)), truth=ok, e=r'$%s=%d$.' % (lin(a, b).replace('x', '\\cdot(%d)' % x) if True else '', a * x + b))
def b27_axis(r):
    pool = [('Điểm nằm trên trục tung có hoành độ bằng $0$.', True), ('Điểm nằm trên trục hoành có hoành độ bằng $0$.', False), ('Gốc tọa độ có tọa độ $(0;0)$.', True),
            ('Bảng giá trị có một $x$ ứng với hai giá trị $y$ khác nhau vẫn xác định một hàm số.', False), ('Đồ thị hàm số $y=f(x)$ là tập hợp các điểm $(x;f(x))$.', True)]
    s, t = r.choice(pool); return dict(stmt=s, truth=t, e='Khái niệm hàm số và mặt phẳng tọa độ.')
G['b27'] = [b27_f, b27_f2, b27_q, b27_on, b27_axis]

# ---------- Bài 28. Hàm số bậc nhất ----------
def b28_ox(r):
    a = nz(r, -6, 6); x = r.randint(-6, 6); b = -a * x
    return dict(q=r'Đồ thị hàm số $y=%s$ cắt trục hoành tại điểm có hoành độ' % lin(a, b), num=x, wrong=[-x, b, Fr(a, b) if b else x + 1], e=r'Cho $y=0$.')
def b28_oy(r):
    a, b = nz(r, -6, 6), nz(r, -12, 12)
    return dict(q=r'Đồ thị hàm số $y=%s$ cắt trục tung tại điểm có tung độ' % lin(a, b), num=b, wrong=[-b, a, Fr(-b, a)], e='Cho $x=0$.')
def b28_m(r):
    x, m, b = nz(r, -4, 4), nz(r, -6, 6), r.randint(-6, 6)
    return dict(q=r'Giá trị $m$ để đồ thị $y=mx%+d$ đi qua $A(%d;%d)$ là' % (b, x, m * x + b), num=m, wrong=[-m, m * x + b, m + 1], e=r'$%d=%dm%+d$.' % (m * x + b, x, b))
def b28_mono(r):
    a = nz(r, -6, 6); say = r.choice(['đồng biến', 'nghịch biến'])
    return dict(stmt=r'Hàm số $y=%s$ %s.' % (lin(a, r.randint(-5, 5)), say), truth=(a > 0) == (say == 'đồng biến'), e=r'$a>0$ đồng biến, $a<0$ nghịch biến.')
def b28_kind(r):
    pool = [(r'$y=5-2x$', True), (r'$y=x^2$', False), (r'$y=\dfrac{2}{x}$', False), (r'$y=0x+1$', False), (r'$y=\dfrac{x}{2}$', True), (r'$y=-x$', True), (r'$y=3$', False)]
    s, t = r.choice(pool); return dict(stmt=s + ' là hàm số bậc nhất.', truth=t, e=r'$y=ax+b$ với $a\ne0$.')
def b28_cost(r):
    a, b, x = r.randint(5, 20), r.randint(5, 30), r.randint(2, 30)
    return dict(q=r'Cước taxi $y=%dx+%d$ (nghìn đồng, $x$ km). Đi $%d$ km hết' % (a, b, x), num=a * x + b, unit=r'\text{ nghìn đồng}', wrong=[a * x, (a + b) * x, a * x + b + a], e=r'$%d\cdot%d+%d$.' % (a, x, b))
G['b28'] = [b28_ox, b28_oy, b28_m, b28_mono, b28_kind, b28_cost]

# ---------- Bài 29. Hệ số góc ----------
def b29_k(r):
    a, b = nz(r, -9, 9), r.randint(-9, 9); form = r.random() < .5
    s = ('%d%+dx' % (b, a) if form and b else lin(a, b))
    return dict(q=r'Hệ số góc của đường thẳng $y=%s$ là' % s, num=a, wrong=[b if b != a else a + 1, -a, a + b if a + b != a else a - 1], e='Hệ số của $x$.')
def b29_par(r):
    k, c = r.randint(1, 4), nz(r, -9, 9); m = r.randint(-5, 5); a = k * m + c
    return dict(q=r'Giá trị $m$ để $y=(%s)x-3$ song song với $y=%dx+1$ là' % (lin(k, c, 'm'), a), num=m, wrong=[-m, a, m + 1], e=r'$%s=%d$.' % (lin(k, c, 'm'), a))
def b29_rel(r):
    a1, a2 = nz(r, -4, 4), nz(r, -4, 4); b1, b2 = r.randint(-5, 5), r.randint(-5, 5)
    if a1 == a2 and b1 == b2: return None
    rel = 'song song' if a1 == a2 else 'cắt nhau'
    return dict(q=r'Vị trí tương đối của $y=%s$ và $y=%s$ là' % (lin(a1, b1), lin(a2, b2)), a=rel, wrong=[x for x in ['song song', 'cắt nhau', 'trùng nhau', 'vuông góc'] if x != rel][:3], e=r'Cắt nhau khi $a\ne a^\prime$; song song khi $a=a^\prime$, $b\ne b^\prime$.')
def b29_ang(r):
    a = nz(r, -6, 6); say = r.choice(['nhọn', 'tù'])
    return dict(stmt=r'Đường thẳng $y=%s$ tạo với tia $Ox$ một góc %s.' % (lin(a, r.randint(-5, 5)), say), truth=(a > 0) == (say == 'nhọn'), e=r'$a>0$: góc nhọn; $a<0$: góc tù.')
def b29_int(r):
    a1, a2 = nz(r, -5, 5), nz(r, -5, 5)
    if a1 == a2: return None
    x = r.randint(-5, 5); y = r.randint(-6, 6); b1, b2 = y - a1 * x, y - a2 * x
    return dict(q=r'Hoành độ giao điểm của $y=%s$ và $y=%s$ là' % (lin(a1, b1), lin(a2, b2)), num=x, wrong=[y, -x, x + 1], e=r'Giải $%s=%s$.' % (lin(a1, b1), lin(a2, b2)))
def b29_two(r):
    a, b = nz(r, -5, 5), r.randint(-6, 6); x = nz(r, 1, 4)
    return dict(q=r'Đường thẳng đi qua $(0;%d)$ và $(%d;%d)$ có hệ số góc là' % (b, x, a * x + b), num=a, wrong=[b, a * x + b, -a], e=r'$b=%d$; $%d=%da%+d$.' % (b, a * x + b, x, b))
G['b29'] = [b29_k, b29_par, b29_rel, b29_ang, b29_int, b29_two]

# ---------- Bài 30–32. Xác suất ----------
import itertools
def isprime(n): return n > 1 and all(n % d for d in range(2, int(n ** .5) + 1))
EV = [('là số chẵn', lambda n: n % 2 == 0), ('là số lẻ', lambda n: n % 2 == 1), ('là số nguyên tố', isprime), ('chia hết cho 3', lambda n: n % 3 == 0),
      ('chia hết cho 5', lambda n: n % 5 == 0), ('là số chính phương', lambda n: int(n ** .5) ** 2 == n), ('lớn hơn 4', lambda n: n > 4), ('nhỏ hơn 3', lambda n: n < 3)]
def b30_dice(r):
    nm, f = r.choice(EV); k = sum(f(n) for n in range(1, 7))
    return dict(q=r'Gieo một con xúc xắc. Số kết quả thuận lợi cho biến cố "số chấm %s" là' % nm, num=k, wrong=[6 - k, k + 1, 6], e='Liệt kê các mặt thỏa mãn.')
def b30_card(r):
    N_ = r.choice([10, 12, 15, 20, 25, 30, 40, 50]); nm, f = r.choice(EV); k = sum(f(n) for n in range(1, N_ + 1))
    return dict(q=r'Rút một thẻ từ các thẻ ghi số $1$ đến $%d$. Số kết quả thuận lợi cho biến cố "số %s" là' % (N_, nm), num=k, wrong=[N_ - k, k + 1, k - 1 if k > 1 else k + 2], e='Đếm các số thỏa mãn.')
def b30_total(r):
    a, b, c = r.randint(1, 9), r.randint(1, 9), r.randint(1, 9)
    return dict(q=r'Hộp có $%d$ bi đỏ, $%d$ bi xanh, $%d$ bi vàng (các bi khác nhau). Lấy ngẫu nhiên 1 bi, số kết quả có thể là' % (a, b, c), num=a + b + c, wrong=[3, a * b * c, a + b], e='Mỗi viên bi là một kết quả.')
def b30_coin(r):
    n = r.randint(1, 3)
    return dict(q=r'Tung $%d$ đồng xu. Số kết quả có thể là' % n, num=2 ** n, wrong=[2 * n, n + 1, 2 ** n + 1 if n > 1 else 3], e=r'$2^{%d}$.' % n)
def b30_stmt(r):
    nm, f = r.choice(EV); n = r.randint(1, 6); ok = f(n)
    return dict(stmt=r'Gieo xúc xắc được mặt $%d$ chấm là kết quả thuận lợi cho biến cố "số chấm %s".' % (n, nm), truth=bool(ok), e='Kiểm tra số chấm.')
G['b30'] = [b30_dice, b30_card, b30_total, b30_coin, b30_stmt]

def b31_dice(r):
    nm, f = r.choice(EV); k = sum(f(n) for n in range(1, 7))
    return dict(q=r'Gieo một con xúc xắc cân đối. Xác suất của biến cố "số chấm %s" là' % nm, num=Fr(k, 6), wrong=[Fr(6 - k, 6) if k != 3 else Fr(1, 3), Fr(k, 12), Fr(1, 6) if k != 1 else Fr(1, 3)], e=r'$\dfrac{%d}{6}$.' % k)
def b31_ball(r):
    a, b = r.randint(1, 12), r.randint(1, 12)
    return dict(q=r'Hộp có $%d$ bi đỏ và $%d$ bi xanh. Lấy ngẫu nhiên 1 bi. Xác suất lấy được bi đỏ là' % (a, b), num=Fr(a, a + b), wrong=[Fr(b, a + b), Fr(a, b) if a != b else Fr(1, 3), Fr(1, a + b)], e=r'$\dfrac{%d}{%d}$.' % (a, a + b))
def b31_card(r):
    N_ = r.choice([10, 20, 25, 30, 40, 50, 100]); nm, f = r.choice(EV); k = sum(f(n) for n in range(1, N_ + 1))
    return dict(q=r'Chọn ngẫu nhiên một số từ $1$ đến $%d$. Xác suất số đó %s là' % (N_, nm), num=Fr(k, N_), wrong=[Fr(N_ - k, N_), Fr(k + 1, N_), Fr(1, k) if k > 1 else Fr(1, 2)], e=r'$\dfrac{%d}{%d}$.' % (k, N_))
def b31_two(r):
    s = r.randint(2, 12); k = sum(1 for a in range(1, 7) for b in range(1, 7) if a + b == s)
    return dict(q=r'Gieo hai con xúc xắc. Xác suất tổng số chấm bằng $%d$ là' % s, num=Fr(k, 36), wrong=[Fr(k + 1, 36), Fr(1, 11), Fr(k, 12) if k < 12 else Fr(1, 2)], e=r'Có $%d$ cặp trong $36$ kết quả.' % k)
def b31_class(r):
    m, f = r.randint(10, 25), r.randint(10, 25)
    return dict(q=r'Lớp có $%d$ nam và $%d$ nữ. Chọn ngẫu nhiên một bạn. Xác suất chọn được bạn nữ là' % (m, f), num=Fr(f, m + f), wrong=[Fr(m, m + f), Fr(f, m) if f != m else Fr(1, 3), Fr(1, m + f)], e=r'$\dfrac{%d}{%d}$.' % (f, m + f))
def b31_stmt(r):
    p = r.choice(['0', '0{,}5', '1', '1{,}2', '-0{,}1', r'\dfrac{3}{2}', r'\dfrac{2}{3}'])
    ok = p in ('0', '0{,}5', '1', r'\dfrac{2}{3}')
    return dict(stmt=r'$%s$ có thể là xác suất của một biến cố.' % p, truth=ok, e=r'$0\le P(E)\le1$.')
G['b31'] = [b31_dice, b31_ball, b31_card, b31_two, b31_class, b31_stmt]

def b32_exp(r):
    n = r.choice([20, 25, 40, 50, 100, 200, 250, 400, 500, 1000]); k = r.randint(1, n - 1)
    return dict(q=r'Thực hiện $%d$ lần thử, biến cố $E$ xảy ra $%d$ lần. Xác suất thực nghiệm của $E$ là' % (n, k), num=Fr(k, n), wrong=[Fr(n - k, n), Fr(k, n + k), Fr(1, k) if k > 1 else Fr(1, 3)], e=r'$\dfrac{%d}{%d}$.' % (k, n))
def b32_est(r):
    p = r.choice([Fr(1, 100), Fr(2, 100), Fr(3, 100), Fr(5, 100), Fr(1, 10), Fr(1, 4), Fr(2, 5)]); N_ = r.choice([500, 1000, 2000, 3000, 5000, 10000])
    return dict(q=r'Xác suất thực nghiệm sản phẩm lỗi là $%s$. Ước tính số sản phẩm lỗi trong $%d$ sản phẩm là' % (N(float(p)), N_), num=int(p * N_), wrong=[int(p * N_) * 10, int(p * N_) // 2 if int(p * N_) > 1 else 3, N_ - int(p * N_)], e=r'$%s\cdot%d$.' % (N(float(p)), N_))
def b32_rain(r):
    n = r.choice([100, 200, 300, 400]); k = r.choice([n // 4, n // 5, n // 10, n // 2]); d = r.choice([10, 20, 30, 40, 60])
    return dict(q=r'Quan sát $%d$ ngày thấy $%d$ ngày mưa. Ước lượng số ngày mưa trong $%d$ ngày là' % (n, k, d), num=Fr(k * d, n), wrong=[Fr(k * d, n) * 2, Fr(d * (n - k), n), d], e=r'$\dfrac{%d}{%d}\cdot%d$.' % (k, n, d))
def b32_stmt(r):
    pool = [('Gieo xúc xắc 6 lần thì chắc chắn có một lần ra mặt 6 chấm.', False), ('Tung đồng xu 10 lần thì phải được đúng 5 lần sấp.', False),
            ('Số lần thử càng lớn, xác suất thực nghiệm càng gần xác suất của biến cố.', True), ('Có thể dùng xác suất thực nghiệm để ước lượng xác suất.', True),
            ('Xác suất thực nghiệm luôn bằng đúng xác suất lí thuyết.', False)]
    s, t = r.choice(pool); return dict(stmt=s, truth=t, e='Mối liên hệ xác suất thực nghiệm – xác suất.')
def b32_shop(r):
    n = r.choice([100, 200, 300, 500]); k = r.randint(1, 9) * n // 10; M = r.choice([500, 1000, 2000])
    return dict(q=r'Cửa hàng ghi nhận $%d$ trên $%d$ khách mua áo xanh. Với $%d$ khách, ước tính số khách mua áo xanh là' % (k, n, M), num=Fr(k * M, n), wrong=[k, M - Fr(k * M, n), Fr(k * M, n) + 50], e=r'$\dfrac{%d}{%d}\cdot%d$.' % (k, n, M))
G['b32'] = [b32_exp, b32_est, b32_rain, b32_stmt, b32_shop]
