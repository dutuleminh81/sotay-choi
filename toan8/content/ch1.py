# Chương I. Đa thức
L = []
L.append(dict(id='b1', chap=1, title='Bài 1. Đơn thức', model='monomial',
goals=['Nhận biết đơn thức, đơn thức thu gọn, hệ số, phần biến, bậc.', 'Nhận biết đơn thức đồng dạng; cộng trừ đơn thức đồng dạng.'],
theory=[
r'<p><b>Đơn thức</b> là biểu thức đại số chỉ gồm một số, hoặc một biến, hoặc một tích giữa các số và các biến. Ví dụ: $5$; $x$; $-3x^2y$; $\tfrac12xy^3z$.</p>',
r'<div class="box"><b>Đơn thức thu gọn</b> là đơn thức chỉ gồm một số, hoặc có dạng tích của một số với các biến, mỗi biến chỉ xuất hiện một lần với số mũ nguyên dương. Trong $-3x^2y$: <b>hệ số</b> $-3$, <b>phần biến</b> $x^2y$, <b>bậc</b> $2+1=3$.</div>',
r'<p>Số khác $0$ là đơn thức bậc $0$. Số $0$ là đơn thức không có bậc.</p>',
r'<p><b>Đơn thức đồng dạng</b>: có hệ số khác $0$ và cùng phần biến. Cộng (trừ) các đơn thức đồng dạng: cộng (trừ) các hệ số, giữ nguyên phần biến: $3x^2y+5x^2y=8x^2y$.</p>'],
mistakes=['Tính bậc bằng số mũ lớn nhất thay vì tổng số mũ.', r'Cộng đơn thức không đồng dạng: $2x+3y=5xy$ (sai).'],
examples=[
dict(q=r'Thu gọn $2x^2y\cdot(-3)xy^2$ rồi tìm hệ số, bậc.', a=r'$=-6x^3y^3$; hệ số $-6$, bậc $6$.'),
dict(q=r'Tính $4xy^2-7xy^2+xy^2$.', a=r'$(4-7+1)xy^2=-2xy^2$.')],
ex=[
dict(t='num', q=r'Bậc của đơn thức $-5x^3y^2z$?', a=6, e='$3+2+1$.'),
dict(t='num', q=r'Hệ số của đơn thức thu gọn của $3x\cdot(-2)y\cdot x$?', a=-6, e=r'$-6x^2y$.'),
dict(t='mc', q=r'Đơn thức đồng dạng với $2x^2y$ là', c=[r'$2xy^2$',r'$-5yx^2$',r'$2x^2$',r'$x^2y^2$'], a=1, e=r'$-5yx^2=-5x^2y$.'),
dict(t='num', q=r'Giá trị của $-2x^2y$ tại $x=-1$, $y=3$?', a=-6, e=r'$-2\cdot1\cdot3$.'),
dict(t='num', q=r'Thu gọn $5x^3-2x^3+4x^3=ax^3$. $a=$', a=7, e='$5-2+4$.'),
dict(t='tf', q=r'$\dfrac{x}{y}$ là một đơn thức.', a=False, e='Có phép chia cho biến.')]))

L.append(dict(id='b2', chap=1, title='Bài 2. Đa thức', model='polyblocks',
goals=['Nhận biết đa thức, hạng tử, đa thức thu gọn, bậc của đa thức.'],
theory=[
r'<p><b>Đa thức</b> là tổng của những đơn thức; mỗi đơn thức là một <b>hạng tử</b>. Mỗi đơn thức cũng là một đa thức.</p>',
r'<div class="box"><b>Thu gọn đa thức:</b> cộng các hạng tử đồng dạng. <b>Bậc</b> của đa thức thu gọn là bậc cao nhất của các hạng tử.</div>',
r'<p>Ví dụ: $P=x^2y+3xy-2x^2y+1=-x^2y+3xy+1$ có bậc $3$.</p>'],
mistakes=['Tìm bậc khi chưa thu gọn (hạng tử bậc cao có thể triệt tiêu).'],
examples=[
dict(q=r'Thu gọn và tìm bậc của $Q=x^3+2xy-x^3+y^2$.', a=r'$Q=2xy+y^2$, bậc $2$.')],
ex=[
dict(t='num', q=r'Bậc của $x^4y-3x^2y^3+5$?', a=5, e=r'$x^2y^3$ bậc 5.'),
dict(t='num', q=r'Bậc của $2x^3+y-2x^3$ (sau thu gọn)?', a=1, e=r'Còn $y$.'),
dict(t='num', q=r'Giá trị của $x^2-2xy+y^2$ tại $x=5$, $y=2$?', a=9, e=r'$25-20+4$.'),
dict(t='num', q=r'Đa thức $3x^2-x+5x^2+2x-1$ thu gọn có hệ số của $x$ là?', a=1, e=r'$8x^2+x-1$.'),
dict(t='tf', q='Mỗi đơn thức cũng là một đa thức.', a=True, e='Đa thức có một hạng tử.')]))

L.append(dict(id='b3', chap=1, title='Bài 3. Phép cộng và phép trừ đa thức', model='polyblocks',
goals=['Thực hiện cộng, trừ đa thức.'],
theory=[
r'<div class="box">Cộng (trừ) hai đa thức: viết tổng (hiệu) với ngoặc, <b>bỏ ngoặc</b> (trước ngoặc có dấu trừ thì đổi dấu mọi hạng tử trong ngoặc), rồi thu gọn.</div>',
r'<p>Ví dụ: $(2x^2-3x)-(x^2-5x+1)=2x^2-3x-x^2+5x-1=x^2+2x-1$.</p>'],
mistakes=['Bỏ ngoặc có dấu trừ nhưng chỉ đổi dấu hạng tử đầu tiên.'],
examples=[
dict(q=r'Cho $A=x^2+2xy$, $B=3x^2-xy+y^2$. Tính $A+B$, $A-B$.', a=r'$A+B=4x^2+xy+y^2$; $A-B=-2x^2+3xy-y^2$.')],
ex=[
dict(t='num', q=r'$(3x^2+2x)+(x^2-5x)=ax^2+bx$. Tính $a+b$.', a=1, e=r'$4x^2-3x$: $4-3$.'),
dict(t='num', q=r'$(5x-3)-(2x-7)=ax+b$. Tính $b$.', a=4, e=r'$3x+4$.'),
dict(t='mc', q=r'$(x^2-y^2)-(x^2+y^2)=$', c=['$0$',r'$-2y^2$',r'$2x^2$',r'$2y^2$'], a=1, e='Đổi dấu cả ngoặc.'),
dict(t='num', q=r'Tìm $P$ biết $P+(x^2-1)=3x^2+2$. Giá trị $P$ tại $x=1$?', a=5, e=r'$P=2x^2+3$.')]))

L.append(dict(id='ltc1a', chap=1, title='Luyện tập chung (Bài 1–3)', model='polyblocks',
goals=['Ôn đơn thức, đa thức, cộng trừ đa thức.'], theory=[], mistakes=[], examples=[],
ex=[
dict(t='num', q=r'Bậc của $(2x^2y)(-xy^3)$?', a=7, e=r'$-2x^3y^4$.'),
dict(t='num', q=r'$A=2x^2-3x+1$, $B=x^2+x-4$. Giá trị $A-B$ tại $x=2$?', a=1, e=r'$A-B=x^2-4x+5$, tại $2$: $4-8+5=1$.'),
dict(t='tf', q=r'$3xy$ và $-3yx$ là hai đơn thức đồng dạng.', a=True, e='Cùng phần biến $xy$.'),
dict(t='num', q=r'Chu vi hình chữ nhật có cạnh $2x+1$ và $x+3$ là $ax+b$. Tính $a+b$.', a=14, e=r'$2(3x+4)=6x+8$.')]))

L.append(dict(id='b4', chap=1, title='Bài 4. Phép nhân đa thức', model='areamult',
goals=['Thực hiện nhân đơn thức với đa thức, đa thức với đa thức.'],
theory=[
r'<div class="box">$A(B+C)=AB+AC$.<br>$(A+B)(C+D)=AC+AD+BC+BD$: nhân mỗi hạng tử của đa thức này với từng hạng tử của đa thức kia rồi cộng các tích.</div>',
r'<p><b>Ý nghĩa hình học:</b> $(a+b)(c+d)$ là diện tích hình chữ nhật cạnh $a+b$ và $c+d$, chia thành bốn hình chữ nhật nhỏ $ac, ad, bc, bd$.</p>',
r'<p>Quy tắc lũy thừa: $x^m\cdot x^n=x^{m+n}$.</p>'],
mistakes=['Quên nhân với một hạng tử.', 'Sai dấu khi nhân hai số âm.'],
examples=[
dict(q=r'Tính $(x+2)(x-5)$.', a=r'$x^2-5x+2x-10=x^2-3x-10$.'),
dict(q=r'Tính $2x(3x^2-x+4)$.', a=r'$6x^3-2x^2+8x$.')],
ex=[
dict(t='num', q=r'$(x+3)(x+4)=x^2+bx+c$. Tính $c$.', a=12, e=r'$3\cdot4$.'),
dict(t='num', q=r'$(x+3)(x+4)=x^2+bx+c$. Tính $b$.', a=7, e=r'$3+4$.'),
dict(t='num', q=r'$(2x-1)(x+5)$: hệ số của $x$?', a=9, e=r'$10x-x$.'),
dict(t='mc', q=r'$-3x(x-2)=$', c=[r'$-3x^2-6x$',r'$-3x^2+6x$',r'$3x^2-6x$',r'$-3x^2-2$'], a=1, e='Phân phối dấu.'),
dict(t='num', q=r'Giá trị của $(x-1)(x^2+x+1)$ tại $x=3$?', a=26, e=r'$=x^3-1$.')]))

L.append(dict(id='b5', chap=1, title='Bài 5. Phép chia đa thức cho đơn thức', model='areamult',
goals=['Thực hiện chia đơn thức cho đơn thức, đa thức cho đơn thức (trường hợp chia hết).'],
theory=[
r'<div class="box">Đơn thức $A$ <b>chia hết</b> cho đơn thức $B\ne0$ khi mỗi biến của $B$ đều là biến của $A$ với số mũ không lớn hơn.<br>Chia: chia hệ số cho hệ số, lũy thừa từng biến: $x^m:x^n=x^{m-n}$ ($m\ge n$).</div>',
r'<p>Chia đa thức cho đơn thức: chia từng hạng tử rồi cộng các kết quả: $(A+B):C=A:C+B:C$.</p>'],
mistakes=[r'$x^6:x^2=x^3$ (sai: phải trừ số mũ, $x^4$).'],
examples=[
dict(q=r'Tính $(12x^3y^2-6x^2y):3x^2y$.', a=r'$4xy-2$.')],
ex=[
dict(t='num', q=r'$15x^5y^3:5x^2y=ax^my^n$. Tính $m$.', a=3, e=r'$3x^3y^2$.'),
dict(t='num', q=r'$(8x^3-4x^2+2x):2x$ tại $x=1$?', a=3, e=r'$4x^2-2x+1$.'),
dict(t='tf', q=r'$x^2y$ chia hết cho $xy^2$.', a=False, e=r'Số mũ của $y$ ở $B$ lớn hơn.'),
dict(t='mc', q=r'$(-6x^4):(3x^2)=$', c=[r'$-2x^2$',r'$2x^2$',r'$-2x^6$',r'$-3x^2$'], a=0, e='$-6:3=-2$.')]))

L.append(dict(id='ltc1b', chap=1, title='Luyện tập chung (Bài 4–5)', model='areamult',
goals=['Ôn nhân, chia đa thức.'], theory=[], mistakes=[], examples=[],
ex=[
dict(t='num', q=r'Rút gọn $(x+1)(x-1)-x^2$.', a=-1, e=r'$x^2-1-x^2$.'),
dict(t='num', q=r'Diện tích hình chữ nhật cạnh $(x+2)$ và $(x+5)$ tại $x=3$?', a=40, e='$5\cdot8$.'),
dict(t='num', q=r'Tìm $x$: $x(x+2)-x^2=10$.', a=5, e=r'$2x=10$.'),
dict(t='num', q=r'$(6x^2y-9xy^2):3xy$ tại $x=2,y=1$?', a=1, e=r'$2x-3y$.')]))

L.append(dict(id='btc1', chap=1, title='Bài tập cuối chương I', model='polyblocks',
goals=['Tổng hợp Chương I.'], theory=[], mistakes=[], examples=[],
ex=[
dict(t='num', q=r'Bậc của đa thức $x^5-3x^2y^4+x^5y$?', a=6, e=r'$x^2y^4$ và $x^5y$ đều bậc 6.'),
dict(t='num', q=r'$(2x+3)(x-1)-2x^2$ có hệ số của $x$?', a=1, e=r'$2x^2+x-3-2x^2$.'),
dict(t='num', q=r'Giá trị $(x^3y^2-x^2y):x^2y$ tại $x=3, y=2$?', a=5, e=r'$xy-1$.'),
dict(t='mc', q=r'Kết quả $(x-2)(x+3)$ là', c=[r'$x^2+x-6$',r'$x^2-x-6$',r'$x^2+5x-6$',r'$x^2-6$'], a=0, e=r'$3x-2x=x$.'),
dict(t='num', q=r'Chứng minh $(x+1)(x+2)-x(x+3)$ không phụ thuộc vào $x$. Giá trị đó là?', a=2, e=r'$x^2+3x+2-x^2-3x$.')]))
