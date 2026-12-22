from core import *
import math
G = {}
def sq(n): return int(math.isqrt(n)) ** 2 == n
TRIPLES = [(3, 4, 5), (5, 12, 13), (8, 15, 17), (7, 24, 25), (6, 8, 10), (9, 12, 15), (12, 16, 20), (20, 21, 29), (9, 40, 41), (15, 20, 25)]

# ---------- Bài 10. Tứ giác ----------
def b10_d(r):
    a, b, c = r.randint(50, 130), r.randint(50, 130), r.randint(50, 130); d = 360 - a - b - c
    if not 30 <= d <= 170: return None
    return dict(q=r'Tứ giác $ABCD$ có $\hat A=%d^\circ$, $\hat B=%d^\circ$, $\hat C=%d^\circ$. Số đo $\hat D$ là' % (a, b, c), num=d, unit=r'^\circ', wrong=[180 - (a + b + c) % 180 if (180 - (a + b + c) % 180) != d else d + 10, d + 20, 360 - d], e=r'$360^\circ-(%d^\circ+%d^\circ+%d^\circ)$.' % (a, b, c))
def b10_ratio(r):
    ks = sorted(r.sample(range(1, 8), 4)); s = sum(ks)
    if 360 % s: return None
    u = 360 // s; i = r.randrange(4)
    return dict(q=r'Bốn góc của một tứ giác tỉ lệ với $%d:%d:%d:%d$. Góc thứ %s bằng' % (*ks, ['nhất', 'hai', 'ba', 'tư'][i]), num=ks[i] * u, unit=r'^\circ', wrong=[ks[i] * 180 // s if ks[i] * 180 // s != ks[i] * u else ks[i] * u + 5, u, ks[i] * u + 10], e=r'Tổng $%d$ phần $=360^\circ$, mỗi phần $%d^\circ$.' % (s, u))
def b10_ext(r):
    e1, b, c = r.randint(60, 120), r.randint(60, 120), r.randint(60, 120); a = 180 - e1; d = 360 - a - b - c
    if not 30 <= d <= 170: return None
    return dict(q=r'Tứ giác $ABCD$ có góc ngoài tại $A$ bằng $%d^\circ$, $\hat B=%d^\circ$, $\hat C=%d^\circ$. Số đo $\hat D$ là' % (e1, b, c), num=d, unit=r'^\circ', wrong=[360 - e1 - b - c if 360 - e1 - b - c != d else d + 15, d - 10, d + 30], e=r'$\hat A=%d^\circ$.' % a)
def b10_eq(r):
    a = r.randint(40, 140); b = (360 - 2 * a) // 2
    return dict(q=r'Tứ giác $ABCD$ có $\hat A=\hat C=%d^\circ$, $\hat B=\hat D$. Số đo $\hat B$ là' % a, num=b, unit=r'^\circ', wrong=[a, 180 - a + 10, b // 2], e=r'$2\hat B=360^\circ-%d^\circ$.' % (2 * a))
def b10_stmt(r):
    k = r.choice([4, 3, 2, 1]); ok = k <= 3
    words = {4: 'bốn', 3: 'ba', 2: 'hai', 1: 'một'}
    return dict(stmt='Một tứ giác lồi có thể có %s góc tù.' % words[k], truth=ok, e=r'Nếu có bốn góc tù thì tổng lớn hơn $360^\circ$; ba góc tù vẫn có thể (ví dụ $100^\circ,100^\circ,100^\circ,60^\circ$).')
def b10_stmt2(r):
    k = r.choice([3, 4]); ok = k == 4
    return dict(stmt='Một tứ giác lồi có thể có %s góc nhọn.' % ('bốn' if k == 4 else 'ba'), truth=not ok, e=r'Bốn góc nhọn thì tổng nhỏ hơn $360^\circ$; ba góc nhọn vẫn có thể.')
G['b10'] = [b10_d, b10_ratio, b10_ext, b10_eq, b10_stmt, b10_stmt2]
FIX = {}
FIX['b10'] = [dict(t='mc', q='Một tứ giác có bao nhiêu đường chéo?', c=['$1$', '$2$', '$3$', '$4$'], a=1, e='$AC$ và $BD$.'),
              dict(t='mc', q=r'Trong tứ giác $ABCD$, cạnh đối của cạnh $AB$ là', c=['$BC$', '$CD$', '$DA$', '$AC$'], a=1, e='Không có đỉnh chung.'),
              dict(t='mc', q=r'Tổng các góc của một tứ giác lồi bằng', c=[r'$180^\circ$', r'$270^\circ$', r'$360^\circ$', r'$540^\circ$'], a=2, e='Chia thành hai tam giác.')]

# ---------- Bài 11. Hình thang cân ----------
def b11_ang(r):
    d = r.randint(35, 85)
    return dict(q=r'Hình thang cân $ABCD$ ($AB\parallel CD$) có $\hat D=%d^\circ$. Số đo $\hat A$ là' % d, num=180 - d, unit=r'^\circ', wrong=[d, 90 - d if 90 - d > 0 else d + 5, 360 - 2 * d], e=r'$\hat A+\hat D=180^\circ$.')
def b11_ang2(r):
    d = r.randint(35, 85)
    return dict(q=r'Hình thang cân $ABCD$ ($AB\parallel CD$) có $\hat D=%d^\circ$. Số đo $\hat C$ là' % d, num=d, unit=r'^\circ', wrong=[180 - d, 90 - d if 90 - d != d else d + 10, 2 * d], e='Hai góc kề một đáy bằng nhau.')
def b11_h(r):
    a, b, c = r.choice(TRIPLES); k = r.randint(1, 3); small = r.randint(2, 10)
    big = small + 2 * a * k
    return dict(q=r'Hình thang cân có hai đáy $%d$ cm và $%d$ cm, cạnh bên $%d$ cm. Chiều cao là' % (small, big, c * k), num=b * k, unit=r'\text{ cm}', wrong=[c * k - a * k, (big - small), b * k + a * k], e=r'Hình chiếu cạnh bên $=(%d-%d):2=%d$; $h=\sqrt{%d^2-%d^2}$.' % (big, small, a * k, c * k, a * k))
def b11_leg(r):
    a, b, c = r.choice(TRIPLES); small = r.randint(2, 10); big = small + 2 * a
    return dict(q=r'Hình thang cân có hai đáy $%d$ và $%d$, chiều cao $%d$. Cạnh bên dài' % (small, big, b), num=c, wrong=[a + b, c + 1, big - small], e=r'$\sqrt{%d^2+%d^2}$.' % (a, b))
def b11_ratio(r):
    k = r.choice([2, 3, 4, 5, 8, 9]); d = 180 / (k + 1)
    if d != int(d): return None
    return dict(q=r'Hình thang $ABCD$ ($AB\parallel CD$) có $\hat A=%d\hat D$. Số đo $\hat D$ là' % k, num=int(d), unit=r'^\circ', wrong=[int(d) * k, 180 // k, 90 // (k + 1) if 90 // (k + 1) != d else int(d) + 5], e=r'$\hat A+\hat D=180^\circ$ ⇒ $%d\hat D=180^\circ$.' % (k + 1))
def b11_stmt(r):
    pool = [('Hình thang có hai cạnh bên bằng nhau là hình thang cân.', False), ('Hình thang có hai đường chéo bằng nhau là hình thang cân.', True),
            ('Trong hình thang cân, hai cạnh bên bằng nhau.', True), ('Trong hình thang cân, hai đường chéo vuông góc với nhau.', False),
            ('Hình thang cân có hai góc kề một đáy bằng nhau.', True), ('Hai góc kề một cạnh bên của hình thang thì bằng nhau.', False),
            ('Hình thang vuông là hình thang có một góc vuông.', True), ('Hình thang cân luôn có một trục đối xứng.', True)]
    s, t = r.choice(pool); return dict(stmt=s, truth=t, e='Xem lại định nghĩa, tính chất và dấu hiệu nhận biết hình thang cân.')
G['b11'] = [b11_ang, b11_ang2, b11_h, b11_leg, b11_ratio, b11_stmt]

# ---------- Bài 12. Hình bình hành ----------
def b12_ang(r):
    a = r.randint(40, 140)
    if a == 90: return None
    which = r.choice(['B', 'C', 'D'])
    v = a if which == 'C' else 180 - a
    return dict(q=r'Hình bình hành $ABCD$ có $\hat A=%d^\circ$. Số đo $\hat %s$ là' % (a, which), num=v, unit=r'^\circ', wrong=[180 - v, 360 - v if 360 - v != v else v + 10, 90 + v % 50], e='Góc đối bằng nhau; hai góc kề một cạnh bù nhau.')
def b12_per(r):
    a, b = r.randint(2, 15), r.randint(2, 15)
    return dict(q=r'Hình bình hành có hai cạnh kề $%d$ cm và $%d$ cm. Chu vi là' % (a, b), num=2 * (a + b), unit=r'\text{ cm}', wrong=[a + b, a * b, 4 * a], e=r'$2(%d+%d)$.' % (a, b))
def b12_diag(r):
    d = r.randint(3, 30) / (2 if r.random() < .3 else 1)
    return dict(q=r'Hình bình hành $ABCD$, $O$ là giao điểm hai đường chéo, $OA=%s$ cm. Độ dài $AC$ là' % N(d), num=2 * d, unit=r'\text{ cm}', wrong=[d, d / 2, 4 * d], e='$O$ là trung điểm $AC$.')
def b12_diff(r):
    a = r.randint(55, 125); b = 180 - a
    if a <= b: return None
    return dict(q=r'Hình bình hành $ABCD$ có $\hat A-\hat B=%d^\circ$. Số đo $\hat C$ là' % (a - b), num=a, unit=r'^\circ', wrong=[b, a - b, 180 - (a - b)], e=r'$\hat A+\hat B=180^\circ$; $\hat C=\hat A$.')
def b12_per2(r):
    a, d = r.randint(5, 20), r.randint(1, 4)
    if a - d <= 0: return None
    return dict(q=r'Hình bình hành có chu vi $%d$ cm, một cạnh dài hơn cạnh kia $%d$ cm. Cạnh lớn dài' % (2 * (2 * a - d), d), num=a, unit=r'\text{ cm}', wrong=[a - d, 2 * a, a + d], e=r'Nửa chu vi $%d$.' % (2 * a - d))
def b12_stmt(r):
    pool = [('Tứ giác có các cạnh đối bằng nhau là hình bình hành.', True), ('Tứ giác có hai cạnh đối song song là hình bình hành.', False),
            ('Tứ giác có hai đường chéo cắt nhau tại trung điểm mỗi đường là hình bình hành.', True), ('Hai đường chéo của hình bình hành luôn bằng nhau.', False),
            ('Tứ giác có hai cạnh đối song song và bằng nhau là hình bình hành.', True), ('Tứ giác có các góc đối bằng nhau là hình bình hành.', True),
            ('Hình bình hành có hai góc kề một cạnh bằng nhau.', False), ('Giao điểm hai đường chéo là tâm đối xứng của hình bình hành.', True),
            ('Tứ giác có hai cạnh đối song song và hai cạnh đối kia bằng nhau là hình bình hành.', False)]
    s, t = r.choice(pool); return dict(stmt=s, truth=t, e='Xem 5 dấu hiệu nhận biết hình bình hành.')
G['b12'] = [b12_ang, b12_per, b12_diag, b12_diff, b12_per2, b12_stmt]

# ---------- Bài 13. Hình chữ nhật ----------
def b13_diag(r):
    a, b, c = r.choice(TRIPLES); k = r.randint(1, 3)
    return dict(q=r'Hình chữ nhật có hai cạnh $%d$ cm và $%d$ cm. Đường chéo dài' % (a * k, b * k), num=c * k, unit=r'\text{ cm}', wrong=[(a + b) * k, c * k + 1, (b - a) * k + c], e=r'$\sqrt{%d^2+%d^2}$.' % (a * k, b * k))
def b13_med(r):
    c = r.randint(5, 40)
    return dict(q=r'Tam giác vuông có cạnh huyền $%d$ cm. Đường trung tuyến ứng với cạnh huyền dài' % c, num=c / 2, unit=r'\text{ cm}', wrong=[c, c / 3, 2 * c], e='Bằng nửa cạnh huyền.')
def b13_area(r):
    a, b, c = r.choice(TRIPLES); k = r.randint(1, 2)
    return dict(q=r'Hình chữ nhật có đường chéo $%d$ cm và một cạnh $%d$ cm. Diện tích là' % (c * k, a * k), num=a * b * k * k, unit=r'\text{ cm}^2', wrong=[a * c * k * k, (a + b) * 2 * k, a * b * k * k // 2], e=r'Cạnh kia $=%d$.' % (b * k))
def b13_O(r):
    d = r.randint(2, 20)
    return dict(q=r'Hình chữ nhật $ABCD$, $O$ là giao hai đường chéo, $OA=%d$ cm. Độ dài $BD$ là' % d, num=2 * d, unit=r'\text{ cm}', wrong=[d, d * 3, d / 2], e=r'$BD=AC=2OA$.')
def b13_pa(r):
    a, b, c = r.choice(TRIPLES)
    return dict(q=r'Hình chữ nhật có chu vi $%d$ cm, đường chéo $%d$ cm. Diện tích là' % (2 * (a + b), c), num=a * b, unit=r'\text{ cm}^2', wrong=[(a + b) ** 2, c * c, a * b * 2], e=r'$a+b=%d$, $a^2+b^2=%d$ ⇒ $ab=%d$.' % (a + b, c * c, a * b))
def b13_stmt(r):
    pool = [('Hình bình hành có một góc vuông là hình chữ nhật.', True), ('Tứ giác có hai đường chéo bằng nhau là hình chữ nhật.', False),
            ('Hình bình hành có hai đường chéo bằng nhau là hình chữ nhật.', True), ('Hình thang cân có một góc vuông là hình chữ nhật.', True),
            ('Tứ giác có ba góc vuông là hình chữ nhật.', True), ('Hình chữ nhật có hai đường chéo vuông góc.', False),
            ('Trong tam giác vuông, trung tuyến ứng với cạnh huyền bằng cạnh huyền.', False), ('Tam giác có một trung tuyến bằng nửa cạnh tương ứng là tam giác vuông.', True)]
    s, t = r.choice(pool); return dict(stmt=s, truth=t, e='Xem dấu hiệu nhận biết hình chữ nhật.')
G['b13'] = [b13_diag, b13_med, b13_area, b13_O, b13_pa, b13_stmt]

# ---------- Bài 14. Hình thoi, hình vuông ----------
def b14_side(r):
    a, b, c = r.choice(TRIPLES)
    return dict(q=r'Hình thoi có hai đường chéo $%d$ cm và $%d$ cm. Cạnh hình thoi dài' % (2 * a, 2 * b), num=c, unit=r'\text{ cm}', wrong=[2 * c, a + b, c + 1], e=r'$\sqrt{%d^2+%d^2}$.' % (a, b))
def b14_area(r):
    d1, d2 = r.randint(2, 20), r.randint(2, 20)
    return dict(q=r'Hình thoi có hai đường chéo $%d$ cm và $%d$ cm. Diện tích là' % (d1, d2), num=d1 * d2 / 2, unit=r'\text{ cm}^2', wrong=[d1 * d2, d1 + d2, 2 * (d1 + d2)], e=r'$S=\dfrac{d_1d_2}{2}$.')
def b14_other(r):
    a, b, c = r.choice(TRIPLES)
    return dict(q=r'Hình thoi có cạnh $%d$ cm, một đường chéo $%d$ cm. Đường chéo kia dài' % (c, 2 * a), num=2 * b, unit=r'\text{ cm}', wrong=[b, c, 2 * c - 2 * a], e=r'Nửa đường chéo kia $=\sqrt{%d^2-%d^2}=%d$.' % (c, a, b))
def b14_sq(r):
    a = r.randint(2, 15)
    t = r.choice(['p', 'S'])
    if t == 'p': return dict(q=r'Hình vuông có chu vi $%d$ cm. Diện tích là' % (4 * a), num=a * a, unit=r'\text{ cm}^2', wrong=[4 * a, 2 * a * a, a * a + a], e=r'Cạnh $%d$ cm.' % a)
    return dict(q=r'Hình vuông có diện tích $%d$ cm². Chu vi là' % (a * a), num=4 * a, unit=r'\text{ cm}', wrong=[a, 2 * a, a * a], e=r'Cạnh $%d$ cm.' % a)
def b14_diag(r):
    d = r.randint(2, 20)
    return dict(q=r'Hình vuông có đường chéo $%d$ cm. Diện tích là' % d, num=d * d / 2, unit=r'\text{ cm}^2', wrong=[d * d, d * d / 4, 2 * d], e=r'$S=\dfrac{d^2}{2}$.')
def b14_60(r):
    a = r.randint(2, 20)
    return dict(q=r'Hình thoi $ABCD$ có $\hat A=60^\circ$, cạnh $%d$ cm. Đường chéo $BD$ dài' % a, num=a, unit=r'\text{ cm}', wrong=[2 * a, a / 2, a + 1], e=r'$\triangle ABD$ đều.')
def b14_stmt(r):
    pool = [('Hình thoi có hai đường chéo vuông góc với nhau.', True), ('Hình thoi có hai đường chéo bằng nhau.', False),
            ('Hình chữ nhật có hai đường chéo vuông góc là hình vuông.', True), ('Hình thoi có một góc vuông là hình vuông.', True),
            ('Hình bình hành có hai cạnh kề bằng nhau là hình thoi.', True), ('Tứ giác có hai đường chéo vuông góc là hình thoi.', False),
            ('Hình vuông vừa là hình chữ nhật vừa là hình thoi.', True), ('Mọi hình thoi đều là hình vuông.', False),
            ('Trong hình thoi, mỗi đường chéo là phân giác của hai góc mà nó đi qua.', True)]
    s, t = r.choice(pool); return dict(stmt=s, truth=t, e='Xem tính chất, dấu hiệu nhận biết hình thoi, hình vuông.')
G['b14'] = [b14_side, b14_area, b14_other, b14_sq, b14_diag, b14_60, b14_stmt]

# ---------- Bài 15. Thalès ----------
def b15_ae(r):
    ad, db = r.randint(1, 9), r.randint(1, 9); k = r.randint(1, 4); ae = ad * k; ec = db * k
    return dict(q=r'$\triangle ABC$, $DE\parallel BC$ ($D\in AB$, $E\in AC$), $AD=%d$, $DB=%d$, $AE=%d$. Độ dài $EC$ là' % (ad, db, ae), num=ec, wrong=[ae * ad // db if ae * ad % db == 0 else ec + 1, ae + db - ad if ae + db - ad != ec else ec + 2, ec * 2], e=r'$\dfrac{AD}{DB}=\dfrac{AE}{EC}$.')
def b15_de(r):
    ad, db = r.randint(1, 6), r.randint(1, 6); k = r.randint(1, 4); bc = (ad + db) * k
    return dict(q=r'$DE\parallel BC$, $AD=%d$, $DB=%d$, $BC=%d$. Độ dài $DE$ là' % (ad, db, bc), num=ad * k, wrong=[db * k, bc * ad / db if db else 1, bc - ad], e=r'$\dfrac{DE}{BC}=\dfrac{AD}{AB}=\dfrac{%d}{%d}$.' % (ad, ad + db))
def b15_ac(r):
    ad, ab = r.randint(1, 8), r.randint(9, 16); k = r.randint(1, 3); ae = ad * k
    return dict(q=r'$DE\parallel BC$, $AD=%d$, $AB=%d$, $AE=%d$. Độ dài $AC$ là' % (ad, ab, ae), num=ab * k, wrong=[ab * k - ae, ae * ad, (ab - ad) * k], e=r'$AC=AE\cdot\dfrac{AB}{AD}$.')
def b15_shadow(r):
    s = r.choice([1, 1.2, 1.5, 2]); bs = r.choice([.5, .8, 1, 1.2, 1.5, 2, 2.5]); B = r.randint(3, 30)
    h = s * B / bs
    if abs(h * 10 - round(h * 10)) > 1e-9: return None
    return dict(q=r'Một cọc cao $%s$ m có bóng dài $%s$ m. Cùng lúc, bóng một cây dài $%s$ m. Chiều cao cây là' % (N(s), N(bs), N(B)), num=round(h, 2), unit=r'\text{ m}', wrong=[round(B * bs / s, 2), round(h + 1, 2), round(B - bs + s, 2)], e=r'$\dfrac{h}{%s}=\dfrac{%s}{%s}$.' % (N(s), N(B), N(bs)))
def b15_ratio(r):
    a, b = r.randint(1, 30), r.randint(1, 3)
    return dict(q=r'Tỉ số của đoạn thẳng $AB=%d$ cm và $CD=%d$ dm là' % (a, b), num=Fr(a, 10 * b), wrong=[Fr(a, b), Fr(10 * b, a), Fr(a, 100 * b)], e=r'Đổi $%d$ dm $=%d$ cm.' % (b, 10 * b))
def b15_conv(r):
    a, b, c = r.randint(1, 6), r.randint(1, 6), r.randint(1, 4); ok = r.random() < .5
    d = b * c if ok else b * c + 1
    return dict(stmt=r'$D\in AB$, $E\in AC$ với $AD=%d$, $DB=%d$, $AE=%d$, $EC=%d$. Khi đó $DE\parallel BC$.' % (a, b, a * c, d), truth=ok, e=r'Thalès đảo: cần $\dfrac{AD}{DB}=\dfrac{AE}{EC}$.')
G['b15'] = [b15_ae, b15_de, b15_ac, b15_shadow, b15_ratio, b15_conv]

# ---------- Bài 16. Đường trung bình ----------
def b16_mn(r):
    bc = r.randint(2, 40)
    return dict(q=r'$\triangle ABC$ có $BC=%d$ cm; $M$, $N$ là trung điểm $AB$, $AC$. Độ dài $MN$ là' % bc, num=bc / 2, unit=r'\text{ cm}', wrong=[bc, bc * 2, bc / 3], e=r'$MN=\dfrac{BC}{2}$.')
def b16_bc(r):
    mn = r.randint(2, 30) / (2 if r.random() < .3 else 1)
    return dict(q=r'$M$, $N$ là trung điểm $AB$, $AC$ của $\triangle ABC$, $MN=%s$ cm. Độ dài $BC$ là' % N(mn), num=2 * mn, unit=r'\text{ cm}', wrong=[mn, mn / 2, 3 * mn], e=r'$BC=2MN$.')
def b16_per(r):
    a, b, c = r.randint(3, 20), r.randint(3, 20), r.randint(3, 20)
    if not (a + b > c and a + c > b and b + c > a): return None
    return dict(q=r'Tam giác có ba cạnh $%d$, $%d$, $%d$ cm. Chu vi tam giác tạo bởi ba đường trung bình là' % (a, b, c), num=(a + b + c) / 2, unit=r'\text{ cm}', wrong=[a + b + c, (a + b + c) / 4, (a + b + c) * 2], e='Bằng nửa chu vi tam giác ban đầu.')
def b16_trap(r):
    a, b = r.randint(2, 20), r.randint(2, 20)
    if a == b or (a + b) % 2: return None
    return dict(q=r'Hình thang có hai đáy $%d$ cm và $%d$ cm. Đoạn nối trung điểm hai cạnh bên dài' % (a, b), num=(a + b) // 2, unit=r'\text{ cm}', wrong=[a + b, abs(a - b) // 2, max(a, b)], e=r'$\dfrac{%d+%d}{2}$.' % (a, b))
def b16_dist(r):
    mn = r.randint(10, 200)
    return dict(q=r'Để đo khoảng cách $BC$ qua hồ, chọn điểm $A$ rồi đo được $MN=%d$ m ($M$, $N$ là trung điểm $AB$, $AC$). Khoảng cách $BC$ là' % mn, num=2 * mn, unit=r'\text{ m}', wrong=[mn, mn / 2, mn + 2], e=r'$BC=2MN$.')
def b16_stmt(r):
    pool = [('Đường trung bình của tam giác song song với cạnh thứ ba.', True), ('Đường trung bình nối một đỉnh với trung điểm cạnh đối diện.', False),
            ('Mỗi tam giác có ba đường trung bình.', True), ('Đường trung bình bằng cạnh thứ ba.', False),
            ('Đường thẳng qua trung điểm một cạnh, song song cạnh thứ hai thì đi qua trung điểm cạnh thứ ba.', True),
            ('Ba đường trung bình chia tam giác thành bốn tam giác bằng nhau.', True)]
    s, t = r.choice(pool); return dict(stmt=s, truth=t, e='Định nghĩa và tính chất đường trung bình.')
G['b16'] = [b16_mn, b16_bc, b16_per, b16_trap, b16_dist, b16_stmt]

# ---------- Bài 17. Phân giác ----------
def _b17(r):
    p, q = r.randint(2, 7), r.randint(2, 7)
    if p == q: return None
    k = r.randint(1, 4); m = k + r.randint(1, 3)
    AB, AC, DB, DC = p * m, q * m, p * k, q * k
    if not (DB + DC < AB + AC and DB + DC > abs(AB - AC)): return None
    return AB, AC, DB, DC
def b17_dc(r):
    t = _b17(r)
    if not t: return None
    AB, AC, DB, DC = t
    return dict(q=r'$AD$ là phân giác của $\triangle ABC$ ($D\in BC$), $AB=%d$, $AC=%d$, $DB=%d$. Độ dài $DC$ là' % (AB, AC, DB), num=DC, wrong=[Fr(DB * AB, AC), DB, DC + 1], e=r'$\dfrac{DB}{DC}=\dfrac{AB}{AC}$.')
def b17_db(r):
    t = _b17(r)
    if not t: return None
    AB, AC, DB, DC = t; BC = DB + DC
    return dict(q=r'$AD$ là phân giác, $AB=%d$, $AC=%d$, $BC=%d$. Độ dài $DB$ là' % (AB, AC, BC), num=DB, wrong=[DC, Fr(BC, 2), Fr(BC * AB, AC)], e=r'$DB=\dfrac{AB}{AB+AC}\cdot BC$.')
def b17_ab(r):
    m, n = r.randint(1, 7), r.randint(1, 7); k = r.randint(1, 4)
    if m == n: return None
    return dict(q=r'$AD$ là phân giác, $DB:DC=%d:%d$, $AC=%d$. Độ dài $AB$ là' % (m, n, n * k), num=m * k, wrong=[Fr(n * n * k, m), n * k, m * k + n], e=r'$AB=AC\cdot\dfrac{DB}{DC}$.')
def b17_stmt(r):
    pool = [(r'Trong tam giác cân tại $A$, phân giác góc $A$ chia $BC$ thành hai đoạn bằng nhau.', True),
            (r'$AD$ là phân giác thì $\dfrac{DB}{DC}=\dfrac{AC}{AB}$.', False), (r'$AD$ là phân giác thì $\dfrac{DB}{DC}=\dfrac{AB}{AC}$.', True),
            ('Phân giác của một góc trong tam giác luôn đi qua trung điểm cạnh đối diện.', False)]
    s, t = r.choice(pool); return dict(stmt=s, truth=t, e='Tính chất đường phân giác.')
G['b17'] = [b17_dc, b17_db, b17_ab, b17_stmt]

# ---------- Bài 18. Thu thập, phân loại dữ liệu ----------
QUAL = ['màu sắc yêu thích', 'môn học yêu thích', 'nơi sinh', 'loại phương tiện đến trường', 'xếp loại học lực (Tốt, Khá, Đạt)', 'tên các bạn trong tổ', 'món ăn sáng', 'thể loại phim yêu thích', 'nhóm máu', 'quê quán']
QD = ['số học sinh vắng mỗi ngày', 'số anh chị em ruột', 'số bàn thắng mỗi trận', 'số sách đọc trong tháng', 'số xe qua cổng trong 1 giờ', 'số điểm 10 của mỗi bạn']
QC = ['chiều cao (cm)', 'cân nặng (kg)', 'nhiệt độ cơ thể', 'thời gian chạy 100 m', 'lượng mưa (mm)', 'quãng đường từ nhà đến trường (km)']
def b18_kind(r):
    t = r.randrange(3); x = r.choice([QUAL, QD, QC][t])
    opts = ['Định tính', 'Định lượng rời rạc', 'Định lượng liên tục', 'Không phải dữ liệu']
    return dict(q='Dữ liệu "%s" thuộc loại' % x, a=opts[t], wrong=[o for i, o in enumerate(opts) if i != t], e='Định tính: không là số; định lượng: là số (đếm được: rời rạc; đo được: liên tục).')
def b18_tf(r):
    t = r.randrange(2); x = r.choice([QUAL, QD + QC][t]); say = r.randrange(2)
    return dict(stmt='"%s" là dữ liệu %s.' % (x[0].upper() + x[1:], ['định tính', 'định lượng'][say]), truth=t == say, e='Định tính: không là số; định lượng: là số.')
def b18_valid(r):
    good = [str(r.randint(0, 10)) for _ in range(3)]; bad = r.choice(['11', '12', '−1', '15', '10,5'])
    ch = good + [bad]
    if len(set(ch)) < 4: return None
    return dict(q='Bảng điểm kiểm tra môn Toán (thang 10) có các giá trị sau, giá trị nào KHÔNG hợp lí?', a=bad, wrong=good, e='Điểm phải từ 0 đến 10.')
def b18_age(r):
    good = [str(x) for x in r.sample(range(12, 16), 3)]; bad = r.choice(['3', '45', '30', '7', '62'])
    return dict(q='Tuổi của học sinh lớp 8 trong một khảo sát, giá trị nào KHÔNG hợp lí?', a=bad, wrong=good, e='Học sinh lớp 8 khoảng 13–14 tuổi.')
def b18_method(r):
    pool = [('Phỏng vấn các bạn trong lớp', 'trực tiếp'), ('Lấy số liệu dân số từ cơ quan thống kê', 'gián tiếp'), ('Đo chiều cao các bạn', 'trực tiếp'),
            ('Tra cứu nhiệt độ trên trang dự báo thời tiết', 'gián tiếp'), ('Lập phiếu hỏi phát cho học sinh', 'trực tiếp'), ('Đọc số liệu trong sách báo', 'gián tiếp'),
            ('Làm thí nghiệm gieo xúc xắc', 'trực tiếp'), ('Quan sát và đếm số xe qua cổng trường', 'trực tiếp')]
    s, k = r.choice(pool); say = r.choice(['trực tiếp', 'gián tiếp'])
    return dict(stmt='"%s" là cách thu thập dữ liệu %s.' % (s, say), truth=k == say, e='Trực tiếp: tự quan sát, đo, hỏi; gián tiếp: lấy từ nguồn có sẵn.')
def b18_count(r):
    n = r.randint(20, 45); a = r.randint(5, n - 5)
    return dict(q=r'Lớp có $%d$ học sinh, $%d$ bạn chọn "Bóng đá". Số bạn không chọn "Bóng đá" là' % (n, a), num=n - a, wrong=[a, n + a, n], e='')
G['b18'] = [b18_kind, b18_tf, b18_valid, b18_age, b18_method, b18_count]
FIX['b18'] = [dict(t='mc', q='Để kết luận về món ăn yêu thích của học sinh toàn trường, mẫu nào đại diện nhất?', c=['10 bạn lớp 8A', 'Mỗi lớp chọn ngẫu nhiên 5 bạn', 'Các bạn trong căng tin lúc 10 giờ', 'Đội tuyển Toán'], a=1, e='Trải đều các lớp và ngẫu nhiên.')]

# ---------- Bài 19. Biểu diễn dữ liệu ----------
def b19_ang(r):
    p = r.choice([5, 10, 12.5, 15, 20, 25, 30, 35, 40, 45, 50, 60, 75])
    return dict(q=r'Một phần chiếm $%s\%%$ tổng thể. Góc ở tâm của hình quạt tương ứng là' % N(p), num=p * 3.6, unit=r'^\circ', wrong=[p, p * 1.8, 360 - p * 3.6], e=r'$%s\%%\cdot360^\circ$.' % N(p))
def b19_pct(r):
    a = r.choice([18, 36, 45, 54, 72, 90, 108, 126, 144, 180, 198, 216, 270])
    return dict(q=r'Hình quạt có góc ở tâm $%d^\circ$ chiếm bao nhiêu phần trăm?' % a, num=a / 3.6, unit=r'\%', wrong=[a / 3.6 * 2, a / 10, 100 - a / 3.6], e=r'$%d:360$.' % a)
def b19_rest(r):
    a, b = r.randint(5, 50), r.randint(5, 40)
    if a + b >= 95: return None
    return dict(q=r'Biểu đồ quạt có ba phần $%d\%%$, $%d\%%$ và $x\%%$. Giá trị $x$ là' % (a, b), num=100 - a - b, wrong=[a + b, 100 - a, 360 - a - b], e='Tổng các phần bằng $100\%$.')
def b19_cnt(r):
    n = r.choice([20, 25, 40, 50, 80, 100, 200, 400]); p = r.choice([10, 20, 25, 30, 40, 45, 50, 60, 75])
    return dict(q=r'Khảo sát $%d$ người, nhóm A chiếm $%d\%%$. Số người nhóm A là' % (n, p), num=n * p / 100, wrong=[p, n - n * p / 100, n * p / 10], e=r'$%d\%%\cdot%d$.' % (p, n))
def b19_choose(r):
    pool = [('nhiệt độ trung bình 12 tháng', 'Biểu đồ đoạn thẳng'), ('tỉ lệ phần trăm các loại cây trong vườn', 'Biểu đồ hình quạt tròn'),
            ('số học sinh giỏi của 5 lớp', 'Biểu đồ cột'), ('điểm trung bình của nam và nữ ở 4 môn', 'Biểu đồ cột kép'),
            ('dân số Việt Nam qua các năm', 'Biểu đồ đoạn thẳng'), ('cơ cấu chi tiêu của một gia đình (%)', 'Biểu đồ hình quạt tròn')]
    s, k = r.choice(pool); opts = ['Biểu đồ đoạn thẳng', 'Biểu đồ hình quạt tròn', 'Biểu đồ cột', 'Biểu đồ cột kép']
    return dict(q='Để biểu diễn %s, nên dùng' % s, a=k, wrong=[o for o in opts if o != k], e='Thời gian → đoạn thẳng; tỉ lệ → quạt; so sánh → cột; hai bộ dữ liệu → cột kép.')
G['b19'] = [b19_ang, b19_pct, b19_rest, b19_cnt, b19_choose]

# ---------- Bài 20. Phân tích số liệu ----------
def b20_inc(r):
    a = r.choice([20, 40, 50, 80, 100, 200, 250, 400, 500]); p = r.choice([5, 10, 15, 20, 25, 30, 40, 50, 60])
    b = a * (100 + p) // 100
    if a * (100 + p) % 100: return None
    return dict(q=r'Một đại lượng tăng từ $%d$ lên $%d$. Mức tăng là' % (a, b), num=p, unit=r'\%', wrong=[round((b - a) / b * 100, 1), b - a, p * 2], e=r'$\dfrac{%d-%d}{%d}\cdot100\%%$.' % (b, a, a))
def b20_dec(r):
    a = r.choice([40, 50, 80, 100, 200, 400, 500]); p = r.choice([10, 20, 25, 30, 40, 50])
    b = a * (100 - p) // 100
    return dict(q=r'Lượng mưa giảm từ $%d$ mm xuống $%d$ mm. Mức giảm là' % (a, b), num=p, unit=r'\%', wrong=[round((a - b) / b * 100, 1), a - b, 100 - p], e=r'$\dfrac{%d-%d}{%d}$.' % (a, b, a))
def b20_after(r):
    a = r.choice([100, 200, 300, 400, 500, 1000]); p = r.choice([5, 10, 20, 25, 30])
    return dict(q=r'Năm trước có $%d$ học sinh, năm nay tăng $%d\%%$. Năm nay có' % (a, p), num=a * (100 + p) // 100, unit=r'\text{ học sinh}', wrong=[a + p, a * p // 100, a * (100 - p) // 100], e=r'$%d\cdot(1+%s)$.' % (a, N(p / 100)))
def b20_mis(r):
    a, b = r.randint(30, 45), r.randint(25, 40); c = 100 - a - b + r.choice([5, 10, -5, 0])
    ok = a + b + c == 100
    return dict(stmt=r'Biểu đồ quạt có ba phần $%d\%%$, $%d\%%$, $%d\%%$ là hợp lí.' % (a, b, c), truth=ok, e='Tổng phải bằng $100\%$.')
def b20_stmt(r):
    pool = [('Biểu đồ cột có trục dọc không bắt đầu từ 0 có thể làm chênh lệch trông lớn hơn thực tế.', True), ('Biểu đồ hình 3D luôn thể hiện chính xác tỉ lệ hơn biểu đồ phẳng.', False),
            ('Khi tính phần trăm tăng, ta chia mức tăng cho giá trị ban đầu.', True), ('Khi tính phần trăm tăng, ta chia mức tăng cho giá trị sau.', False)]
    s, t = r.choice(pool); return dict(stmt=s, truth=t, e='Cách đọc và nhận biết biểu đồ gây hiểu lầm.')
def b20_max(r):
    ms = ['Tháng 1', 'Tháng 2', 'Tháng 3', 'Tháng 4']; v = r.sample(range(10, 90), 4)
    return dict(q='Doanh thu (triệu đồng): ' + ', '.join('%s: %d' % (m, x) for m, x in zip(ms, v)) + '. Tháng có doanh thu cao nhất là', a=ms[v.index(max(v))], wrong=[m for m in ms if m != ms[v.index(max(v))]], e='So sánh các giá trị.')
def b20_diff(r):
    v = r.sample(range(10, 90), 2)
    return dict(q=r'Lớp A có $%d$ bạn đạt tốt, lớp B có $%d$ bạn. Lớp A hơn lớp B bao nhiêu bạn?' % (max(v), min(v)), num=max(v) - min(v), wrong=[max(v) + min(v), max(v), min(v)], e='')
G['b20'] = [b20_inc, b20_dec, b20_after, b20_mis, b20_stmt, b20_max, b20_diff]
