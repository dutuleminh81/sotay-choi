# Bài 11–21
from util import *
G = {}; g = reg(G)
def fr(a, b): return N(Fr(a, b)) if Fr(a, b).denominator == 1 else r'\dfrac{%d}{%d}' % (Fr(a, b).numerator, Fr(a, b).denominator)
SP = {('sin', 30): r'\dfrac12', ('cos', 60): r'\dfrac12', ('sin', 60): r'\dfrac{\sqrt3}2', ('cos', 30): r'\dfrac{\sqrt3}2', ('sin', 45): r'\dfrac{\sqrt2}2', ('cos', 45): r'\dfrac{\sqrt2}2', ('tan', 45): '1', ('cot', 45): '1', ('tan', 60): r'\sqrt3', ('cot', 30): r'\sqrt3', ('tan', 30): r'\dfrac{\sqrt3}3', ('cot', 60): r'\dfrac{\sqrt3}3'}
CO = {'sin': 'cos', 'cos': 'sin', 'tan': 'cot', 'cot': 'tan'}
# ---------- Bài 11 ----------
@g('b11')
def _(r):
    a, b, c = r.choice(PYT); a, b = r.sample([a, b], 2); f = r.choice(['sin', 'cos', 'tan', 'cot']); t = r.choice('BC'); d, k = (b, a) if t == 'B' else (a, b)   # AB=a, AC=b; đối B là AC
    v = {'sin': (d, c), 'cos': (k, c), 'tan': (d, k), 'cot': (k, d)}
    return A(r'Tam giác $ABC$ vuông tại $A$, $AB=%d$, $AC=%d$, $BC=%d$. Giá trị $\%s %s$ là' % (a, b, c, f, t), D(fr(*v[f])), [D(fr(*v[x])) for x in v if x != f], r'$\sin=\dfrac{\text{đối}}{\text{huyền}}$, $\cos=\dfrac{\text{kề}}{\text{huyền}}$, $\tan=\dfrac{\text{đối}}{\text{kề}}$.')
@g('b11')
def _(r):
    a, b, c = r.choice(PYT); f = r.choice(['sin', 'cos']); o = fr(b, c)
    return A(r'Cho góc nhọn $\alpha$ có $\%s\alpha=%s$. Khi đó $\%s\alpha$ bằng' % (f, fr(a, c), CO[f]), D(o), [D(fr(c - a, c)), D(fr(a, b)), D(fr(b, a))], r'$\sin^2\alpha+\cos^2\alpha=1$.')
@g('b11')
def _(r):
    (f, d), v = r.choice(sorted(SP.items())); return A(r'Giá trị của $\%s%d^\circ$ là' % (f, d), D(v), [D(x) for x in sorted(set(SP.values())) if x != v][:4], 'Bảng giá trị của các góc đặc biệt.')
@g('b11')
def _(r):
    f, d = r.choice(list(CO)), r.randint(10, 80)
    if d == 45: return None
    return A(r'$\%s%d^\circ$ bằng' % (f, d), r'$\%s%d^\circ$' % (CO[f], 90 - d), [r'$\%s%d^\circ$' % (f, 90 - d), r'$\%s%d^\circ$' % (CO[f], d), r'$-\%s%d^\circ$' % (CO[f], 90 - d)], r'Hai góc phụ nhau: $%d^\circ+%d^\circ=90^\circ$.' % (d, 90 - d))
@g('b11')
def _(r):
    f, d = r.choice(list(CO)), r.randint(10, 80); ok = r.random() < .5
    if d == 45: return None
    return S(r'$\%s%d^\circ=\%s%d^\circ$.' % (f, d, CO[f], 90 - d if ok else d), ok, 'Sin góc này bằng côsin góc phụ, tang góc này bằng côtang góc phụ.')
@g('b11')
def _(r):
    d = r.randint(5, 85); k = r.randint(2, 9); t = r.randint(0, 2)
    if d == 45: return None
    q = [r'%d(\sin^2%d^\circ+\cos^2%d^\circ)' % (k, d, d), r'%d\tan%d^\circ\cdot\cot%d^\circ' % (k, d, d), r'%d\cdot\dfrac{\sin%d^\circ}{\cos%d^\circ}' % (k, d, 90 - d)][t]
    return Q('Giá trị của $%s$ là' % q, k, [1, 2 * k, 0], ['$\\sin^2\\alpha+\\cos^2\\alpha=1$.', r'$\tan\alpha\cdot\cot\alpha=1$.', 'Hai góc phụ nhau.'][t])
@g('b11')
def _(r):
    a, b = r.randint(10, 80), r.randint(10, 80)
    if a == b: return None
    f = r.choice(['sin', 'cos', 'tan']); up = f != 'cos'; ok = r.random() < .5; s = '<' if ((a < b) == up) == ok else '>'
    return S(r'$\%s%d^\circ%s\%s%d^\circ$.' % (f, a, s, f, b), ok, r'Với góc nhọn, $\sin,\tan$ tăng còn $\cos$ giảm khi góc tăng.')
@g('b11')
def _(r):
    m = r.randint(2, 12) * 2; f, d = r.choice([('sin', 30), ('cos', 60)]); t = 'đối diện' if f == 'sin' else 'kề'
    return Q(r'Tam giác vuông có cạnh huyền $%d$ cm và một góc nhọn $%d^\circ$. Cạnh góc vuông %s góc đó dài (cm)' % (m, d, t), m // 2, [m, 2 * m, m // 2 + 1], r'$%d\cdot\%s%d^\circ$.' % (m, f, d))
@g('b11')
def _(r):
    f = r.choice(['sin', 'cos', 'tan']); d = r.randint(12, 78); v = round(getattr(math, f)(radians(d)), 2)
    if d in (30, 45, 60): return None
    h = getattr(math, CO[f] if f != 'tan' else 'sin')(radians(d))
    return Q(r'Dùng máy tính cầm tay, tính $\%s%d^\circ$ (làm tròn đến hàng phần trăm), kết quả là' % (f, d), v, [round(h, 2), round(v + .1, 2), round(abs(getattr(math, f)(d)), 2)], 'Nhớ đặt máy ở chế độ độ.')
@g('b11')
def _(r):
    p, q = r.randint(1, 9), r.randint(2, 9); f = r.choice(['tan', 'sin', 'cos'])
    if gcd(p, q) > 1 or (f != 'tan' and p >= q): return None
    v = round(math.degrees(getattr(math, 'a' + f)(p / q)))
    return Q(r'Góc nhọn $\alpha$ có $\%s\alpha=%s$. Số đo của $\alpha$ (làm tròn đến độ) là' % (f, fr(p, q)), v, [90 - v, v + 5, v - 4], 'Dùng phím $%s^{-1}$.' % ('\\' + f), DO)
@g('b11')
def _(r):
    a, b, c = r.choice(PYT); s = r.randint(0, 1)
    return A(r'Cho góc nhọn $\alpha$ có $\tan\alpha=%s$. Khi đó $\cot\alpha$ bằng' % fr(a, b), D(fr(b, a)), [D('-' + fr(a, b)), D(fr(a, c)), D(fr(b, c))], r'$\tan\alpha\cdot\cot\alpha=1$.')
@g('b11')
def _(r):
    ds = sorted(r.sample(range(8, 82), 2)); a, b = ds
    if a + b == 90: return None
    return Q(r'Giá trị của $\sin^2%d^\circ+\sin^2%d^\circ+\sin^2%d^\circ+\sin^2%d^\circ$ là' % (a, b, 90 - b, 90 - a), 2, [1, 4, 0], r'$\sin%d^\circ=\cos%d^\circ$; ghép thành hai cặp $\sin^2+\cos^2$.' % (90 - a, a))
# ---------- Bài 12 ----------
@g('b12')
def _(r):
    h, d = r.randint(4, 40), r.choice([25, 32, 35, 40, 48, 50, 55, 65, 70]); f = r.choice(['sin', 'cos']); v = rd(h * getattr(math, f)(radians(d)))
    return Q(r'Tam giác $ABC$ vuông tại $A$, $BC=%d$ cm, $\widehat B=%d^\circ$. Độ dài $%s$ (cm, làm tròn đến hàng phần mười) là' % (h, d, 'AC' if f == 'sin' else 'AB'), v, [rd(h * getattr(math, CO[f])(radians(d))), rd(h * tan(radians(d))), rd(v + 1)], r'$%d\cdot\%s%d^\circ$.' % (h, f, d))
@g('b12')
def _(r):
    s, d = r.randint(8, 60), r.choice([28, 33, 36, 42, 50, 54, 58, 62]); w = r.choice(['tòa nhà', 'cây', 'cột cờ', 'ngọn tháp', 'cột điện']); v = rd(s * tan(radians(d)))
    return Q(r'Bóng của một %s trên mặt đất dài $%d$ m khi tia nắng tạo với mặt đất góc $%d^\circ$. Chiều cao (m, làm tròn đến hàng phần mười) là' % (w, s, d), v, [rd(s / tan(radians(d))), rd(s * sin(radians(d))), rd(s * cos(radians(d)))], r'$%d\cdot\tan%d^\circ$.' % (s, d))
@g('b12')
def _(r):
    l, d = r.randint(3, 12), r.choice([60, 65, 68, 70, 75]); v = rd(l * sin(radians(d)))
    return Q(r'Thang dài $%d$ m dựa vào tường, tạo với mặt đất góc $%d^\circ$. Độ cao đầu thang chạm tường (m, làm tròn đến hàng phần mười) là' % (l, d), v, [rd(l * cos(radians(d))), rd(l * tan(radians(d))), rd(v + .8)], r'$%d\cdot\sin%d^\circ$.' % (l, d))
@g('b12')
def _(r):
    h, d = r.randint(20, 90), r.choice([15, 20, 25, 28, 30, 35, 40]); v = round(h / tan(radians(d)))
    return Q(r'Từ đỉnh hải đăng cao $%d$ m, người ta nhìn thấy một con tàu với góc hạ $%d^\circ$. Khoảng cách từ tàu đến chân hải đăng (làm tròn đến mét) là' % (h, d), v, [round(h * tan(radians(d))), round(h / sin(radians(d))), v + 9], r'$%d\cdot\cot%d^\circ$.' % (h, d))
@g('b12')
def _(r):
    a, b, c = r.choice(PYT); v = round(math.degrees(math.atan2(b, a)))
    return Q(r'Tam giác $ABC$ vuông tại $A$, $AB=%d$, $AC=%d$. Số đo góc $B$ (làm tròn đến độ) là' % (a, b), v, [90 - v, v + 4, v - 6], r'$\tan B=%s$.' % fr(b, a), DO)
@g('b12')
def _(r):
    h, d = r.randint(2, 20) * 10, r.choice([4, 5, 6, 8, 10, 12]); v = round(h * sin(radians(d)))
    return Q(r'Một con dốc dài $%d$ m, nghiêng $%d^\circ$ so với phương ngang. Độ cao của đỉnh dốc (làm tròn đến mét) là' % (h * 10 if h < 100 else h, d), round((h * 10 if h < 100 else h) * sin(radians(d))), [round((h * 10 if h < 100 else h) * cos(radians(d))), round((h * 10 if h < 100 else h) * sin(radians(d))) + 7, round((h * 10 if h < 100 else h) * sin(radians(d))) * 2], r'Độ cao = độ dài dốc nhân với $\sin%d^\circ$.' % d)
@g('b12')
def _(r):
    k = r.randint(2, 15); return Q(r'Tam giác $ABC$ vuông tại $A$, $AC=%d$ cm, $\widehat B=30^\circ$. Độ dài cạnh $BC$ (cm) là' % k, 2 * k, [k, 3 * k, k + 2], r'$BC=\dfrac{AC}{\sin30^\circ}$.')
@g('b12')
def _(r):
    k = r.randint(2, 15); t = r.choice([(r'\widehat B=60^\circ', 'AB', 'AC', 3), (r'\widehat B=30^\circ', 'AC', 'AB', 3)])
    return A(r'Tam giác $ABC$ vuông tại $A$, $%s=%d$ cm, $%s$. Độ dài $%s$ là' % (t[1], k, t[0], t[2]), r'$%s$ cm' % rt(k, 3), [r'$%d$ cm' % (2 * k), r'$%s$ cm' % rt(k, 2), r'$%s$ cm' % rt(k + 1, 3)], r'$%s=%s\cdot\tan60^\circ$.' % (t[2], t[1]))
@g('b12')
def _(r):
    p = r.choice([(r'AC=BC\cdot\sin B', 1), (r'AB=BC\cdot\cos B', 1), (r'AC=AB\cdot\tan B', 1), (r'AB=AC\cdot\cot B', 1), (r'AC=BC\cdot\cos B', 0), (r'AB=BC\cdot\sin B', 0), (r'AC=AB\cdot\cot B', 0), (r'AB=BC\cdot\sin C', 1), (r'AC=BC\cdot\cos C', 1), (r'AB=AC\cdot\tan C', 1), (r'AB=AC\cdot\tan B', 0), (r'BC=AC\cdot\sin B', 0)])
    return S(r'Tam giác $ABC$ vuông tại $A$ thì $%s$.' % p[0], bool(p[1]), 'Cạnh góc vuông = cạnh huyền × sin góc đối = cạnh huyền × côsin góc kề = cạnh góc vuông kia × tang góc đối.')
@g('b12')
def _(r):
    v, t, d = r.choice([200, 240, 300, 360, 420]), r.randint(1, 4), r.choice([20, 25, 30, 35]); s = v * 1000 / 60 * t; h = rd(s * sin(radians(d)) / 1000)
    return Q(r'Máy bay cất cánh theo đường thẳng tạo với mặt đất góc $%d^\circ$, tốc độ $%d$ km/h. Sau $%d$ phút máy bay ở độ cao (km, làm tròn đến hàng phần mười)' % (d, v, t), h, [rd(s * cos(radians(d)) / 1000), rd(s * tan(radians(d)) / 1000 + .3), rd(s / 1000)], r'Quãng đường $%s$ km, nhân với $\sin%d^\circ$.' % (N(rd(s / 1000, 2)), d))
@g('b12')
def _(r):
    e, d, s = r.choice([1.5, 1.6, 1.7]), r.choice([28, 32, 38, 42, 48, 52]), r.randint(10, 60); v = rd(e + s * tan(radians(d)))
    return Q(r'Người đứng cách chân tòa nhà $%d$ m, mắt cách mặt đất $%s$ m, nhìn đỉnh với góc nâng $%d^\circ$. Tòa nhà cao (m, làm tròn đến hàng phần mười)' % (s, N(e), d), v, [rd(s * tan(radians(d))), rd(e + s * sin(radians(d))), rd(e + s / tan(radians(d)))], r'$%s+%d\cdot\tan%d^\circ$.' % (N(e), s, d))
@g('b12')
def _(r):
    b, d = r.randint(4, 20) * 2, r.choice([40, 50, 65, 70, 55]); v = rd(b / 2 * tan(radians(d)))
    return Q(r'Tam giác cân có đáy $%d$ cm và góc ở đáy $%d^\circ$. Đường cao ứng với đáy (cm, làm tròn đến hàng phần mười) là' % (b, d), v, [rd(b * tan(radians(d))), rd(b / 2 * sin(radians(d))), rd(b / 2 / tan(radians(d)))], r'$%d\cdot\tan%d^\circ$.' % (b // 2, d))
# ---------- Bài 13 ----------
@g('b13')
def _(r):
    R, d = r.randint(3, 15), r.randint(1, 20); t = 'nằm trong' if d < R else 'nằm trên' if d == R else 'nằm ngoài'
    return A(r'Cho đường tròn $(O;%d\text{ cm})$ và $OM=%d$ cm. Điểm $M$' % (R, d), t + ' đường tròn', [x + ' đường tròn' for x in ('nằm trong', 'nằm trên', 'nằm ngoài') if x != t] + ['trùng với tâm $O$'], 'So sánh $OM=%d$ với $R=%d$.' % (d, R))
@g('b13')
def _(r):
    a, b, c = r.choice(PYT); x = r.random() < .5; w = 'nằm trên' if x else 'nằm trong'; R = c if x else c + r.randint(1, 4)
    return S(r'Trong mặt phẳng tọa độ, điểm $M(%s;%s)$ nằm trên đường tròn $(O;%d)$.' % (N(r.choice([a, -a])), N(r.choice([b, -b])), R), x, r'$OM=\sqrt{%d+%d}=%d$.' % (a * a, b * b, c))
@g('b13')
def _(r):
    a, b, c = r.choice(PYT); return Q(r'Hình chữ nhật $ABCD$ có $AB=%d$ cm, $BC=%d$ cm. Bốn đỉnh cùng thuộc một đường tròn có bán kính (cm)' % (a, b), c / 2, [c, (a + b) / 2, a], r'Đường chéo $AC=%d$ cm là đường kính.' % c)
@g('b13')
def _(r):
    R = r.randint(3, 40); t = r.random() < .5
    return Q(r'Đường tròn có %s $%d$ cm thì %s bằng (cm)' % (('bán kính', R, 'đường kính') if t else ('đường kính', 2 * R, 'bán kính')), 2 * R if t else R, [R if t else 2 * R, 4 * R if t else R + 2, 3 * R], r'$d=2R$.')
@g('b13')
def _(r):
    a, b = nz(r, -9, 9), nz(r, -9, 9); k = r.randint(0, 2); v = [(-a, -b), (a, -b), (-a, b)][k]; f = lambda t: '$(%s;%s)$' % (N(t[0]), N(t[1]))
    return A(r'Đường tròn tâm $O$ (gốc tọa độ) đi qua $A(%s;%s)$. Điểm đối xứng với $A$ qua %s cũng thuộc đường tròn, có tọa độ' % (N(a), N(b), ['tâm $O$', 'trục $Ox$', 'trục $Oy$'][k]), f(v), [f(t) for t in [(-a, -b), (a, -b), (-a, b), (b, a)] if t != v], 'Đường tròn có tâm đối xứng là tâm, trục đối xứng là mọi đường thẳng qua tâm.')
@g('b13')
def _(r):
    p = r.choice([('Đường tròn có vô số trục đối xứng', 1), ('Đường tròn có đúng một trục đối xứng', 0), ('Đường tròn có đúng một tâm đối xứng', 1), ('Đường tròn không có tâm đối xứng', 0), ('Mỗi đường kính nằm trên một trục đối xứng của đường tròn', 1), ('Đường tròn có đúng hai trục đối xứng vuông góc với nhau', 0), ('Hai điểm đối xứng nhau qua tâm là hai đầu của một đường kính', 1), ('Mọi đường thẳng đều là trục đối xứng của đường tròn', 0)])
    return S(p[0] + '.', bool(p[1]), 'Tâm là tâm đối xứng duy nhất; mọi đường thẳng qua tâm là trục đối xứng.')
@g('b13')
def _(r):
    a, b, c = r.choice(PYT); return Q(r'Tam giác $ABC$ vuông tại $A$ có $AB=%d$, $AC=%d$. $O$ là trung điểm của $BC$. Bán kính đường tròn tâm $O$ đi qua $A$ là' % (a, b), c / 2, [c, a, b], r'$OA=\dfrac{BC}2=\dfrac{%d}2$.' % c)
@g('b13')
def _(r):
    R = r.randint(2, 12); k = r.randint(2, 5); return Q(r'Đường tròn $(O;%d\text{ cm})$, đường kính $AB$. Điểm $M$ thuộc tia $OA$ với $OM=%d$ cm. Độ dài $MB$ (cm) là' % (R, R + k), 2 * R + k, [k, R + k, 2 * R], r'$MB=MO+OB$.')
@g('b13')
def _(r):
    R = r.randint(2, 12); k = r.randint(1, 6); d = R + k
    return Q(r'Điểm $M$ nằm ngoài $(O;%d)$, $OM=%d$. Khoảng cách ngắn nhất từ $M$ đến một điểm của đường tròn là' % (R, d), k, [d + R, d, R], r'$OM-R$.')
@g('b13')
def _(r):
    R = r.randint(4, 12); k = r.randint(1, R - 1); return Q(r'Điểm $M$ nằm trong $(O;%d)$, $OM=%d$. Khoảng cách lớn nhất từ $M$ đến một điểm của đường tròn là' % (R, k), R + k, [R - k, 2 * R, R], r'$R+OM$.')
@g('b13')
def _(r):
    a = r.randint(2, 12); return A(r'Hình vuông cạnh $%d$ cm có bốn đỉnh thuộc một đường tròn. Bán kính đường tròn đó là' % (2 * a), r'$%s$ cm' % rt(a, 2), [r'$%s$ cm' % rt(2 * a, 2), r'$%d$ cm' % a, r'$%d$ cm' % (2 * a)], 'Bằng nửa đường chéo.')
@g('b13')
def _(r):
    x0, y0 = r.randint(-5, 5), r.randint(-5, 5); a, b, c = r.choice(PYT[:4])
    return Q(r'Đường tròn tâm $I(%s;%s)$ đi qua $A(%s;%s)$ có bán kính' % (N(x0), N(y0), N(x0 + a), N(y0 + b)), c, [a + b, a, b], r'$IA=\sqrt{%d^2+%d^2}$.' % (a, b))
# ---------- Bài 14 ----------
@g('b14')
def _(r):
    d = r.randint(20, 175); return Q(r'Cho $\widehat{AOB}=%d^\circ$ là góc ở tâm của $(O)$. Số đo cung lớn $AB$ là' % d, 360 - d, [d, 180 - d if d != 180 else 10, 360 - 2 * d if d < 170 else 90], r'$360^\circ-%d^\circ$.' % d, DO)
@g('b14')
def _(r):
    d = r.randint(190, 340); return Q(r'Cung lớn $AB$ có số đo $%d^\circ$. Góc ở tâm $AOB$ chắn cung nhỏ có số đo' % d, 360 - d, [d, (360 - d) / 2, d - 180], r'$360^\circ-%d^\circ$.' % d, DO)
@g('b14')
def _(r):
    a, b, c = r.choice(PYT); return Q(r'Đường tròn $(O;%d\text{ cm})$ có dây $AB$ cách tâm $%d$ cm. Độ dài $AB$ (cm) là' % (c, a), 2 * b, [b, 2 * a, c + a], r'$AB=2\sqrt{%d^2-%d^2}$.' % (c, a))
@g('b14')
def _(r):
    a, b, c = r.choice(PYT); return Q(r'Đường tròn $(O;%d\text{ cm})$ có dây $AB=%d$ cm. Khoảng cách từ $O$ đến $AB$ (cm) là' % (c, 2 * b), a, [b, c - b, c], r'$\sqrt{%d^2-%d^2}$.' % (c, b))
@g('b14')
def _(r):
    R = r.randint(3, 15); t = r.choice([(60, D(str(R)), ''), (90, D(rt(R, 2)), r'\sqrt2'), (120, D(rt(R, 3)), r'\sqrt3'), (180, D(str(2 * R)), '2')]); al = [D(str(R)), D(rt(R, 2)), D(rt(R, 3)), D(str(2 * R))]
    return A(r'Đường tròn bán kính $%d$, dây $AB$ chắn góc ở tâm $%d^\circ$. Độ dài $AB$ là' % (R, t[0]), t[1], [x for x in al if x != t[1]], r'$AB=R%s$.' % t[2])
@g('b14')
def _(r):
    R = r.randint(4, 20); l = r.randint(R, 3 * R)
    if l == 2 * R: return None
    return S(r'Đường tròn bán kính $%d$ cm có một dây dài $%d$ cm.' % (R, l), l < 2 * R, r'Đường kính $%d$ cm là dây lớn nhất.' % (2 * R))
@g('b14')
def _(r):
    n = r.choice([3, 4, 5, 6, 8, 9, 10, 12]); return Q(r'Chia một đường tròn thành $%d$ cung bằng nhau. Số đo mỗi cung là' % n, 360 // n, [180 // n if 180 % n == 0 else 100, 360 // n + 10, 360 // n * 2 if n > 3 else 90], r'$360^\circ:%d$.' % n, DO)
@g('b14')
def _(r):
    h, m = r.randint(1, 5), 0; return Q(r'Lúc $%d$ giờ đúng, kim giờ và kim phút tạo thành góc ở tâm có số đo' % h, 30 * h, [15 * h, 30 * h + 30, 360 - 30 * h], r'Mỗi khoảng giờ ứng với $30^\circ$.', DO)
@g('b14')
def _(r):
    m = r.choice([5, 10, 15, 20, 25, 12, 8, 18]); return Q(r'Trong $%d$ phút, đầu kim phút vạch nên cung có số đo' % m, 6 * m, [m, 12 * m if 12 * m <= 360 else 3 * m, 6 * m + 6], r'Mỗi phút ứng với $6^\circ$.', DO)
@g('b14')
def _(r):
    a, b = r.randint(20, 80), r.randint(20, 80); return Q(r'Điểm $C$ nằm trên cung nhỏ $AB$, sđ$\overset{\frown}{AC}=%d^\circ$, sđ$\overset{\frown}{CB}=%d^\circ$. Góc ở tâm $AOB$ bằng' % (a, b), a + b, [abs(a - b), 360 - a - b, (a + b) / 2], 'Cộng số đo hai cung.', DO)
@g('b14')
def _(r):
    p = r.choice([('Đường kính là dây lớn nhất của đường tròn', 1), ('Đường kính vuông góc với một dây thì đi qua trung điểm của dây đó', 1), ('Đường kính đi qua trung điểm của một dây thì luôn vuông góc với dây đó', 0), ('Hai cung có số đo bằng nhau thì luôn bằng nhau, dù ở hai đường tròn khác nhau', 0), (r'Nửa đường tròn có số đo $180^\circ$', 1), ('Số đo cung nhỏ bằng nửa số đo góc ở tâm chắn cung đó', 0), ('Số đo cung nhỏ bằng số đo góc ở tâm chắn cung đó', 1), ('Trong một đường tròn, hai dây bằng nhau thì cách đều tâm', 1)])
    return S(p[0] + '.', bool(p[1]), 'Xem lại quan hệ giữa góc ở tâm, cung, dây và đường kính.')
@g('b14')
def _(r):
    d = r.randint(10, 80); return Q(r'Dây $AB$ của $(O)$ thỏa mãn $\widehat{OAB}=%d^\circ$. Số đo cung nhỏ $AB$ là' % d, 180 - 2 * d, [2 * d, 180 - d, 90 - d], r'Tam giác $OAB$ cân tại $O$.', DO)
# ---------- Bài 15 ----------
@g('b15')
def _(r):
    R, n = r.choice([6, 9, 12, 15, 18, 24, 30, 36]), r.choice([30, 40, 45, 60, 72, 90, 120, 150]); v = Fr(R * n, 180); S_ = Fr(R * R * n, 360)
    return A(r'Độ dài cung $%d^\circ$ của đường tròn bán kính $%d$ cm là' % (n, R), '$%s$ cm' % term(v, r'\pi', True), ['$%s$ cm' % term(x, r'\pi', True) for x in (2 * v, v / 2, S_ if S_ != v else 3 * v)], r'$l=\dfrac{%d}{180}\pi\cdot%d$.' % (n, R))
@g('b15')
def _(r):
    R, n = r.choice([3, 6, 9, 12, 15, 18]), r.choice([30, 40, 60, 90, 120, 150, 45]); v = Fr(R * R * n, 360)
    return A(r'Diện tích hình quạt tròn bán kính $%d$ cm, ứng với cung $%d^\circ$ là' % (R, n), '$%s$ cm²' % term(v, r'\pi', True), ['$%s$ cm²' % term(x, r'\pi', True) for x in (2 * v, v / 2, v + 1)], r'$S=\dfrac{%d}{360}\pi\cdot%d^2$.' % (n, R))
@g('b15')
def _(r):
    a = r.randint(1, 10); b = a + r.randint(1, 6); v = b * b - a * a
    return A(r'Diện tích hình vành khuyên giới hạn bởi hai đường tròn cùng tâm bán kính $%d$ cm và $%d$ cm là' % (b, a), r'$%s$ cm²' % term(v, r'\pi', True), [r'$%s$ cm²' % term(x, r'\pi', True) for x in ((b - a) ** 2 if (b - a) ** 2 != v else v + 2, a * a + b * b, 2 * (b - a) if 2 * (b - a) != v else v + 3)], r'$\pi(%d^2-%d^2)$.' % (b, a))
@g('b15')
def _(r):
    R = r.randint(2, 30); v = rd(2 * 3.14 * R, 2); return Q(r'Lấy $\pi\approx3{,}14$. Độ dài đường tròn bán kính $%d$ cm (cm) là' % R, v, [rd(3.14 * R, 2), rd(3.14 * R * R, 2), rd(4 * 3.14 * R, 2)], r'$C=2\pi R$.')
@g('b15')
def _(r):
    R = r.randint(2, 20); v = rd(3.14 * R * R, 2); return Q(r'Lấy $\pi\approx3{,}14$. Diện tích hình tròn bán kính $%d$ m (m²) là' % R, v, [rd(2 * 3.14 * R, 2), rd(2 * v, 2), rd(3.14 * R, 2)], r'$S=\pi R^2$.')
@g('b15')
def _(r):
    R, n = r.choice([6, 9, 12, 18, 20, 30]), r.choice([20, 30, 36, 40, 60, 72, 90, 100, 120]); l = Fr(R * n, 180)
    return Q(r'Cung của đường tròn bán kính $%d$ cm có độ dài $%s$ cm. Số đo của cung là' % (R, term(l, r'\pi', True)), n, [n // 2, 2 * n, n + 10], r'$n=\dfrac{180l}{\pi R}$.', DO)
@g('b15')
def _(r):
    d, k = r.choice([50, 60, 65, 70]), r.choice([100, 200, 300, 400, 500]); v = round(3.14 * d * k / 100)
    return Q(r'Bánh xe đạp có đường kính $%d$ cm. Lấy $\pi\approx3{,}14$. Bánh xe lăn $%d$ vòng thì đi được (làm tròn đến mét)' % (d, k), v, [2 * v, v // 2, v + 50], r'Mỗi vòng dài $\pi\cdot%d$ cm.' % d)
@g('b15')
def _(r):
    R, m = r.randint(5, 20), r.choice([10, 15, 20, 30, 45, 40]); v = Fr(R * m, 30)
    return A(r'Kim phút của đồng hồ dài $%d$ cm. Trong $%d$ phút, đầu kim vạch nên cung dài' % (R, m), '$%s$ cm' % term(v, r'\pi', True), ['$%s$ cm' % term(x, r'\pi', True) for x in (2 * v, v / 2, v + 1)], r'Cung $%d^\circ$.' % (6 * m))
@g('b15')
def _(r):
    R, n = r.randint(8, 25), r.choice([100, 110, 120, 130, 140, 150]); a = r.randint(3, R - 4); v = round(n * pi * (R * R - a * a) / 360)
    return Q(r'Phần giấy của một chiếc quạt là phần giữa hai hình quạt tròn cùng tâm, bán kính $%d$ cm và $%d$ cm, góc $%d^\circ$. Diện tích phần giấy (làm tròn đến cm²) là' % (R, a, n), v, [round(n * pi * R * R / 360), round(n * pi * (R - a) ** 2 / 360), v + 25], r'$\dfrac{%d}{360}\pi(%d^2-%d^2)$.' % (n, R, a))
@g('b15')
def _(r):
    R, k = r.randint(2, 9), r.randint(2, 5); t = r.random() < .5
    return Q(r'Bán kính đường tròn tăng gấp $%d$ lần thì %s tăng gấp số lần là' % (k, 'diện tích hình tròn' if t else 'độ dài đường tròn'), k * k if t else k, [k if t else k * k, 2 * k, k + 1], 'Độ dài tỉ lệ với $R$, diện tích tỉ lệ với $R^2$.')
@g('b15')
def _(r):
    R = r.randint(2, 12); ok = r.random() < .5; return S(r'Hình quạt tròn bán kính $%d$ cm, cung dài $%s$ cm có diện tích $%s$ cm².' % (R, term(2, r'\pi', True), term(R if ok else 2 * R, r'\pi', True)), ok, r'$S=\dfrac{lR}2=\dfrac{2\pi\cdot%d}2$.' % R)
@g('b15')
def _(r):
    R, n = r.randint(2, 15), r.choice([10, 20, 30, 36, 45, 60, 72, 90, 120, 180]); ok = r.random() < .5; k = 360 // n
    return S(r'Hình quạt tròn ứng với cung $%d^\circ$ có diện tích bằng $\dfrac1{%d}$ diện tích hình tròn bán kính $%d$ cm.' % (n, k if ok else 2 * k, R), ok, r'$\dfrac{%d}{360}=\dfrac1{%d}$.' % (n, k))
@g('b15')
def _(r):
    n = r.choice([4, 5, 6, 8, 10, 12]); R = r.randint(10, 20); v = rd(pi * R * R / n); return Q(r'Bánh pizza hình tròn bán kính $%d$ cm cắt thành $%d$ miếng bằng nhau. Diện tích một miếng (cm², làm tròn đến hàng phần mười) là' % (R, n), v, [rd(2 * v), rd(2 * pi * R / n), rd(v + 5)], r'$\dfrac{\pi\cdot%d^2}{%d}$.' % (R, n))
# ---------- Bài 16 ----------
@g('b16')
def _(r):
    R, d = r.randint(3, 15), r.randint(1, 20); al = ['cắt nhau tại hai điểm', 'tiếp xúc nhau', 'không giao nhau']; x = al[0] if d < R else al[1] if d == R else al[2]
    return A(r'Đường tròn $(O;%d\text{ cm})$, khoảng cách từ $O$ đến đường thẳng $a$ là $%d$ cm. Đường thẳng $a$ và đường tròn' % (R, d), x, [q for q in al if q != x] + ['có ba điểm chung'], r'So sánh $d=%d$ và $R=%d$.' % (d, R))
@g('b16')
def _(r):
    R, d = r.randint(3, 15), r.randint(1, 20); n = 2 if d < R else 1 if d == R else 0
    return Q(r'Đường tròn bán kính $%d$ cm, đường thẳng $a$ cách tâm $%d$ cm. Số điểm chung là' % (R, d), n, [x for x in (0, 1, 2, 3) if x != n], r'$d%sR$.' % ('<' if n == 2 else '=' if n else '>'))
@g('b16')
def _(r):
    a, b, c = r.choice(PYT); return Q(r'Từ $M$ nằm ngoài $(O;%d\text{ cm})$ kẻ tiếp tuyến $MA$ ($A$ là tiếp điểm), $OM=%d$ cm. Độ dài $MA$ (cm) là' % (a, c), b, [c - a, c + a, c], r'$MA=\sqrt{%d^2-%d^2}$.' % (c, a))
@g('b16')
def _(r):
    a, b, c = r.choice(PYT); return Q(r'$MA$ là tiếp tuyến của $(O;%d\text{ cm})$ tại $A$, $MA=%d$ cm. Độ dài $OM$ (cm) là' % (a, b), c, [a + b, b, c + 2], r'$OM=\sqrt{%d^2+%d^2}$.' % (a, b))
@g('b16')
def _(r):
    d = r.randint(20, 140); k = r.randint(0, 1); return Q(r'$MA,MB$ là hai tiếp tuyến của $(O)$ ($A,B$ là tiếp điểm), $\widehat{%s}=%d^\circ$. Số đo $\widehat{%s}$ là' % (('AMB', d, 'AOB') if k else ('AOB', d, 'AMB')), 180 - d, [d, 90 - d / 2, 360 - d], r'Tứ giác $MAOB$ có hai góc vuông tại $A,B$.', DO)
@g('b16')
def _(r):
    d = r.randint(10, 70) * 2; return Q(r'$MA,MB$ là hai tiếp tuyến của $(O)$ ($A,B$ là tiếp điểm), $\widehat{AMB}=%d^\circ$. Số đo $\widehat{AMO}$ là' % d, d // 2, [d, 90 - d // 2, 180 - d], r'$MO$ là phân giác của góc $AMB$.', DO)
@g('b16')
def _(r):
    d = r.randint(10, 80) ; return Q(r'$MA,MB$ là hai tiếp tuyến của $(O)$ ($A,B$ là tiếp điểm), $\widehat{MAB}=%d^\circ$. Số đo $\widehat{AMB}$ là' % d, 180 - 2 * d, [2 * d, 180 - d, 90 - d], r'$MA=MB$ nên tam giác $MAB$ cân tại $M$.', DO)
@g('b16')
def _(r):
    p, q, s = r.randint(2, 9), r.randint(2, 9), r.randint(2, 9); return Q(r'Đường tròn tiếp xúc với ba cạnh $AB,BC,CA$ của tam giác $ABC$ tại $M,N,P$. Biết $AM=%d$, $BN=%d$, $CP=%d$. Chu vi tam giác là' % (p, q, s), 2 * (p + q + s), [p + q + s, 3 * (p + q + s), 2 * (p + q + s) + 2], r'Hai tiếp tuyến cắt nhau: $AM=AP$, $BM=BN$, $CN=CP$.')
@g('b16')
def _(r):
    k = r.randint(2, 15); return A(r'Từ $M$ kẻ hai tiếp tuyến $MA,MB$ đến $(O;%d\text{ cm})$ với $\widehat{AMB}=60^\circ$. Độ dài $MA$ là' % k, '$%s$ cm' % rt(k, 3), ['$%d$ cm' % (2 * k), '$%d$ cm' % k, '$%s$ cm' % rt(k, 2)], r'$MA=OA\cdot\cot30^\circ$.')
@g('b16')
def _(r):
    p = r.choice([('Tiếp tuyến vuông góc với bán kính đi qua tiếp điểm', 1), ('Đường thẳng vuông góc với một bán kính luôn là tiếp tuyến', 0), ('Đường thẳng vuông góc với bán kính tại đầu mút nằm trên đường tròn là tiếp tuyến', 1), ('Qua một điểm nằm trong đường tròn vẽ được hai tiếp tuyến', 0), ('Qua một điểm nằm ngoài đường tròn vẽ được đúng hai tiếp tuyến', 1), ('Hai tiếp tuyến cắt nhau tại $M$ thì $M$ cách đều hai tiếp điểm', 1), ('Đường thẳng có thể cắt đường tròn tại ba điểm', 0), ('Tiếp tuyến có đúng một điểm chung với đường tròn', 1)])
    return S(p[0] + '.', bool(p[1]), 'Xem dấu hiệu nhận biết và tính chất của tiếp tuyến.')
@g('b16')
def _(r):
    a, b = nz(r, -8, 8), nz(r, -8, 8); R = r.choice([abs(a), abs(b)]); ox = r.random() < .5; d = abs(b) if ox else abs(a)
    return S(r'Đường tròn tâm $I(%s;%s)$ bán kính $%d$ tiếp xúc với trục $%s$.' % (N(a), N(b), R, 'Ox' if ox else 'Oy'), d == R, r'Khoảng cách từ $I$ đến trục $%s$ là $%d$.' % ('Ox' if ox else 'Oy', d))
@g('b16')
def _(r):
    a, b, c = r.choice(PYT); return Q(r'Đường thẳng $a$ cắt $(O;%d\text{ cm})$ tại $A,B$ với $AB=%d$ cm. Khoảng cách từ $O$ đến $a$ (cm) là' % (c, 2 * a), b, [a, c, c - a], r'$\sqrt{%d^2-%d^2}$.' % (c, a))
# ---------- Bài 17 ----------
VT = ['cắt nhau', 'tiếp xúc ngoài', 'tiếp xúc trong', 'ở ngoài nhau', 'đựng nhau']
def vt(R, s, d): return VT[1] if d == R + s else VT[2] if d == R - s else VT[3] if d > R + s else VT[4] if d < R - s else VT[0]
@g('b17')
def _(r):
    s = r.randint(1, 7); R = s + r.randint(1, 6); d = r.choice([R + s, R - s, R, R + s + r.randint(1, 5), max(0, R - s - 1), R + s - 1]); x = vt(R, s, d)
    return A(r'Hai đường tròn $(O;%d)$ và $(O^\prime;%d)$ có $OO^\prime=%d$. Hai đường tròn' % (R, s, d), x, [q for q in VT if q != x], r'$R+r=%d$, $R-r=%d$.' % (R + s, R - s))
@g('b17')
def _(r):
    s = r.randint(1, 7); R = s + r.randint(1, 6); d = r.choice([R + s, R - s, R, R + s + 2, R + s - 1]); x = vt(R, s, d); n = {VT[0]: 2, VT[1]: 1, VT[2]: 1}.get(x, 0)
    return Q(r'Số điểm chung của $(O;%d)$ và $(O^\prime;%d)$ khi $OO^\prime=%d$ là' % (R, s, d), n, [q for q in (0, 1, 2, 3) if q != n], 'Hai đường tròn %s.' % x)
@g('b17')
def _(r):
    s = r.randint(1, 12); R = s + r.randint(1, 9); k = r.randint(0, 1)
    return Q(r'Hai đường tròn bán kính $%d$ cm và $%d$ cm tiếp xúc %s. Khoảng cách hai tâm (cm) là' % (R, s, 'trong' if k else 'ngoài'), R - s if k else R + s, [R + s if k else R - s, R, 2 * R], '$OO^\\prime=R%sr$.' % ('-' if k else '+'))
@g('b17')
def _(r):
    s = r.randint(2, 7); R = s + r.randint(1, 6); d = r.randint(1, R + s + 4); x = vt(R, s, d); y = x if r.random() < .5 else r.choice([q for q in VT if q != x])
    return S(r'Hai đường tròn $(O;%d)$ và $(O^\prime;%d)$ với $OO^\prime=%d$ %s.' % (R, s, d, y), x == y, r'$R+r=%d$, $R-r=%d$, $OO^\prime=%d$.' % (R + s, R - s, d))
@g('b17')
def _(r):
    (a, h, c), (b, k, e) = r.choice([((9, 12, 15), (5, 12, 13)), ((16, 12, 20), (9, 12, 15)), ((6, 8, 10), (15, 8, 17)), ((15, 20, 25), (21, 20, 29)), ((16, 12, 20), (5, 12, 13)), ((10, 24, 26), (7, 24, 25)), ((18, 24, 30), (10, 24, 26))]); w = r.random() < .5
    if w: return Q(r'Hai đường tròn bán kính $%d$ và $%d$ cắt nhau tại $A,B$, dây chung $AB=%d$, hai tâm nằm khác phía đối với $AB$. Khoảng cách hai tâm là' % (c, e, 2 * h), a + b, [abs(a - b), c + e, c], r'$\sqrt{%d^2-%d^2}+\sqrt{%d^2-%d^2}$.' % (c, h, e, h))
    return Q(r'Hai đường tròn bán kính $%d$ và $%d$ cắt nhau tại $A,B$; $OO^\prime$ cắt $AB$ tại $H$ với $OH=%d$ ($O$ là tâm đường tròn bán kính $%d$). Độ dài $AB$ là' % (c, e, a, c), 2 * h, [h, a + b, 2 * a], r'$AH=\sqrt{%d^2-%d^2}$, $AB=2AH$.' % (c, a))
@g('b17')
def _(r):
    s = r.randint(2, 8); R = s + r.randint(1, 6); lo, hi = R - s, R + s
    return A(r'Hai đường tròn bán kính $%d$ và $%d$ cắt nhau khi khoảng cách $d$ giữa hai tâm thỏa mãn' % (R, s), '$%d<d<%d$' % (lo, hi), ['$d<%d$' % hi, '$d>%d$' % lo, r'$%d\le d\le%d$' % (lo, hi)], r'$R-r<d<R+r$.')
@g('b17')
def _(r):
    s = r.randint(1, 10); d = s + r.randint(2, 12); return Q(r'Hai đường tròn tiếp xúc ngoài, khoảng cách hai tâm $%d$ cm, một bán kính bằng $%d$ cm. Bán kính còn lại (cm) là' % (d, s), d - s, [d + s, d, d - s + 1], r'$R=%d-%d$.' % (d, s))
@g('b17')
def _(r):
    a, b, c = r.sample(range(2, 12), 3); return Q(r'Ba đường tròn bán kính $%d,%d,%d$ đôi một tiếp xúc ngoài. Chu vi tam giác có ba đỉnh là ba tâm bằng' % (a, b, c), 2 * (a + b + c), [a + b + c, 2 * (a + b + c) - 2, 3 * (a + b + c)], 'Mỗi cạnh bằng tổng hai bán kính.')
@g('b17')
def _(r):
    p = r.choice([('Đường nối tâm là trục đối xứng của hình gồm hai đường tròn', 1), ('Hai đường tròn cắt nhau thì đường nối tâm là đường trung trực của dây chung', 1), ('Hai đường tròn tiếp xúc nhau thì tiếp điểm nằm trên đường nối tâm', 1), ('Hai đường tròn phân biệt có thể có ba điểm chung', 0), ('Hai đường tròn đồng tâm, bán kính khác nhau thì không có điểm chung', 1), ('Hai đường tròn cắt nhau thì đường nối tâm song song với dây chung', 0), ('Hai đường tròn không có điểm chung thì chắc chắn ở ngoài nhau', 0), ('Hai đường tròn tiếp xúc trong có đúng hai điểm chung', 0)])
    return S(p[0] + '.', bool(p[1]), 'Xem tính chất đường nối tâm và các vị trí tương đối.')
@g('b17')
def _(r):
    x1, y1 = r.randint(-4, 3), r.randint(-4, 3); a, b, c = r.choice(PYT[:3]); s = r.randint(1, c - 1); k = r.randint(0, 2); R = [c - s, c - s + 1, c - s - 1][k]
    if R < 1 or abs(R - s) >= c: return None
    x = [VT[1], VT[0], VT[3]][k]
    return A(r'Cho $I(%s;%s)$, $K(%s;%s)$. Hai đường tròn $(I;%d)$ và $(K;%d)$' % (N(x1), N(y1), N(x1 + a), N(y1 + b), s, R), x, [q for q in VT if q != x], r'$IK=\sqrt{%d^2+%d^2}=%d$; tổng hai bán kính là $%d$.' % (a, b, c, s + R))
@g('b17')
def _(r):
    R, s = r.randint(10, 40), r.randint(5, 30)
    if R <= s: return None
    d = R + s + r.randint(5, 40); return Q(r'Hai bánh răng hình tròn bán kính $%d$ cm và $%d$ cm có tâm cách nhau $%d$ cm. Khoảng hở ngắn nhất giữa hai bánh (cm) là' % (R, s, d), d - R - s, [d - R, d - s, d - R + s], r'$OO^\prime-R-r$.')
@g('b17')
def _(r):
    s = r.randint(2, 8); R = s + r.randint(1, 8); return Q(r'Cho $(O;%d)$ và $(O^\prime;r)$ tiếp xúc trong với $OO^\prime=%d$, $r<%d$. Giá trị của $r$ là' % (R, R - s, R), s, [2 * R - s, R - s if R != 2 * s else R + 1, R + s], r'$r=%d-%d$.' % (R, R - s))
# ---------- Bài 18 ----------
@g('b18')
def _(r):
    a, x = r.choice([1, 2, 3, 4, 5, -1, -2, -3, -4]), nz(r, -6, 6); f = term(a, 'x^2', True); return Q(r'Cho hàm số $y=%s$. Giá trị của $y$ khi $x=%s$ là' % (f, N(x)), a * x * x, [-a * x * x, 2 * a * x, a * x], r'$y=%s\cdot%s^2$.' % (N(a), N(x, True)))
@g('b18')
def _(r):
    a, x = r.choice([1, 2, 3, 4, 5, -1, -2, -3, Fr(1, 2), Fr(-1, 2), Fr(1, 4), Fr(1, 3)]), nz(r, -6, 6); y = a * x * x; w = a if a != 2 else 3
    return Q(r'Đồ thị hàm số $y=ax^2$ đi qua điểm $(%s;%s)$. Hệ số $a$ bằng' % (N(x), N(y)), float(a) if isinstance(a, Fr) and a.denominator in (2, 4) else a, [-float(a), float(a) + 1, float(a) * 2], r'$a=\dfrac{%s}{%d}$.' % (N(y), x * x)) if a != Fr(1, 3) else None
@g('b18')
def _(r):
    a = nz(r, -7, 7); return A(r'Đồ thị hàm số $y=%s$ là parabol' % term(a, 'x^2', True), 'nằm phía %s trục hoành, đỉnh $O$' % ('trên' if a > 0 else 'dưới'), ['nằm phía %s trục hoành, đỉnh $O$' % ('dưới' if a > 0 else 'trên'), 'nhận trục hoành làm trục đối xứng', 'không đi qua gốc tọa độ'], r'$a%s0$.' % ('>' if a > 0 else '<'))
@g('b18')
def _(r):
    a, x, k = nz(r, -4, 4), nz(r, -5, 5), r.random() < .5; y = a * x * x + (0 if k else r.choice([1, -1, 2]))
    return S(r'Điểm $M(%s;%s)$ thuộc đồ thị hàm số $y=%s$.' % (N(x), N(y), term(a, 'x^2', True)), k, r'Khi $x=%s$ thì $y=%s$.' % (N(x), N(a * x * x)))
@g('b18')
def _(r):
    a, x = nz(r, -4, 4), r.randint(1, 6); return Q(r'Parabol $y=%s$ đi qua $A(%d;%s)$. Điểm $B$ đối xứng với $A$ qua trục tung có hoành độ' % (term(a, 'x^2', True), x, N(a * x * x)), -x, [x, a * x * x, 0], 'Trục $Oy$ là trục đối xứng.')
@g('b18')
def _(r):
    t = r.randint(1, 9); return Q(r'Quãng đường rơi tự do (m) sau $t$ giây là $s=5t^2$. Sau $%d$ giây vật rơi được (m)' % t, 5 * t * t, [25 * t * t if t > 1 else 10, 5 * t, 10 * t if t != 2 else 24], r'$5\cdot%d^2$.' % t)
@g('b18')
def _(r):
    t = r.randint(2, 9); return Q(r'Một vật rơi từ độ cao $%d$ m, quãng đường rơi $s=5t^2$ (m), $t$ tính bằng giây. Vật chạm đất sau số giây là' % (5 * t * t), t, [t * t, 2 * t, t + 1], r'$t^2=%d$, $t>0$.' % (t * t))
@g('b18')
def _(r):
    w, h = r.randint(2, 12) * 2, r.randint(2, 12); v = Fr(-h, (w // 2) ** 2); return A(r'Cổng hình parabol $y=ax^2$ (đỉnh $O$ ở trên cùng) cao $%d$ m, hai chân cách nhau $%d$ m. Hệ số $a$ là' % (h, w), D(N(v) if v.denominator == 1 else '-' + fr(-v.numerator, v.denominator)), [D(fr(-v.numerator, v.denominator)), D('-' + fr(h, w * w)), D('-' + fr(h, w // 2) if w // 2 != (w // 2) ** 2 else '-' + fr(h + 1, 3))], r'Chân cổng là $(%d;-%d)$.' % (w // 2, h))
@g('b18')
def _(r):
    a, m = r.randint(1, 5), r.randint(1, 6); y = a * m * m; return Q(r'Có bao nhiêu điểm thuộc đồ thị $y=%s$ có tung độ bằng $%s$?' % (term(a, 'x^2', True), N(y * r.choice([1]))), 2, [0, 1, 3], r'$x^2=%d$ có hai nghiệm $x=\pm%d$.' % (m * m, m))
@g('b18')
def _(r):
    a, b = r.sample([i for i in range(-7, 8) if i], 2); s = r.choice([(r'Hàm số $y=%s$ có giá trị %s bằng $0$ khi $x=0$' % (term(a, 'x^2', True), 'nhỏ nhất' if b > 0 else 'lớn nhất'), (a > 0) == (b > 0)), (r'Đồ thị của $y=%s$ và $y=%s$ đối xứng nhau qua trục $Ox$' % (term(a, 'x^2', True), term(-a, 'x^2', True)), True), (r'Đồ thị $y=%s$ nằm phía trên trục hoành' % term(a, 'x^2', True), a > 0)])
    return S(s[0] + '.', s[1], r'Dựa vào dấu của $a=%s$.' % N(a))
@g('b18')
def _(r):
    a = r.randint(2, 12); k = r.randint(2, 4); return Q(r'Diện tích hình vuông cạnh $x$ là $y=x^2$. Khi cạnh tăng gấp $%d$ lần từ $%d$ cm thì diện tích tăng gấp số lần là' % (k, a), k * k, [k, 2 * k if k > 2 else 5, k ** 3], r'$(%dx)^2=%dx^2$.' % (k, k * k))
@g('b18')
def _(r):
    a, x1, x2 = r.randint(1, 4), r.randint(-6, 6), r.randint(-6, 6)
    if abs(x1) == abs(x2): return None
    b = r.choice([a, -a]); y = b * x1 * x1 < b * x2 * x2; return S(r'Trên đồ thị $y=%s$, tung độ tại $x=%s$ nhỏ hơn tung độ tại $x=%s$.' % (term(b, 'x^2', True), N(x1), N(x2)), y, r'Hai tung độ là $%s$ và $%s$.' % (N(b * x1 * x1), N(b * x2 * x2)))
# ---------- Bài 19 ----------
def rts(r, m=9): 
    while True:
        a, b = nz(r, -m, m), nz(r, -m, m)
        if a != b: return a, b
@g('b19')
def _(r):
    a, b, c = nz(r, -5, 5), nz(r, -9, 9), nz(r, -9, 9); d = b * b - 4 * a * c; return Q(r'Biệt thức $\Delta$ của phương trình $%s=0$ bằng' % poly([a, b, c]), d, [b * b + 4 * a * c, b * b - a * c, b - 4 * a * c], r'$\Delta=%s^2-4\cdot%s\cdot%s$.' % (N(b, True), N(a, True), N(c, True)))
@g('b19')
def _(r):
    x, y = rts(r); a = r.choice([1, 1, 2, 3]); v = r.random() < .5; return Q(r'Nghiệm %s của phương trình $%s=0$ là' % ('lớn' if v else 'nhỏ', poly([a, -a * (x + y), a * x * y])), max(x, y) if v else min(x, y), [min(x, y) if v else max(x, y), -x, -y], r'$x_1=%s$, $x_2=%s$.' % (N(x), N(y)))
@g('b19')
def _(r):
    a, b, c = nz(r, -4, 4), r.randint(-8, 8), nz(r, -8, 8); d = b * b - 4 * a * c; al = ['có hai nghiệm phân biệt', 'có nghiệm kép', 'vô nghiệm']; x = al[0] if d > 0 else al[1] if d == 0 else al[2]
    return A(r'Phương trình $%s=0$' % poly([a, b, c]), x, [q for q in al if q != x] + ['có vô số nghiệm'], r'$\Delta=%s$.' % N(d))
@g('b19')
def _(r):
    a, b, c = nz(r, -4, 4), nz(r, -8, 8), nz(r, -8, 8); d = b * b - 4 * a * c; k = r.random() < .5; return S(r'Phương trình $%s=0$ %s.' % (poly([a, b, c]), 'có hai nghiệm phân biệt' if k else 'vô nghiệm'), d > 0 if k else d < 0, r'$\Delta=%s$.' % N(d))
@g('b19')
def _(r):
    k = nz(r, -10, 10); return Q(r'Phương trình $%s=0$ có nghiệm kép $x$ bằng' % poly([1, -2 * k, k * k]), k, [-k, k * k if abs(k) > 1 else 5, 2 * k], r'$(x%s)^2=0$.' % pm(-k))
@g('b19')
def _(r):
    k = r.randint(1, 10); return Q(r'Phương trình $x^2%sx+m=0$ có nghiệm kép khi $m$ bằng' % pm(r.choice([2, -2]) * k), k * k, [-k * k, 4 * k * k, 2 * k if k != 2 else 3], r'$\Delta^\prime=%d-m=0$.' % (k * k))
@g('b19')
def _(r):
    b = r.randint(1, 9) * 2; v = b * b / 4; o = r.choice([0, 1]); return A(r'Phương trình $x^2-%dx+m=0$ %s khi' % (b, ['có hai nghiệm phân biệt', 'vô nghiệm'][o]), '$m%s%d$' % ('<>'[o], v), ['$m%s%d$' % ('><'[o], v), '$m=%d$' % v, '$m%s-%d$' % ('<>'[o], v)], r'$\Delta^\prime=%d-m$.' % v)
@g('b19')
def _(r):
    a, x = r.randint(1, 5), r.randint(1, 9); return Q(r'Nghiệm dương của phương trình $%s=0$ là' % poly([a, 0, -a * x * x]), x, [-x, x * x if x > 1 else 4, a * x if a > 1 else x + 2], r'$x^2=%d$.' % (x * x))
@g('b19')
def _(r):
    b, c = r.randint(1, 9), r.randint(-9, 9); a = r.randint(1, 3); d = b * b - a * c; return Q(r'Biệt thức thu gọn $\Delta^\prime$ của phương trình $%s=0$ bằng' % poly([a, 2 * b, c]), d, [4 * d, 4 * b * b - a * c, b * b + a * c], r'$b^\prime=%d$, $\Delta^\prime=b^{\prime2}-ac$.' % b)
@g('b19')
def _(r):
    p, q = r.choice([2, 3, 5, 6, 7]), r.randint(1, 6); s = r.choice([1, -1]) * q; f = lambda a, b: r'$x=%s\pm\sqrt{%d}$' % (N(a), b)
    return A(r'Phương trình $%s=0$ có nghiệm' % poly([1, -2 * s, s * s - p]), f(s, p), [f(-s, p), f(2 * s, p), f(s, 4 * p)], r'$\Delta^\prime=%d$.' % p)
@g('b19')
def _(r):
    w, k, x = r.randint(4, 25), r.randint(2, 9), 0; return Q(r'Mảnh đất hình chữ nhật có chiều dài hơn chiều rộng $%d$ m, diện tích $%d$ m². Chiều rộng (m) là' % (k, w * (w + k)), w, [w + k, w + 1, 2 * w], r'$x(x+%d)=%d$.' % (k, w * (w + k)))
@g('b19')
def _(r):
    t = r.randint(1, 6); s = r.randint(1, 5); v = 5 * (t + s); h = 5 * t * s
    if t > s: t, s = s, t
    if t == s: return None
    return Q(r'Một vật ném lên có độ cao $h=%dt-5t^2$ (m), $t$ tính bằng giây. Lần đầu vật đạt độ cao $%d$ m là sau số giây' % (v, h), t, [s, s - t if s != 2 * t else s + 1, t + s], r'$5t^2-%dt+%d=0$ có nghiệm $%d$ và $%d$.' % (v, h, t, s))
@g('b19')
def _(r):
    t = r.choice([('x^2-%dx=0', 1), ('%dx^2-7=0', 1), ('0x^2+%dx-1=0', 0), ('x^3-%dx^2+1=0', 0), (r'x^2+\dfrac{%d}x=0', 0), ('5-%dx^2=0', 1), ('%dx+4=0', 0), (r'%dx^2+\sqrt x-1=0', 0)]); return S('$' + t[0] % r.randint(2, 9) + '$ là phương trình bậc hai một ẩn $x$.', bool(t[1]), r'Dạng $ax^2+bx+c=0$ với $a\ne0$.')
# ---------- Bài 20 ----------
@g('b20')
def _(r):
    x, y = rts(r); a = r.choice([1, 1, 2, 3]); s = r.random() < .5; return Q(r'%s hai nghiệm của phương trình $%s=0$ là' % ('Tổng' if s else 'Tích', poly([a, -a * (x + y), a * x * y])), x + y if s else x * y, [-(x + y), x * y] if s else [-x * y, x + y], r'$x_1+x_2=-\dfrac ba$; $x_1x_2=\dfrac ca$.')
@g('b20')
def _(r):
    x, y = rts(r, 7); s, p = x + y, x * y; return Q(r'Gọi $x_1,x_2$ là nghiệm của $%s=0$. Giá trị của $x_1^2+x_2^2$ là' % poly([1, -s, p]), s * s - 2 * p, [s * s, s * s + 2 * p, s * s - p], r'$S^2-2P=%s^2-2\cdot%s$.' % (N(s, True), N(p, True)))
@g('b20')
def _(r):
    b, c = r.randint(3, 12) * r.choice([1, -1]), nz(r, -6, 6)
    if b * b - 4 * c <= 0: return None
    v = Fr(-b, c); return A(r'Gọi $x_1,x_2$ là nghiệm của $%s=0$. Giá trị của $\dfrac1{x_1}+\dfrac1{x_2}$ là' % poly([1, b, c]), D(N(v)), [D(N(-v)), D(N(1 / v)), D(N(-1 / v))], r'$\dfrac{x_1+x_2}{x_1x_2}=\dfrac{%s}{%s}$.' % (N(-b), N(c)))
@g('b20')
def _(r):
    x, y = r.randint(2, 20), r.randint(2, 20)
    if x <= y: return None
    v = r.random() < .5; return Q(r'Hai số có tổng $%d$ và tích $%d$. Số %s là' % (x + y, x * y, 'lớn' if v else 'bé'), x if v else y, [y if v else x, (x if v else y) + 1, (x if v else y) + 2], r'$t^2-%dt+%d=0$.' % (x + y, x * y))
@g('b20')
def _(r):
    a, c = nz(r, -5, 5), nz(r, -9, 9); k = r.random() < .5
    if a == c or a == -c: return None
    b = -(a + c) if k else a + c; v = Fr(c, a) if k else Fr(-c, a)
    return A(r'Phương trình $%s=0$ có nghiệm $x_1=%s$. Nghiệm còn lại là' % (poly([a, b, c]), '1' if k else '-1'), D(N(v)), [D(N(-v)), D(N(1 / v)), D(N(-1 / v))], r'$a%sb+c=0$ nên $x_2=%s\dfrac ca$.' % (('+', '') if k else ('-', '-')))
@g('b20')
def _(r):
    x, y = rts(r); f = lambda s, p: '$%s=0$' % poly([1, s, p]); return A(r'Phương trình bậc hai nhận $%s$ và $%s$ làm nghiệm là' % (N(x), N(y)), f(-(x + y), x * y), [f(x + y, x * y), f(-(x + y), -x * y), f(x + y, -x * y)] if x + y else [f(1, x * y), f(0, -x * y), f(-1, x * y)], r'$S=%s$, $P=%s$.' % (N(x + y), N(x * y)))
@g('b20')
def _(r):
    x, y = rts(r); s = r.randint(0, 1); m = -(x + y); return Q(r'Phương trình $x^2+mx%s=0$ có một nghiệm $x_1=%s$. Nghiệm còn lại là' % (pm(x * y), N(x)), y, [-y, x * y, m if m != y else y + 1], r'$x_1x_2=%s$.' % N(x * y))
@g('b20')
def _(r):
    a, c, b = nz(r, -5, 5), nz(r, -9, 9), nz(r, -9, 9); k = a * c < 0
    if not k and r.random() < .5: return None
    return S(r'Phương trình $%s=0$ có hai nghiệm trái dấu.' % poly([a, b, c]), k, r'$ac=%s$; hai nghiệm trái dấu khi $ac<0$.' % N(a * c))
@g('b20')
def _(r):
    x, y = rts(r, 6); s, p = x + y, x * y; return Q(r'Gọi $x_1,x_2$ là nghiệm của $%s=0$. Giá trị của $(x_1-x_2)^2$ là' % poly([1, -s, p]), s * s - 4 * p, [s * s + 4 * p, s * s - 2 * p, abs(x - y) if abs(x - y) > 1 else 5], r'$S^2-4P$.')
@g('b20')
def _(r):
    x, y = rts(r, 6); s, p = x + y, x * y; k = r.randint(1, 4); return Q(r'Gọi $x_1,x_2$ là nghiệm của $%s=0$. Giá trị của $(x_1+%d)(x_2+%d)$ là' % (poly([1, -s, p]), k, k), p + k * s + k * k, [p + k * k, p - k * s + k * k, p + k * s], r'$P+%sS+%d$.' % (k if k > 1 else '', k * k))
@g('b20')
def _(r):
    w, h = r.randint(3, 30), r.randint(2, 25)
    if w <= h: return None
    return Q(r'Mảnh vườn hình chữ nhật có chu vi $%d$ m, diện tích $%d$ m². Chiều dài (m) là' % (2 * (w + h), w * h), w, [h, w + h, w + 1], r'Hai kích thước là nghiệm của $t^2-%dt+%d=0$.' % (w + h, w * h))
@g('b20')
def _(r):
    x, y = rts(r, 8); ok = r.random() < .5; s, p = x + y, x * y; return S(r'Phương trình $%s=0$ có tổng hai nghiệm bằng $%s$.' % (poly([1, -s, p]), N(s if ok else -s if s else 1)), ok, r'$x_1+x_2=-\dfrac ba=%s$.' % N(s))
@g('b20')
def _(r):
    b, c = r.randint(1, 5), r.randint(5, 9); 
    if b * b >= 4 * c: return None
    return S(r'Vì $\dfrac ca=%d$ nên phương trình $%s=0$ có tích hai nghiệm bằng $%d$.' % (c, poly([1, r.choice([b, -b]), c]), c), False, r'$\Delta=%d<0$: phương trình vô nghiệm, không dùng được định lí Viète.' % (b * b - 4 * c))
# ---------- Bài 21 ----------
@g('b21')
def _(r):
    n = r.randint(4, 30); k = r.randint(1, 5); return Q(r'Tích của hai số tự nhiên hơn kém nhau $%d$ đơn vị là $%d$. Số bé là' % (k, n * (n + k)), n, [n + k, n + 1 if k > 1 else n + 2, n - 1], r'$x^2+%sx-%d=0$.' % (k if k > 1 else '', n * (n + k)))
@g('b21')
def _(r):
    s, v, d = r.choice([(120, 40, 10), (120, 50, 10), (150, 50, 25), (180, 45, 15), (60, 12, 3), (100, 40, 10), (240, 40, 20), (90, 30, 15), (30, 12, 3), (300, 50, 10), (150, 25, 5), (240, 60, 20), (36, 9, 3), (200, 40, 10), (360, 60, 12), (84, 12, 2), (210, 60, 10), (150, 30, 20)]); t = Fr(s, v) - Fr(s, v + d)
    w = '%d phút' % (t * 60) if t < 1 or t.denominator != 1 else '%d giờ' % t
    if (t * 60).denominator != 1: return None
    return Q(r'Một người dự định đi quãng đường $%d$ km với tốc độ không đổi. Nếu tăng tốc độ thêm $%d$ km/h thì đến sớm hơn %s. Tốc độ dự định (km/h) là' % (s, d, w), v, [v + d, v - d // 2 - 1, v + 2 * d], r'$\dfrac{%d}x-\dfrac{%d}{x+%d}=%s$.' % (s, s, d, fr(t.numerator, t.denominator)))
@g('b21')
def _(r):
    v, u = r.randint(8, 25), r.randint(2, 5); L_ = r.choice([20, 24, 30, 36, 40, 48, 60, 80]); t = Fr(L_, v + u) + Fr(L_, v - u)
    if t.denominator not in (1, 2, 4) or v < 3 * u: return None
    return Q(r'Ca nô xuôi dòng $%d$ km rồi ngược dòng $%d$ km hết tổng cộng $%s$ giờ, dòng nước chảy $%d$ km/h. Tốc độ riêng của ca nô (km/h) là' % (L_, L_, N(t), u), v, [v + u, v - u, v + 1], r'$\dfrac{%d}{x+%d}+\dfrac{%d}{x-%d}=%s$.' % (L_, u, L_, u, N(t)))
@g('b21')
def _(r):
    p, x = r.choice([2, 5, 10, 20, 50, 100, 200]), r.choice([4, 5, 6, 8, 10, 20]); v = p * (1 + x / 100) ** 2
    if round(v, 3) != round(v, 6): return None
    return Q(r'Bác An gửi $%d$ triệu đồng, sau hai năm (lãi nhập gốc, lãi suất năm không đổi) nhận $%s$ triệu đồng. Lãi suất mỗi năm (%%) là' % (p, N(round(v, 4))), x, [2 * x, x + 1, x / 2], r'$%d(1+x)^2=%s$.' % (p, N(round(v, 4))), PC)
@g('b21')
def _(r):
    n, x = r.choice([200, 400, 500, 1000, 2000, 10000]), r.choice([5, 10, 15, 20, 25, 30]); v = n * (100 + x) ** 2 / 10000
    if v % 1: return None
    return Q(r'Sản lượng của một xưởng tăng từ $%d$ lên $%d$ sản phẩm sau hai năm, tỉ lệ tăng mỗi năm như nhau. Tỉ lệ tăng mỗi năm (%%) là' % (n, v), x, [2 * x, x + 5, x - 2], r'$%d(1+x)^2=%d$.' % (n, v), PC)
@g('b21')
def _(r):
    a, b, c = r.choice(PYT)
    if b - a < 1: return None
    return Q(r'Tam giác vuông có cạnh huyền $%d$ cm, hai cạnh góc vuông hơn kém nhau $%d$ cm. Cạnh góc vuông %s (cm) là' % (c, b - a, 'nhỏ'), a, [b, c - a, a + 1], r'$x^2+(x+%d)^2=%d$.' % (b - a, c * c))
@g('b21')
def _(r):
    n = r.randint(6, 30); return Q(r'Trong một giải đấu, hai đội bất kì gặp nhau đúng một trận, có tất cả $%d$ trận. Số đội là' % (n * (n - 1) // 2), n, [n - 1, n + 1, n + 3], r'$\dfrac{x(x-1)}2=%d$.' % (n * (n - 1) // 2))
@g('b21')
def _(r):
    n = r.randint(5, 20); k = r.randint(1, 5); m = n * (n + k); return Q(r'Phòng họp có $%d$ ghế xếp thành các dãy, số ghế mỗi dãy nhiều hơn số dãy $%d$. Số dãy là' % (m, k), n, [n + k, n + 1 if k > 1 else n + 2, n - 1], r'$x(x+%d)=%d$.' % (k, m))
@g('b21')
def _(r):
    w, h, x = r.randint(8, 20), r.randint(6, 18), r.randint(1, 3)
    if w <= h: return None
    return Q(r'Vườn hình chữ nhật $%d$ m × $%d$ m, làm lối đi rộng $x$ m sát bên trong theo bốn cạnh, phần còn lại rộng $%d$ m². Giá trị của $x$ là' % (w, h, (w - 2 * x) * (h - 2 * x)), x, [2 * x, x + 1, x + .5], r'$(%d-2x)(%d-2x)=%d$.' % (w, h, (w - 2 * x) * (h - 2 * x)))
@g('b21')
def _(r):
    c, d = r.choice([(6, 5), (10, 15), (12, 6), (15, 10), (20, 5), (20, 9), (6, 3), (12, 24), (30, 10), (4, 12), (12, 10)]); T = Fr(1) / (Fr(1, c) + Fr(1, c + d))
    if T.denominator != 1: return None
    return Q(r'Hai đội cùng làm xong công việc trong $%d$ ngày. Làm một mình, đội I nhanh hơn đội II $%d$ ngày. Đội I làm một mình cần số ngày là' % (T, d), c, [c + d, c + 1, c - 1], r'$\dfrac1x+\dfrac1{x+%d}=\dfrac1{%d}$.' % (d, T))
@g('b21')
def _(r):
    a, h, k = r.randint(10, 40), r.randint(2, 6), 0; b = a - 2 * h
    if b < 3: return None
    return Q(r'Tấm tôn hình vuông, cắt bỏ ở bốn góc bốn hình vuông cạnh $%d$ dm rồi gập thành hộp không nắp có thể tích $%d$ dm³. Cạnh tấm tôn (dm) là' % (h, h * b * b), a, [b, a - h, a + h], r'$%d(x-%d)^2=%d$.' % (h, 2 * h, h * b * b))
@g('b21')
def _(r):
    n, m = r.randint(5, 25), 0; ok = r.random() < .5; v = n * n + (n + 1) ** 2; return S(r'Tổng các bình phương của hai số tự nhiên liên tiếp bằng $%d$ thì số bé là $%d$.' % (v, n if ok else n + 1), ok, r'$x^2+(x+1)^2=%d$ có nghiệm nguyên dương $x=%d$.' % (v, n))
@g('b21')
def _(r):
    s, d = r.choice([60, 90, 120, 150, 180, 240]), r.choice([5, 10, 15, 20]); ok = r.random() < .5
    return S(r'Xe thứ hai nhanh hơn xe thứ nhất $%d$ km/h và đi hết $%d$ km sớm hơn $1$ giờ. Gọi tốc độ xe thứ nhất là $x$ km/h, ta có $%s=1$.' % (d, s, (r'\dfrac{%d}x-\dfrac{%d}{x+%d}' if ok else r'\dfrac{%d}{x+%d}-\dfrac{%d}x') % ((s, s, d) if ok else (s, d, s))), ok, 'Xe đi chậm mất nhiều thời gian hơn.')
