# Bài 1–10
from util import *
G = {}; g = reg(G)
# ---------- Bài 1 ----------
@g('b1')
def _(r):
    a, b = nz(r, -5, 5), nz(r, -5, 5); x, y = r.randint(-4, 5), r.randint(-4, 5); c = a * x + b * y
    w = [(y, x), (x + 1, y), (x, y + 1), (-x, y)]; w = [pr(*t) for t in w if a * t[0] + b * t[1] != c]
    return A(r'Cặp số nào sau đây là một nghiệm của phương trình $%s=%s$?' % (xy(a, b), N(c)), pr(x, y), w, r'Thay vào: $%s\cdot%s%s\cdot%s=%s$.' % (N(a), N(x, True), pm(b), N(y, True), N(c)))
@g('b1')
def _(r):
    a, b, x, y = r.randint(1, 6), nz(r, -5, 5), r.randint(-4, 6), r.randint(-5, 6); c = a * x + b * y
    return Q(r'Biết $(%s;m)$ là nghiệm của $%s=%s$. Giá trị của $m$ là' % (N(x), xy(a, b), N(c)), y, [-y, y + 1, c - a * x if c - a * x != y else y + 2], r'Thay $x=%s$: $%s=%s$ nên $m=%s$.' % (N(x), term(b, 'm', True), N(c - a * x), N(y)))
@g('b1')
def _(r):
    a, b, x, y = nz(r, -5, 5), nz(r, -4, 4), nz(r, -4, 4), nz(r, -4, 4); ok = r.random() < .5; c = a * x + b * y + (0 if ok else nz(r, -3, 3))
    return S(r'Cặp số $(%s;%s)$ là nghiệm của phương trình $%s=%s$.' % (N(x), N(y), xy(a, b), N(c)), ok, r'Vế trái bằng $%s$.' % N(a * x + b * y))
@g('b1')
def _(r):
    a, c = nz(r, -5, 5), r.randint(-7, 7); b = r.choice([1, -1])
    # ax + by = c → y = (c - ax)/b
    k, m = -a * b, c * b
    return A(r'Từ phương trình $%s=%s$, biểu diễn $y$ theo $x$ được' % (xy(a, b), N(c)), '$y=%s$' % lin(k, m), ['$y=%s$' % lin(-k, m), '$y=%s$' % lin(k, -m) if m else '$y=%s$' % lin(k, 1), '$y=%s$' % lin(-k, -m) if m else '$y=%s$' % lin(-k, 1)], 'Chuyển vế, chia cho hệ số của $y$.')
@g('b1')
def _(r):
    x, y = r.randint(-3, 4), r.randint(-3, 4); a, b, c, d = nz(r, -3, 3), nz(r, -3, 3), nz(r, -3, 3), nz(r, -3, 3)
    if a * d == b * c: return None
    e, f = a * x + b * y, c * x + d * y; w = [(y, x), (-x, -y), (x + 1, y), (x, y - 1), (x + 1, y + 1)]
    return A(r'Nghiệm của hệ $%s$ là cặp số' % sysx(a, b, e, c, d, f), pr(x, y), [pr(*t) for t in w if a * t[0] + b * t[1] != e or c * t[0] + d * t[1] != f], 'Cặp số phải thỏa mãn cả hai phương trình.')
@g('b1')
def _(r):
    x, y = r.randint(-3, 4), r.randint(-3, 4); a, b, c, d = nz(r, -3, 3), nz(r, -3, 3), nz(r, -3, 3), nz(r, -3, 3); ok = r.random() < .5
    e, f = a * x + b * y, c * x + d * y + (0 if ok else nz(r, -2, 2))
    return S(r'Cặp số $(%s;%s)$ là nghiệm của hệ $%s$.' % (N(x), N(y), sysx(a, b, e, c, d, f)), ok, 'Cả hai phương trình đều đúng.' if ok else r'Phương trình thứ hai: vế trái bằng $%s$, không đúng.' % N(c * x + d * y))
@g('b1')
def _(r):
    a, b = r.randint(2, 6), r.randint(2, 6); k = r.randint(2, 6); c = a * k * b
    # giao với Ox: x = c/a
    ax = r.random() < .5; v = c // a if ax else c // b
    return Q(r'Đường thẳng biểu diễn các nghiệm của $%s=%d$ cắt trục %s tại điểm có %s bằng' % (xy(a, b), c, 'hoành' if ax else 'tung', 'hoành độ' if ax else 'tung độ'), v, [c // b if ax else c // a, c, -v], r'Cho $%s=0$.' % ('y' if ax else 'x'))
@g('b1')
def _(r):
    p, q = r.randint(3, 9), r.randint(10, 20); n, m = r.randint(2, 6), r.randint(2, 6); T = p * n + q * m
    return A(r'Mua $x$ bút giá $%d$ nghìn đồng và $y$ sổ giá $%d$ nghìn đồng hết $%d$ nghìn đồng. Phương trình biểu thị là' % (p, q, T), '$%dx+%dy=%d$' % (p, q, T), ['$%dx+%dy=%d$' % (q, p, T), '$x+y=%d$' % T, '$%dxy=%d$' % (p * q, T)], 'Tổng tiền = tiền bút + tiền sổ.')
@g('b1')
def _(r):
    a, b = r.randint(2, 5), r.randint(2, 5)
    if gcd(a, b) > 1: return None
    c = r.randint(12, 40); n = sum(1 for x in range(1, c) if c - a * x > 0 and (c - a * x) % b == 0)
    return Q(r'Phương trình $%s=%d$ có bao nhiêu nghiệm $(x;y)$ với $x,y$ là số nguyên dương?' % (xy(a, b), c), n, [n + 1, n + 2, max(0, n - 1)], 'Lần lượt thử $x=1,2,3,\\dots$ và kiểm tra $y$ nguyên dương.')
@g('b1')
def _(r):
    t = r.choice([(r'$%dx-%dy=%d$', True), (r'$%dx^2+%dy=%d$', False), (r'$%dxy+%d=%d$', False), (r'$%dx+%dy^2=%d$', False), (r'$0x+%dy=%d$', True), (r'$%dx+0y=%d$', True)]); n = t[0].count('%d')
    return S('Phương trình ' + t[0] % tuple(r.randint(2, 9) for _ in range(n)) + r' là phương trình bậc nhất hai ẩn $x,y$.', t[1], r'Dạng $ax+by=c$ với $a\ne0$ hoặc $b\ne0$.')
@g('b1')
def _(r):
    a, b, x, y = nz(r, -4, 4), nz(r, -4, 4), nz(r, -3, 3), nz(r, -3, 3)
    return Q(r'Biết $(%s;%s)$ là nghiệm của $%s=c$. Giá trị của $c$ là' % (N(x), N(y), xy(a, b)), a * x + b * y, [a * x - b * y, a * y + b * x, -(a * x + b * y)], r'$c=%s\cdot%s%s\cdot%s$.' % (N(a), N(x, True), pm(b), N(y, True)))
# ---------- Bài 2 ----------
def mk(r, lo=-5, hi=6, m=5):
    while True:
        x, y = r.randint(lo, hi), r.randint(lo, hi); a, b, c, d = [nz(r, -m, m) for _ in range(4)]
        if a * d != b * c: return x, y, a, b, c, d, a * x + b * y, c * x + d * y
@g('b2')
def _(r):
    x, y, a, b, c, d, e, f = mk(r)
    return A(r'Hệ $%s$ có nghiệm $(x;y)$ là' % sysx(a, b, e, c, d, f), pr(x, y), [pr(y, x), pr(-x, y), pr(x, -y), pr(x + 1, y)], r'Dùng phương pháp cộng đại số; thử lại: $%s\cdot%s%s\cdot%s=%s$.' % (N(a), N(x, True), pm(b), N(y, True), N(e)))
@g('b2')
def _(r):
    x, y, a, b, c, d, e, f = mk(r, 0, 9, 3)
    return Q(r'Giải hệ $%s$, giá trị của $x+y$ là' % sysx(a, b, e, c, d, f), x + y, [x - y, x * y, x + y + 1], r'Nghiệm $(%d;%d)$.' % (x, y))
@g('b2')
def _(r):
    x, y = r.randint(-4, 8), r.randint(-4, 8); a, b, k = r.randint(1, 5), r.randint(1, 5), r.randint(1, 5)
    return Q(r'Hệ $%s$ có giá trị $x$ bằng' % sysx(a, b, a * x + b * y, k, -b, k * x - b * y), x, [y, -x, x + 1], r'Cộng từng vế: $%dx=%s$.' % (a + k, N((a + k) * x)))
@g('b2')
def _(r):
    x, y = r.randint(-4, 7), r.randint(-4, 7); m, a, b = r.randint(1, 4), r.randint(1, 5), r.randint(1, 5); n = x - m * y
    return Q(r'Hệ $%s$ có giá trị $y$ bằng' % cs('x=%s' % lin(m, n, 'y'), '%s=%s' % (xy(a, b), N(a * x + b * y))), y, [x, -y, y + 2], r'Thế $x$ vào phương trình sau, được $%s=%s$.' % (lin(a * m + b, a * n, 'y'), N(a * x + b * y)))
@g('b2')
def _(r):
    a, b, c, k = nz(r, -4, 4), nz(r, -4, 4), r.randint(-6, 6), r.randint(2, 4); t = r.randint(0, 2)
    x = 'có vô số nghiệm' if t == 0 else 'vô nghiệm' if t == 1 else 'có nghiệm duy nhất'
    f, d = c * k + (0 if t != 1 else nz(r, -3, 3)), k * b if t < 2 else k * b + nz(r, -2, 2)
    if d == 0: return None
    al = ['có vô số nghiệm', 'vô nghiệm', 'có nghiệm duy nhất', 'có đúng hai nghiệm']
    return A(r'Hệ $%s$' % sysx(a, b, c, k * a, d, f), x, [q for q in al if q != x], r'Nhân phương trình thứ nhất với $%d$ rồi so sánh với phương trình thứ hai.' % k)
@g('b2')
def _(r):
    a, b, c, k = nz(r, -4, 4), nz(r, -4, 4), nz(r, -6, 6), r.randint(2, 4); ok = r.random() < .5
    return S(r'Hệ $%s$ vô nghiệm.' % sysx(a, b, c, k * a, k * b, k * c + (nz(r, -4, 4) if ok else 0)), ok, 'Vế trái tỉ lệ; ' + ('vế phải không tỉ lệ nên vô nghiệm.' if ok else 'vế phải cũng tỉ lệ nên có vô số nghiệm.'))
@g('b2')
def _(r):
    a, b, k = r.randint(1, 5), r.randint(1, 5), r.randint(2, 5); c = r.randint(1, 9)
    return Q(r'Hệ $%s$ có vô số nghiệm khi $m$ bằng' % cs('%s=%d' % (xy(a, b), c), '%s+my=%d' % (term(a * k, 'x', True), c * k)), b * k, [b, k, b * k + 1], r'Phương trình thứ hai phải bằng $%d$ lần phương trình thứ nhất.' % k)
@g('b2')
def _(r):
    x1, x2 = r.sample(range(-3, 5), 2); a, b = nz(r, -4, 4), r.randint(-6, 6)
    return Q(r'Đường thẳng $y=ax+b$ đi qua $A(%s;%s)$ và $B(%s;%s)$. Hệ số $a$ bằng' % (N(x1), N(a * x1 + b), N(x2), N(a * x2 + b)), a, [b, -a, a + 1], r'Trừ hai phương trình: $%s=%s$.' % (term(x2 - x1, 'a', True), N(a * (x2 - x1))))
@g('b2')
def _(r):
    x, y, a, b, c, d, e, f = mk(r, -3, 4, 3)
    return S(*(lambda ok: (r'Hệ $%s$ có nghiệm duy nhất là $(%s;%s)$.' % (sysx(a, b, e, c, d, f), N(x if ok else x + 1), N(y)), ok, r'Nghiệm đúng là $(%s;%s)$.' % (N(x), N(y))))(r.random() < .5))
@g('b2')
def _(r):
    x, y = r.randint(1, 6), r.randint(1, 6); a, b = r.randint(2, 6), r.randint(2, 6)
    if a == b or (a * x + b * y) % 1: return None
    p, q = a * x + b * y, b * x + a * y
    return Q(r'Cho hệ $%s$. Cộng từng vế rồi chia cho $%d$, ta được $x+y=$' % (sysx(a, b, p, b, a, q), a + b), x + y, [p + q, abs(p - q), x + y + 1], r'$%d(x+y)=%d$.' % (a + b, p + q))
@g('b2')
def _(r):
    x, y = nz(r, -4, 5), nz(r, -4, 5); a, b = nz(r, -4, 4), nz(r, -4, 4); c = nz(r, -4, 4)
    return Q(r'Hệ $%s$ có nghiệm $(%s;%s)$. Giá trị của $m$ là' % (cs('mx%s=%s' % (term(b, 'y'), N(a * x + b * y)), '%s=%s' % (xy(c, 1), N(c * x + y))), N(x), N(y)), a, [-a, a + 1, b if b != a else a + 2], r'Thay nghiệm: $%s=%s$.' % (term(x, 'm', True), N(a * x)))
# ---------- Bài 3 ----------
@g('b3')
def _(r):
    x, y = r.randint(12, 60), r.randint(5, 40)
    if x <= y: return None
    big = r.random() < .5
    return Q(r'Tổng của hai số bằng $%d$, hiệu của chúng bằng $%d$. Số %s là' % (x + y, x - y, 'lớn' if big else 'bé'), x if big else y, [y if big else x, (x + y) // 2, x + 1 if big else y + 1], r'$x+y=%d$, $x-y=%d$ nên $x=%d$, $y=%d$.' % (x + y, x - y, x, y))
@g('b3')
def _(r):
    v, w, t = r.randint(7, 14) * 5, r.randint(6, 12) * 5, r.randint(2, 4)
    if v <= w: return None
    return Q(r'Hai xe đi ngược chiều từ hai tỉnh cách nhau $%d$ km, khởi hành cùng lúc và gặp nhau sau $%d$ giờ. Xe thứ nhất nhanh hơn xe thứ hai $%d$ km/h. Tốc độ xe thứ nhất (km/h) là' % ((v + w) * t, t, v - w), v, [w, v + w, v + 5], r'$x+y=%d$, $x-y=%d$.' % (v + w, v - w))
@g('b3')
def _(r):
    n, m = r.randint(8, 30), r.randint(5, 25); T = n + m; c = r.random() < .5
    return Q(r'Một đàn gà và %s có $%d$ con, tất cả $%d$ chân. Số gà là' % ('thỏ' if c else 'chó', T, 2 * n + 4 * m), n, [m, T, n + 2], r'$x+y=%d$; $2x+4y=%d$.' % (T, 2 * n + 4 * m))
@g('b3')
def _(r):
    p, q = r.randint(5, 15), r.randint(16, 30); a, b, c, d = r.randint(2, 5), r.randint(1, 4), r.randint(1, 4), r.randint(2, 5)
    if a * d == b * c: return None
    return Q(r'Mua $%d$ bút và $%d$ vở hết $%d$ nghìn đồng; mua $%d$ bút và $%d$ vở cùng loại hết $%d$ nghìn đồng. Giá một bút (nghìn đồng) là' % (a, b, a * p + b * q, c, d, c * p + d * q), p, [q, p + 1, p + 2], r'Giải $%s$.' % sysx(a, b, a * p + b * q, c, d, c * p + d * q))
@g('b3')
def _(r):
    a, b = r.randint(1, 8), r.randint(1, 9)
    if a == b: return None
    d = b - a; k = 'lớn hơn' if d > 0 else 'nhỏ hơn'
    return Q(r'Một số có hai chữ số có tổng các chữ số bằng $%d$. Đổi chỗ hai chữ số được số mới %s số cũ $%d$. Số ban đầu là' % (a + b, k, 9 * abs(d)), 10 * a + b, [10 * b + a, 10 * a + b + 9, 11 * a], r'$x+y=%d$; $(10y+x)-(10x+y)=%s$.' % (a + b, N(9 * d)))
@g('b3')
def _(r):
    b, c = r.choice([(3, 6), (4, 12), (6, 12), (10, 15), (12, 24), (5, 20), (6, 30), (20, 30), (12, 60)]); t = Fr(1, 1) / (Fr(1, b) + Fr(1, c))
    if t.denominator != 1: return None
    v = r.random() < .5
    return Q(r'Hai %s cùng làm thì xong sau $%d$ giờ. Nếu làm một mình, %s thứ nhất cần $%d$ giờ. %s thứ hai làm một mình cần số giờ là' % (('vòi nước', t, 'vòi', b, 'Vòi') if v else ('đội công nhân', t, 'đội', b, 'Đội')), c, [b, c + b, c - 2], r'$\dfrac1{%d}-\dfrac1{%d}=\dfrac1{%d}$.' % (t, b, c))
@g('b3')
def _(r):
    n, l = r.randint(20, 40) * 10, r.randint(12, 35) * 10; p, q = r.choice([10, 20, 30]), r.choice([10, 20, 5, 15])
    if p == q: return None
    v = n * p / 100 + l * q / 100
    if v % 1: return None
    return Q(r'Tháng trước hai tổ làm được $%d$ sản phẩm. Tháng này tổ I vượt $%d\%%$, tổ II vượt $%d\%%$ nên làm thêm được $%d$ sản phẩm. Số sản phẩm tháng trước của tổ I là' % (n + l, p, q, v), n, [l, n + 10, n + int(n * p / 100)], r'$x+y=%d$; $%s x+%s y=%d$.' % (n + l, N(p / 100), N(q / 100), v))
@g('b3')
def _(r):
    l, w = r.randint(8, 30), r.randint(4, 20)
    if l <= w: return None
    return Q(r'Hình chữ nhật có chu vi $%d$ m, chiều dài hơn chiều rộng $%d$ m. Diện tích (m²) là' % (2 * (l + w), l - w), l * w, [l + w, 2 * l * w, l * w + l], r'Dài $%d$ m, rộng $%d$ m.' % (l, w))
@g('b3')
def _(r):
    v, u = r.randint(10, 25), r.randint(2, 5); t = r.randint(2, 4)
    return Q(r'Một ca nô xuôi dòng $%d$ km hết $%d$ giờ và ngược dòng $%d$ km cũng hết $%d$ giờ. Tốc độ dòng nước (km/h) là' % ((v + u) * t, t, (v - u) * t, t), u, [v, 2 * u, u + 1], r'$x+y=%d$; $x-y=%d$.' % (v + u, v - u))
@g('b3')
def _(r):
    a, b, m = r.choice([(5, 20, 300), (10, 30, 400), (10, 20, 500), (4, 12, 200), (20, 60, 400), (15, 40, 500)]); y = r.randint(1, 4) * m // 5; x = m - y; c = Fr(a * x + b * y, m)
    if c.denominator != 1: return None
    return Q(r'Trộn dung dịch $%d\%%$ với dung dịch $%d\%%$ để được $%d$ g dung dịch $%d\%%$. Khối lượng dung dịch $%d\%%$ cần dùng (g) là' % (a, b, m, c, a), x, [y if y != x else x + 10, m, x + 20], r'$x+y=%d$; $%dx+%dy=%d$.' % (m, a, b, c * m))
@g('b3')
def _(r):
    k = r.randint(2, 4); c = r.randint(3, 12); n = r.randint(1, 6) * 5; b = k * (c + n) - n
    if b <= c + 15 or b > 60: return None
    return Q(r'Hiện nay bố hơn con $%d$ tuổi. Sau $%d$ năm nữa tuổi bố gấp $%d$ lần tuổi con. Tuổi con hiện nay là' % (b - c, n, k), c, [b, c + n, c + 1], r'$x-y=%d$; $x+%d=%d(y+%d)$.' % (b - c, n, k, n))
# ---------- Bài 4 ----------
@g('b4')
def _(r):
    a, b = r.sample(range(-8, 9), 2); f = lambda t: '(x%s)' % pm(-t) if t else 'x'
    s = r.random() < .5
    return Q(r'%s các nghiệm của phương trình $%s%s=0$ là' % ('Tổng' if s else 'Tích', f(a) if a or not b else 'x', f(b)), a + b if s else a * b, [-(a + b), a - b] if s else [-a * b, a + b], r'Nghiệm $x=%s$, $x=%s$.' % (N(a), N(b)))
@g('b4')
def _(r):
    a, b, c, d = r.randint(2, 5), nz(r, -9, 9), r.randint(1, 4), nz(r, -9, 9); x, y = Fr(-b, a), Fr(-d, c)
    if x == y: return None
    f = lambda u, w: '$x=%s$ hoặc $x=%s$' % (N(u), N(w))
    return A(r'Phương trình $(%s)(%s)=0$ có nghiệm là' % (lin(a, b), lin(c, d)), f(x, y), [f(-x, -y), f(x, -y), f(-x, y)], r'$%s=0$ hoặc $%s=0$.' % (lin(a, b), lin(c, d)))
@g('b4')
def _(r):
    a, k = nz(r, -9, 9), r.randint(1, 6)
    return Q(r'Nghiệm khác $0$ của phương trình $%s=0$ là' % poly([k, -k * a, 0]), a, [-a, k * a if k > 1 else a + 1, a + 2], r'$%sx(x%s)=0$.' % (k if k > 1 else '', pm(-a)))
@g('b4')
def _(r):
    a, b = r.randint(1, 9), r.randint(1, 9)
    if a == b: return None
    v = r.random() < .5
    return Q(r'Nghiệm %s của $(x%s)^2=%d$ là' % ('lớn hơn' if v else 'nhỏ hơn', pm(-a), b * b), a + b if v else a - b, [a - b if v else a + b, b * b + a, -a - b], r'$x%s=\pm%d$.' % (pm(-a), b))
@g('b4')
def _(r):
    x, a = nz(r, -7, 9), nz(r, -6, 6); d = x - a
    if d == 0 or x == 0: return None
    k = r.randint(1, 6) * d
    return Q(r'Nghiệm của phương trình $\dfrac{%s}{x%s}=%s$ là' % (N(k), pm(-a), N(k // d)), x, [x + 1, -x, d if d != x else x + 2], r'ĐKXĐ $x\ne%s$; $x%s=%s$.' % (N(a), pm(-a), N(d)))
@g('b4')
def _(r):
    p, q, x = r.randint(1, 7), r.randint(1, 7), nz(r, -6, 9)
    if p == q: return None
    # p/(x-a) = q/(x-b): p(x-b)=q(x-a) → x(p-q)=pb-qa
    a = nz(r, -6, 6); t = x * (p - q) + q * a
    if t % p: return None
    b = t // p
    if x in (a, b) or a == b or b == 0: return None
    return Q(r'Nghiệm của phương trình $\dfrac{%d}{x%s}=\dfrac{%d}{x%s}$ là' % (p, pm(-a), q, pm(-b)), x, [-x, a, b], r'ĐKXĐ $x\ne%s$, $x\ne%s$; $%d(x%s)=%d(x%s)$.' % (N(a), N(b), p, pm(-b), q, pm(-a)))
@g('b4')
def _(r):
    a, b = r.sample([i for i in range(-7, 8) if i], 2); c = r.randint(1, 9)
    f = lambda u, w: r'$x\ne%s$ và $x\ne%s$' % (N(u), N(w))
    return A(r'Điều kiện xác định của $\dfrac{%d}{x%s}+\dfrac{x}{x%s}=1$ là' % (c, pm(-a), pm(-b)), f(a, b), [f(-a, -b), r'$x\ne%s$' % N(a), r'$x\ne%s$' % N(b), r'$x\ne0$'], 'Mọi mẫu phải khác $0$.')
@g('b4')
def _(r):
    a = r.randint(1, 9); ok = r.random() < .5
    return S(r'Phương trình $\dfrac{x^2-%d}{x%s%d}=0$ có nghiệm duy nhất $x=%s$.' % (a * a, '-', a, N(-a if ok else a)), ok, r'$x=\pm%d$ nhưng ĐKXĐ $x\ne%d$ nên chỉ nhận $x=-%d$.' % (a, a, a))
@g('b4')
def _(r):
    v, t = r.randint(8, 14) * 5, r.randint(2, 5); s = v * t; d = r.choice([5, 10]); 
    return Q(r'Một xe đi quãng đường $%d$ km với tốc độ $x$ km/h hết $%d$ giờ. Từ phương trình $\dfrac{%d}{x}=%d$, ta được $x=$' % (s, t, s, t), v, [v + d, s * t, v - d], r'$x=%d:%d$.' % (s, t))
@g('b4')
def _(r):
    a, b = r.randint(1, 5), r.randint(1, 6); c = nz(r, -5, 5)
    # (x+c)(ax+b) = (x+c)(…)
    d = nz(r, -6, 6); k = r.randint(1, 5)
    if k == a: return None
    x = Fr(d - b, a - k)
    if x.denominator > 1 or x == -c: return None
    f = lambda u, w: '$x=%s$ hoặc $x=%s$' % (N(u), N(w))
    return A(r'Phương trình $(x%s)(%s)=(x%s)(%s)$ có nghiệm' % (pm(c), lin(a, b), pm(c), lin(k, d)), f(-c, int(x)), ['$x=%s$' % N(int(x)), '$x=%s$' % N(-c), f(c, int(x))], r'Chuyển vế: $(x%s)(%s)=0$; không chia hai vế cho $x%s$.' % (pm(c), lin(a - k, b - d), pm(c)))
@g('b4')
def _(r):
    a, b = r.randint(2, 9), nz(r, -9, 9); ok = r.random() < .5; x = Fr(-b, a)
    return S(r'Tập nghiệm của phương trình $x(%s)=0$ gồm $x=0$ và $x=%s$.' % (lin(a, b), N(x if ok else -x)), ok, r'$%s=0$ khi $x=%s$.' % (lin(a, b), N(x)))
# ---------- Bài 5 ----------
@g('b5')
def _(r):
    c, d = r.randint(2, 9), nz(r, -9, 9); neg = r.random() < .5; k = -c if neg else c; ok = r.random() < .5; s = '>' if neg == ok else '<'
    # a<b → k a ? k b
    true = '>' if neg else '<'
    s = true if ok else ('<' if neg else '>')
    return S(r'Nếu $a<b$ thì $%s%s%s$.' % (lin(k, d, 'a'), s, lin(k, d, 'b')), ok, 'Nhân với số ' + ('âm phải đổi chiều.' if neg else 'dương giữ nguyên chiều.'))
@g('b5')
def _(r):
    k, d = nz(r, -9, 9), r.randint(1, 9)
    if abs(k) == 1: return None
    s = '>' if k > 0 else '<'; o = '<' if k > 0 else '>'
    return A(r'Cho $a>b$. So sánh $%s$ và $%s$ ta được' % (lin(k, d, 'a'), lin(k, d, 'b')), '$%s%s%s$' % (lin(k, d, 'a'), s, lin(k, d, 'b')), ['$%s%s%s$' % (lin(k, d, 'a'), o, lin(k, d, 'b')), '$%s=%s$' % (lin(k, d, 'a'), lin(k, d, 'b')), 'không so sánh được'], 'Nhân với $%d$ rồi cộng $%d$.' % (k, d))
@g('b5')
def _(r):
    n = r.randint(15, 90); w = r.choice([('không vượt quá', r'\le'), ('không nhỏ hơn', r'\ge'), ('ít nhất là', r'\ge'), ('nhiều nhất là', r'\le'), ('lớn hơn', '>'), ('nhỏ hơn', '<')]); x = r.choice([('Tốc độ', 'v', 'km/h'), ('Cân nặng', 'm', 'kg'), ('Số tuổi', 't', 'tuổi'), ('Nhiệt độ', 'T', 'độ C')])
    return A(r'“%s $%s$ %s $%d$ %s” được viết là' % (x[0], x[1], w[0], n, x[2]), '$%s%s%d$' % (x[1], w[1], n), ['$%s%s%d$' % (x[1], o, n) for o in ['<', r'\le', '>', r'\ge'] if o != w[1]], '“Không vượt quá”, “nhiều nhất” là $\\le$; “không nhỏ hơn”, “ít nhất” là $\\ge$.')
@g('b5')
def _(r):
    a = r.randint(1000, 3000); k = r.randint(2, 19); neg = r.random() < .5; ok = r.random() < .5; k = -k if neg else k; tr = '>' if neg else '<'; fa = '<' if neg else '>'
    return S(r'$%d\cdot%s%s%d\cdot%s$.' % (a, N(k, True), tr if ok else fa, a + 1, N(k, True)), ok, r'$%d<%d$, nhân với số %s.' % (a, a + 1, 'âm: đổi chiều' if neg else 'dương: giữ chiều'))
@g('b5')
def _(r):
    lo = r.randint(-9, 5); hi = lo + r.randint(2, 6); c = nz(r, -6, 6)
    return A(r'Cho $%s<a<%s$. Khẳng định nào đúng?' % (N(lo), N(hi)), '$%s<a%s<%s$' % (N(lo + c), pm(c), N(hi + c)), ['$%s<a%s<%s$' % (N(lo - c), pm(c), N(hi - c)), '$%s<a%s<%s$' % (N(lo), pm(c), N(hi)), '$%s<a%s<%s$' % (N(lo + c), pm(-c), N(hi + c))], r'Cộng $%s$ vào các vế.' % N(c))
@g('b5')
def _(r):
    lo = r.randint(1, 6); hi = lo + r.randint(1, 5); k = r.randint(2, 6)
    return A(r'Cho $%d<x<%d$. Khi đó $-%dx$ thỏa mãn' % (lo, hi, k), '$-%d<-%dx<-%d$' % (k * hi, k, k * lo), ['$-%d<-%dx<-%d$' % (k * lo, k, k * hi), '$%d<-%dx<%d$' % (k * lo, k, k * hi), '$-%d<-%dx<-%d$' % (hi, k, lo)], 'Nhân với số âm thì đổi chiều.')
@g('b5')
def _(r):
    m = r.randint(2, 30)
    return Q(r'Giá trị nhỏ nhất của biểu thức $(x%s)^2%s$ là' % (pm(nz(r, -9, 9)), pm(m)), m, [0, -m, m + 1], r'Bình phương luôn không âm.')
@g('b5')
def _(r):
    m, k = r.randint(2, 30), nz(r, -9, 9)
    return Q(r'Giá trị lớn nhất của biểu thức $%d-(x%s)^2$ là' % (m, pm(k)), m, [0, m - k * k if m - k * k != m else m + 3, m + 1], r'$-(x%s)^2\le0$.' % pm(k))
@g('b5')
def _(r):
    p = r.choice([('$a<b$ và $b<c$ thì $a<c$', True), ('$a>b$ và $c>d$ thì $a+c>b+d$', True), ('$a>b$ thì $a^2>b^2$', False), ('$a>b$ và $c<0$ thì $ac<bc$', True), ('$a<b$ và $c>0$ thì $ac<bc$', True), ('$a>b$ thì $-a>-b$', False), (r'$a>b>0$ thì $\dfrac1a<\dfrac1b$', True), ('$a>b$ thì $a-b<0$', False), (r'$a\ge b$ và $b\ge a$ thì $a=b$', True), ('$a>b$ và $c>d$ thì $a-c>b-d$', False)])
    return S('Nếu ' + p[0] + '.', p[1], 'Dùng tính chất bắc cầu và liên hệ thứ tự với phép cộng, phép nhân.' if p[1] else 'Có thể chỉ ra phản ví dụ bằng số.')
@g('b5')
def _(r):
    k, c, d = r.randint(2, 9), r.randint(1, 9), r.randint(10, 30); neg = r.random() < .5
    return A(r'Biết $%s%d%s%s$. So sánh $a$ và $b$.' % (term(-k if neg else k, 'a', True), 0, '', '') if False else r'Biết $%s<%s$. So sánh $a$ và $b$ ta được' % (lin(-k if neg else k, c, 'a'), lin(-k if neg else k, c, 'b')), '$a>b$' if neg else '$a<b$', ['$a<b$' if neg else '$a>b$', '$a=b$', r'$a\le b$' if neg else r'$a\ge b$'], r'Bớt hai vế $%d$ rồi chia cho $%s$.' % (c, N(-k if neg else k)))
@g('b5')
def _(r):
    n, m = r.randint(4, 9), r.randint(20, 45); T = n * m + r.randint(1, m - 1)
    return Q(r'Mỗi chuyến xe chở tối đa $%d$ người. Để chở $%d$ người cần ít nhất số chuyến là' % (m, T), n + 1, [n, n + 2, n + 3], r'$%dx\ge%d$, $x$ là số nguyên.' % (m, T))
# ---------- Bài 6 ----------
OPS = [('<', '>'), ('>', '<'), (r'\le', r'\ge'), (r'\ge', r'\le')]
@g('b6')
def _(r):
    a, x0 = nz(r, -7, 7), r.randint(-8, 9); b = -a * x0; o, o2 = r.choice(OPS); t = o if a > 0 else o2; f = o2 if a > 0 else o
    if abs(a) == 1: return None
    return A(r'Nghiệm của bất phương trình $%s%s0$ là' % (lin(a, b), o), '$x%s%s$' % (t, N(x0)), ['$x%s%s$' % (f, N(x0)), '$x%s%s$' % (t, N(-x0)) if x0 else '$x%s1$' % t, '$x%s%s$' % (f, N(-x0)) if x0 else '$x%s1$' % f], r'$%s%s%s$, chia cho $%s$%s.' % (term(a, 'x', True), o, N(-b), N(a), ' và đổi chiều' if a < 0 else ''))
@g('b6')
def _(r):
    a, x0, c = r.randint(2, 6), r.randint(-6, 9), nz(r, -5, 5); d = nz(r, -9, 9); k = a - c
    if k == 0 or abs(k) == 1 or c == a: return None
    b = d - k * x0; o, o2 = r.choice(OPS); t = o if k > 0 else o2; f = o2 if k > 0 else o   # ax+b o cx+d
    return A(r'Giải $%s%s%s$ ta được' % (lin(a, b), o, lin(c, d)), '$x%s%s$' % (t, N(x0)), ['$x%s%s$' % (f, N(x0)), '$x%s%s$' % (t, N(x0 + 1)), '$x%s%s$' % (f, N(x0 + 1))], r'$%s%s%s$.' % (term(k, 'x', True), o, N(k * x0)))
@g('b6')
def _(r):
    a, b = r.randint(2, 7), r.randint(-30, 30); v = math.floor(Fr(-b, a)) + 1
    return Q(r'Số nguyên nhỏ nhất thỏa mãn $%s>0$ là' % lin(a, b), v, [v - 1, v + 1, -v], r'$x>%s$.' % N(Fr(-b, a)))
@g('b6')
def _(r):
    a, b = r.randint(2, 7), r.randint(-20, 40); v = math.floor(Fr(b, a))
    return Q(r'Số nguyên lớn nhất thỏa mãn $%s\ge0$ là' % lin(-a, b), v, [v + 1, v - 1, -v], r'$x\le%s$.' % N(Fr(b, a)))
@g('b6')
def _(r):
    a, b, x = nz(r, -5, 5), nz(r, -9, 9), r.randint(-4, 5); o = r.choice(['<', '>']); v = a * x + b; ok = v < 0 if o == '<' else v > 0
    return S(r'$x=%s$ là một nghiệm của bất phương trình $%s%s0$.' % (N(x), lin(a, b), o), ok, r'Thay vào, vế trái bằng $%s$.' % N(v))
@g('b6')
def _(r):
    n = r.randint(3, 12); p = r.randint(8, 25); f = r.randint(20, 90); T = f + n * p + r.randint(0, p - 1)
    return Q(r'Bạn Nam có $%d$ nghìn đồng, mua một hộp màu giá $%d$ nghìn đồng, còn lại mua vở giá $%d$ nghìn đồng một quyển. Số vở nhiều nhất mua được là' % (T, f, p), n, [n + 1, n - 1, T // p if T // p != n else n + 2], r'$%dx+%d\le%d$.' % (p, f, T))
@g('b6')
def _(r):
    k, a, b = r.randint(2, 5), r.randint(2, 9), r.randint(1, 5); n = r.choice([20, 25, 30]); x = r.randint(n // 2, n - 2); T = k * x - b * (n - x)
    if T <= 0 or b >= k: return None
    T -= r.randint(0, k + b - 1)
    return Q(r'Bài thi có $%d$ câu, mỗi câu đúng được $%d$ điểm, mỗi câu sai bị trừ $%d$ điểm, làm hết các câu. Để đạt ít nhất $%d$ điểm cần đúng ít nhất số câu là' % (n, k, b, T), x, [x - 1, x + 1, x + 2], r'$%dx-%d(%d-x)\ge%d$.' % (k, b, n, T))
@g('b6')
def _(r):
    t = r.choice([('2x-%d>0', True), ('x^2-%d<0', False), (r'\dfrac{%d}x>1', False), ('0x+%d>0', False), (r'%d-x\le0', True), (r'\sqrt x>%d', False), ('%dx<7', True), (r'%dx+y>0', False)])
    return S('$' + t[0] % r.randint(2, 9) + r'$ là bất phương trình bậc nhất một ẩn $x$.', t[1], r'Dạng $ax+b>0$ (hoặc $<,\ge,\le$) với $a\ne0$.')
@g('b6')
def _(r):
    a, b = r.randint(2, 6), r.randint(5, 45); n = max(0, math.ceil(Fr(b, a)))
    return Q(r'Số các số tự nhiên $x$ thỏa mãn $%dx<%d$ là' % (a, b), n, [n - 1, n + 1, n + 2], r'$x<%s$; nhớ kể cả số $0$.' % N(Fr(b, a)))
@g('b6')
def _(r):
    p, q, k = r.randint(2, 5), r.randint(2, 5), r.randint(1, 4); x0 = nz(r, -6, 9)
    if p == q: return None
    # x/p - x/q > c
    c = Fr(x0, p) - Fr(x0, q)
    if c.denominator != 1 or c == 0: return None
    o = '>' if p < q else '<'; u = '<' if p < q else '>'
    return A(r'Nghiệm của $\dfrac x{%d}-\dfrac x{%d}>%s$ là' % (p, q, N(c)), '$x%s%s$' % (o, N(x0)), ['$x%s%s$' % (u, N(x0)), '$x%s%s$' % (o, N(-x0)), '$x%s%s$' % (u, N(-x0))], r'Nhân hai vế với $%d>0$: $%sx>%s$.' % (p * q, N(q - p) if abs(q - p) > 1 else ('' if q > p else '-'), N(c * p * q)))
@g('b6')
def _(r):
    f1, p1, p2 = r.choice([(60, 1, 2), (90, 1, 3), (50, 2, 4), (120, 2, 5), (80, 3, 5), (100, 2, 4)]); m = f1 // (p2 - p1)
    if f1 % (p2 - p1): return None
    return Q(r'Gói cước A: $%d$ nghìn đồng/tháng và $%d$ nghìn đồng/phút. Gói B: không phí cố định, $%d$ nghìn đồng/phút. Gọi nhiều hơn bao nhiêu phút mỗi tháng thì gói A rẻ hơn?' % (f1, p1, p2), m, [f1, m + 10, m - 10], r'$%d+%dx<%dx$.' % (f1, p1, p2))
# ---------- Bài 7 ----------
@g('b7')
def _(r):
    a = r.randint(2, 30); return Q(r'Giá trị của $\sqrt{%d}$ là' % (a * a), a, [a * a // 2, -a, a + 1], r'$%d^2=%d$ và $%d>0$.' % (a, a * a, a))
@g('b7')
def _(r):
    a = r.randint(2, 20); f = lambda s: s
    return A(r'Các căn bậc hai của $%d$ là' % (a * a), r'$%d$ và $-%d$' % (a, a), ['$%d$' % a, '$-%d$' % a, r'$%d$ và $-%d$' % (a * a, a * a)], 'Số dương có hai căn bậc hai đối nhau.')
@g('b7')
def _(r):
    a = r.randint(2, 40); return Q(r'Giá trị của $\sqrt{(-%d)^2}$ là' % a, a, [-a, a * a, 2 * a], r'$\sqrt{A^2}=|A|$.')
@g('b7')
def _(r):
    a, b = nz(r, -6, 6), nz(r, -12, 12); x = Fr(-b, a); o, w = (r'\ge', r'\le') if a > 0 else (r'\le', r'\ge')
    return A(r'$\sqrt{%s}$ xác định khi' % lin(a, b), '$x%s%s$' % (o, N(x)), ['$x%s%s$' % (w, N(x)), r'$x\ne%s$' % N(x), '$x%s%s$' % (o, N(-x))], r'$%s\ge0$.' % lin(a, b))
@g('b7')
def _(r):
    m = r.choice([2, 3, 5, 6, 7, 8, 10, 11, 12, 13]); s = sqrt(m); k = r.choice([math.floor(s), math.ceil(s), math.ceil(s) + 1]); big = k > s
    a, b = (str(k), r'\sqrt{%d}' % m) if big else (r'\sqrt{%d}' % m, str(k))
    return A(r'Rút gọn $\sqrt{(\sqrt{%d}-%d)^2}$ được' % (m, k), '$%s-%s$' % (a, b), ['$%s-%s$' % (b, a), r'$\sqrt{%d}+%d$' % (m, k), '$%d$' % abs(m - k * k) if abs(m - k * k) else '$1$'], r'$|\sqrt{%d}-%d|$ và $\sqrt{%d}%s%d$.' % (m, k, m, '<' if big else '>', k))
@g('b7')
def _(r):
    k = r.randint(1, 9); neg = r.random() < .5
    return A(r'Với $x%s0$, rút gọn $\sqrt{%s}$ được' % ('<' if neg else r'\ge', term(k * k, 'x^2', True)), '$%s$' % term(-k if neg else k, 'x', True), ['$%s$' % term(k if neg else -k, 'x', True), '$%s$' % term(k * k, 'x', True) if k > 1 else '$x^2$', '$%s$' % term(k, 'x^2', True) if k > 1 else r'$\sqrt x$'], r'$|%s|$ với $x%s0$.' % (term(k, 'x', True), '<' if neg else r'\ge'))
@g('b7')
def _(r):
    a, b, c = r.randint(2, 12), r.randint(2, 12), r.randint(2, 9); s = r.choice([1, -1])
    return Q(r'Tính $\sqrt{%d}%s%d\sqrt{%d}$, kết quả là' % (a * a, '+' if s > 0 else '-', c, b * b), a + s * c * b, [a - s * c * b, a + s * b, a + s * c * b * b], r'$%d%s%d\cdot%d$.' % (a, '+' if s > 0 else '-', c, b))
@g('b7')
def _(r):
    a = r.randint(2, 15); return Q(r'Giá trị $x\ge0$ thỏa mãn $\sqrt x=%d$ là' % a, a * a, [a, 2 * a, a * a + 1], r'$x=%d^2$.' % a)
@g('b7')
def _(r):
    a = r.randint(2, 15); p = r.choice([(r'$\sqrt{%d}=\pm%d$' % (a * a, a), False), (r'Số $-%d$ là một căn bậc hai của $%d$' % (a, a * a), True), (r'Số $-%d$ không có căn bậc hai' % (a * a), True), (r'$\sqrt{%d}=%d$' % (a * a, a), True), (r'$(\sqrt{%d})^2=%d$' % (a, a), True), (r'$\sqrt{(-%d)^2}=-%d$' % (a, a), False)])
    return S(p[0] + '.', p[1], r'$\sqrt a$ chỉ căn bậc hai số học (không âm).')
@g('b7')
def _(r):
    a = r.randint(4, 25); return Q(r'Mảnh vườn hình vuông có diện tích $%d$ m². Độ dài cạnh (m) là' % (a * a), a, [a * a // 4, 2 * a, a + 2], r'$\sqrt{%d}$.' % (a * a))
@g('b7')
def _(r):
    n = r.choice([i for i in range(5, 120) if isqrt(i) ** 2 != i]); k = isqrt(n)
    return Q(r'Số nguyên lớn nhất không vượt quá $\sqrt{%d}$ là' % n, k, [k + 1, k - 1, n // 2], r'$%d<%d<%d$.' % (k * k, n, (k + 1) ** 2))
@g('b7')
def _(r):
    x, k = r.randint(1, 12), r.randint(1, 9); a = r.randint(1, 3)
    return Q(r'Giá trị của $\sqrt{%s}$ tại $x=%s$ là' % (lin(a, k * k - a * x), N(x)), k, [k * k, k + 1, 2 * k], r'$\sqrt{%d}$.' % (k * k))
# ---------- Bài 8 ----------
@g('b8')
def _(r):
    a, b = r.randint(2, 12), r.randint(2, 12); return Q(r'Tính $\sqrt{%d\cdot%d}$, kết quả là' % (a * a, b * b), a * b, [a + b, a * b * 2, a * a * b], r'$\sqrt{%d}\cdot\sqrt{%d}=%d\cdot%d$.' % (a * a, b * b, a, b))
@g('b8')
def _(r):
    m = r.choice([2, 3, 5, 6, 7, 10]); a, b = r.randint(1, 6), r.randint(1, 6); return Q(r'Tính $\sqrt{%d}\cdot\sqrt{%d}$, kết quả là' % (m * a * a, m * b * b), m * a * b, [a * b, m * (a + b), m * a * b + m], r'$=\sqrt{%d}$.' % ((m * a * b) ** 2))
@g('b8')
def _(r):
    m = r.choice([2, 3, 5, 6, 7, 10, 11]); a = r.randint(2, 9); return Q(r'Tính $\dfrac{\sqrt{%d}}{\sqrt{%d}}$, kết quả là' % (m * a * a, m), a, [a * a, a * m, a + 1], r'$=\sqrt{\dfrac{%d}{%d}}=\sqrt{%d}$.' % (m * a * a, m, a * a))
@g('b8')
def _(r):
    a, b = r.randint(1, 11), r.randint(2, 13)
    if gcd(a, b) > 1: return None
    f = lambda x, y: r'$\dfrac{%d}{%d}$' % (x, y)
    return A(r'$\sqrt{\dfrac{%d}{%d}}$ bằng' % (a * a, b * b), f(a, b), [f(b, a), f(a * a, b), f(a, b * b)], 'Khai căn một thương.')
@g('b8')
def _(r):
    a, b, c = r.choice(PYT); 
    return Q(r'Tính $\sqrt{%d^2-%d^2}$, kết quả là' % (c, a), b, [c - a, a, c + a], r'$\sqrt{(%d-%d)(%d+%d)}=\sqrt{%d}$.' % (c, a, c, a, b * b))
@g('b8')
def _(r):
    a, b, c = r.choice(PYT); ok = r.random() < .5
    return S(r'$\sqrt{%d+%d}=%s$.' % (a * a, b * b, str(c) if ok else r'%d+%d' % (a, b)), ok, r'$\sqrt{%d}=%d$; căn của tổng không bằng tổng các căn.' % (c * c, c))
@g('b8')
def _(r):
    k, m = r.randint(2, 9), r.randint(1, 3); neg = r.random() < .5; b = 'b' if m == 1 else 'b^%d' % m; x = '%s%s' % (N(k), 'a' + b)
    return A(r'Với $a%s0$, $b\ge0$, rút gọn $\sqrt{%da^2b^{%d}}$ được' % ('<' if neg else r'\ge', k * k, 2 * m), '$%s%s$' % ('-' if neg else '', x), ['$%s%s$' % ('' if neg else '-', x), '$%da%s$' % (k * k, b), '$%da^2%s$' % (k, b)], r'$=%d|a|%s$.' % (k, b))
@g('b8')
def _(r):
    m = r.choice([2, 3, 5, 6, 7]); a, b = r.randint(2, 6), r.randint(1, 6)
    if a <= b: return None
    s = r.choice([1, -1]); return Q(r'Tính $(\sqrt{%d}%s\sqrt{%d})\cdot\sqrt{%d}$, kết quả là' % (m * a * a, '+' if s > 0 else '-', m * b * b, m), m * (a + s * b), [m * (a - s * b), a + s * b, m * a * b], r'$=%d%s%d$.' % (m * a, '+' if s > 0 else '-', m * b))
@g('b8')
def _(r):
    a, b = r.randint(2, 9), r.randint(1, 9); d = r.choice([10, 100]); v = a / d
    return Q(r'Tính $\sqrt{%s\cdot%d}$, kết quả là' % (N(v * v), b * b * 100), rd(v * b * 10, 4), [rd(v * b, 4), rd(v * b * 100, 4), a * b * 10], r'$=%s\cdot%d$.' % (N(v), b * 10))
@g('b8')
def _(r):
    w, h = r.randint(2, 8), r.randint(2, 6); m = r.choice([2, 3, 5]); return Q(r'Hình chữ nhật có hai kích thước $\sqrt{%d}$ cm và $\sqrt{%d}$ cm. Diện tích (cm²) là' % (m * w * w, m * h * h), m * w * h, [w * h, m * (w + h), 2 * m * w * h], 'Nhân hai căn thức.')
@g('b8')
def _(r):
    a, b = r.sample(range(2, 40), 2); return A(r'Tích $\sqrt{%d}\cdot\sqrt{%d}$ bằng' % (a, b), r'$\sqrt{%d}$' % (a * b), [r'$\sqrt{%d}$' % (a + b), '$%d$' % (a * b), r'$\sqrt{%d}$' % (a * b + a)], r'$\sqrt A\cdot\sqrt B=\sqrt{AB}$.')
# ---------- Bài 9 ----------
MS = [2, 3, 5, 6, 7, 10]
@g('b9')
def _(r):
    k, m = r.randint(2, 12), r.choice(MS); return Q(r'Biết $\sqrt{%d}=k\sqrt{%d}$. Giá trị của $k$ là' % (k * k * m, m), k, [k * k, k + 1, k * m], r'$%d=%d^2\cdot%d$.' % (k * k * m, k, m))
@g('b9')
def _(r):
    k, m = nz(r, -9, 9), r.choice(MS)
    if abs(k) == 1: return None
    s = '-' if k < 0 else ''; t = '' if k < 0 else '-'
    return A(r'Đưa thừa số vào trong dấu căn: $%d\sqrt{%d}$ bằng' % (k, m), r'$%s\sqrt{%d}$' % (s, k * k * m), [r'$%s\sqrt{%d}$' % (t, k * k * m), r'$%s\sqrt{%d}$' % (s, abs(k) * m), r'$%s\sqrt{%d}$' % (s, abs(k) * m * m)], r'$%d^2\cdot%d=%d$%s.' % (abs(k), m, k * k * m, ', giữ dấu trừ ở ngoài' if k < 0 else ''))
@g('b9')
def _(r):
    m = r.choice(MS); a, b, c = r.sample(range(1, 8), 3); s, t = r.choice([1, -1]), r.choice([1, -1]); v = a + s * b + t * c
    return Q(r'Biết $\sqrt{%d}%s\sqrt{%d}%s\sqrt{%d}=k\sqrt{%d}$. Giá trị của $k$ là' % (a * a * m, '+' if s > 0 else '-', b * b * m, '+' if t > 0 else '-', c * c * m, m), v, [a + b + c if v != a + b + c else v + 1, -v, v + 2], r'$k=%d%s%s$.' % (a, pm(s * b), pm(t * c)))
@g('b9')
def _(r):
    m, k = r.choice(MS), r.randint(1, 9); return A(r'Trục căn thức ở mẫu của $\dfrac{%d}{\sqrt{%d}}$ được' % (k * m, m), D(rt(k, m)), [D(rt(k * m, m)), r'$\dfrac{\sqrt{%d}}{%d}$' % (m, m), D(rt(k + 1, m))], r'$\dfrac{%d\sqrt{%d}}{%d}$.' % (k * m, m, m))
@g('b9')
def _(r):
    m = r.choice([2, 3, 5, 6, 7, 10, 11]); b = r.randint(1, 3); d = m - b * b
    if d < 1: return None
    k = r.randint(1, 5); f = lambda c, s, n: ('$%s$' if c == 1 else '$' + str(c) + '(%s)$') % (r'\sqrt{%d}%s%d' % (n, s, b))
    return A(r'Trục căn thức ở mẫu: $\dfrac{%d}{\sqrt{%d}-%d}$ bằng' % (k * d, m, b), f(k, '+', m), [f(k, '-', m), f(k + 1, '+', m), f(k * d if d > 1 else k + 2, '+', m)], r'Nhân cả tử và mẫu với $\sqrt{%d}+%d$; mẫu bằng $%d$.' % (m, b, d))
@g('b9')
def _(r):
    a, b = r.randint(2, 15), r.randint(1, 3)
    if isqrt(a) ** 2 == a: return None
    return Q(r'Tính $(\sqrt{%d}-%d)(\sqrt{%d}+%d)$, kết quả là' % (a, b, a, b), a - b * b, [a + b * b, a - b, a * a - b * b], r'$(\sqrt{%d})^2-%d^2$.' % (a, b))
@g('b9')
def _(r):
    a, b = r.sample([2, 3, 5, 6, 7, 10], 2)
    if a < b: a, b = b, a
    f = lambda s, d: (r'$\sqrt{%d}%s\sqrt{%d}$' % (a, s, b)) if d == 1 else r'$\dfrac{\sqrt{%d}%s\sqrt{%d}}{%d}$' % (a, s, b, d)
    return A(r'Trục căn thức ở mẫu của $\dfrac1{\sqrt{%d}+\sqrt{%d}}$ được' % (a, b), f('-', a - b), [f('+', a - b), f('-', a + b), f('+', a + b)], r'Nhân với $\sqrt{%d}-\sqrt{%d}$.' % (a, b))
@g('b9')
def _(r):
    k = r.randint(2, 9); x = r.choice([i for i in range(2, 12) if i != k]); return Q(r'Rút gọn $P=\dfrac{x-%d}{\sqrt x-%d}$ ($x\ge0$, $x\ne%d$) rồi tính $P$ khi $x=%d$, kết quả là' % (k * k, k, k * k, x * x), x + k, [abs(x - k), x * k, x * x + k], r'$P=\sqrt x+%d$.' % k)
@g('b9')
def _(r):
    m, a, b = r.choice(MS), r.randint(1, 9), r.randint(1, 9); ok = r.random() < .5
    return S(r'$%s+%s=%s$.' % (rt(a, m), rt(b, m), rt(a + b, m) if ok else r'%s' % rt(a + b, 2 * m)), ok, 'Cộng căn đồng dạng: cộng hệ số, giữ nguyên căn.')
@g('b9')
def _(r):
    (a, m), (b, n) = [(r.randint(2, 6), r.choice(MS)) for _ in range(2)]; x, y = a * a * m, b * b * n
    if x == y: return None
    ok = r.random() < .5; s = '>' if (x > y) == ok else '<'
    return S(r'$%s%s%s$.' % (rt(a, m), s, rt(b, n)), ok, r'So sánh $\sqrt{%d}$ và $\sqrt{%d}$.' % (x, y))
@g('b9')
def _(r):
    a = r.randint(2, 7); b = r.randint(1, 3); m = r.choice(MS)
    # (a+b√m)² hệ số
    return Q(r'Khai triển $(%d+%s)^2=p+q\sqrt{%d}$ với $p,q$ là số nguyên. Giá trị của $p$ là' % (a, rt(b, m), m), a * a + b * b * m, [a * a + b * m, 2 * a * b, a * a + b * b * m + 2 * a * b], r'$p=%d^2+%d$.' % (a, b * b * m))
@g('b9')
def _(r):
    a, m = r.randint(2, 9), r.choice([2, 3, 5]); return A(r'Hình vuông có diện tích $%d$ cm² có độ dài cạnh là' % (a * a * m), r'$%s$ cm' % rt(a, m), [r'$%s$ cm' % rt(a * a, m), r'$%s$ cm' % rt(m, a) if isqrt(a) ** 2 != a and a != m else r'$%d$ cm' % (a * m), r'$%s$ cm' % rt(a + 1, m)], r'$\sqrt{%d}$.' % (a * a * m))
# ---------- Bài 10 ----------
@g('b10')
def _(r):
    a = nz(r, -10, 10); return Q(r'Giá trị của $\sqrt[3]{%d}$ là' % a ** 3, a, [-a, a * a if a * a != a else a + 2, a + 1], r'$%s^3=%d$.' % (N(a, True), a ** 3))
@g('b10')
def _(r):
    a, b = nz(r, -6, 6), nz(r, -6, 6); s = r.choice([1, -1]); return Q(r'Tính $\sqrt[3]{%d}%s\sqrt[3]{%d}$, kết quả là' % (a ** 3, '+' if s > 0 else '-', b ** 3), a + s * b, [a - s * b, a * b, a + s * b + 1], r'$%s%s%s$.' % (N(a), '+' if s > 0 else '-', N(b, True)))
@g('b10')
def _(r):
    a = r.randint(2, 20); return Q(r'Thùng hình lập phương có thể tích $%d$ dm³. Độ dài cạnh (dm) là' % a ** 3, a, [a * a, 3 * a, a + 1], r'$\sqrt[3]{%d}$.' % a ** 3)
@g('b10')
def _(r):
    a, b = r.randint(2, 7), r.randint(2, 9); return Q(r'Tính $\sqrt[3]{-%d}+\sqrt{%d}$, kết quả là' % (a ** 3, b * b), b - a, [a + b, a - b, -a - b], r'$-%d+%d$.' % (a, b))
@g('b10')
def _(r):
    a = nz(r, -6, 6); return Q(r'Giá trị của $x$ thỏa mãn $\sqrt[3]x=%s$ là' % N(a), a ** 3, [3 * a, -a ** 3, a * a], r'$x=%s^3$.' % N(a, True))
@g('b10')
def _(r):
    a = r.randint(2, 9); m = r.choice([2, 3, 5]); p = r.choice([(r'Mọi số thực đều có đúng một căn bậc ba', True), (r'$\sqrt[3]{-%d}=-%d$' % (a ** 3, a), True), (r'$\sqrt[3]{-%d}$ không tồn tại' % a, False), (r'$\sqrt[3]{x^3}=|x|$ với mọi $x$' , False), (r'$(\sqrt[3]{%d})^3=%d$' % (m, m), True), (r'$\sqrt[3]{%d}=\pm%d$' % (a ** 3, a), False), (r'$\sqrt[3]{(%d-\sqrt{%d})^3}=%d-\sqrt{%d}$' % (a, m, a, m), True), (r'Căn bậc ba của $%d$ là $%d$' % (a ** 3, a), True), (r'Căn bậc ba của $%d$ là $%d$' % (3 * a, a), False)])
    return S(p[0] + '.', p[1], r'Căn bậc ba của $a$ là số duy nhất có lập phương bằng $a$.')
@g('b10')
def _(r):
    k, c = r.randint(1, 5), nz(r, -9, 9); return A(r'Rút gọn $\sqrt[3]{(%s)^3}$ được' % lin(k, c), '$%s$' % lin(k, c), ['$|%s|$' % lin(k, c), '$%s$' % lin(-k, -c), '$%s$' % lin(3 * k, 3 * c)], r'$\sqrt[3]{A^3}=A$.')
@g('b10')
def _(r):
    x, a = nz(r, -4, 5), nz(r, -5, 5); v = r.randint(2, 4) * r.choice([1, -1]); k = r.randint(1, 4); c = v ** 3 - k * x
    return Q(r'Giá trị của $\sqrt[3]{%s}$ tại $x=%s$ là' % (lin(k, c), N(x)), v, [-v, v * v, v + 1], r'$\sqrt[3]{%d}$.' % v ** 3)
@g('b10')
def _(r):
    n = r.choice([i for i in range(2, 400) if round(i ** (1 / 3)) ** 3 != i]); k = int(n ** (1 / 3) + 1e-9)
    return Q(r'Số nguyên lớn nhất không vượt quá $\sqrt[3]{%d}$ là' % n, k, [k + 1, k + 2, isqrt(n) if isqrt(n) != k else k + 3], r'$%d<%d<%d$.' % (k ** 3, n, (k + 1) ** 3))
@g('b10')
def _(r):
    a, k = r.randint(2, 6), r.randint(2, 5); return Q(r'Khối lập phương A có thể tích gấp $%d$ lần khối lập phương B. Cạnh của A gấp cạnh của B số lần là' % k ** 3, k, [k ** 3, k * k, 3 * k], r'$\sqrt[3]{%d}$.' % k ** 3)
@g('b10')
def _(r):
    a, b = r.randint(2, 6), r.randint(2, 6); return Q(r'Tính $\sqrt[3]{%d}\cdot\sqrt[3]{-%d}$, kết quả là' % (a ** 3, b ** 3), -a * b, [a * b, a - b, -a - b], r'$%d\cdot(-%d)$.' % (a, b))
@g('b10')
def _(r):
    a = r.randint(1, 9) ; v = a / 10; return Q(r'Giá trị của $\sqrt[3]{%s}$ là' % ('0{,}%03d' % a ** 3), v, [v * 10, rd(v / 10, 3), rd(v * 3, 2)], r'$%s^3=0{,}%03d$.' % (N(v), a ** 3))
