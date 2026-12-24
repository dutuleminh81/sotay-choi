# Chương VI. Phân thức đại số
L = []
L.append(dict(id='b21', chap=6, title='Bài 21. Phân thức đại số', model='fraction',
goals=['Nhận biết phân thức, điều kiện xác định, giá trị của phân thức.', 'Nhận biết hai phân thức bằng nhau.'],
theory=[
r'<p><b>Phân thức đại số</b> là biểu thức dạng $\dfrac{A}{B}$, trong đó $A, B$ là đa thức và $B\ne0$. $A$ là tử thức, $B$ là mẫu thức. Mỗi đa thức cũng là một phân thức có mẫu bằng $1$.</p>',
r'<div class="box"><b>Điều kiện xác định</b> của $\dfrac{A}{B}$ là $B\ne0$.<br><b>Hai phân thức bằng nhau:</b> $\dfrac AB=\dfrac CD$ nếu $A\cdot D=B\cdot C$.</div>',
r'<p><b>Giá trị của phân thức</b> tại $x=x_0$ (thoả điều kiện xác định): thay $x_0$ vào rồi tính.</p>'],
mistakes=[r'Tìm điều kiện xác định bằng cách cho tử khác $0$.', r'Thay giá trị làm mẫu bằng $0$ để tính giá trị phân thức.'],
examples=[
dict(q=r'Tìm điều kiện xác định của $\dfrac{x+1}{x^2-4}$.', a=r'$x^2-4\ne0\Leftrightarrow (x-2)(x+2)\ne0\Leftrightarrow x\ne2$ và $x\ne-2$.'),
dict(q=r'Chứng tỏ $\dfrac{x}{x+1}=\dfrac{x^2-x}{x^2-1}$.', a=r'$x(x^2-1)=x^3-x$ và $(x+1)(x^2-x)=x^3-x$. Hai tích bằng nhau.')],
ex=[
dict(t='num', q=r'Giá trị của $\dfrac{2x+1}{x-1}$ tại $x=3$?', a=3.5, e=r'$7:2=3{,}5$.'),
dict(t='num', q=r'Phân thức $\dfrac{5}{x-7}$ không xác định khi $x$ bằng?', a=7, e=r'Mẫu $=0$.'),
dict(t='tf', q=r'$\dfrac{x}{3}=\dfrac{x^2}{3x}$ (với $x\ne0$).', a=True, e=r'$x\cdot3x=3\cdot x^2$.'),
dict(t='mc', q=r'Điều kiện xác định của $\dfrac{1}{x(x+3)}$ là', c=[r'$x\ne0$',r'$x\ne-3$',r'$x\ne0$ và $x\ne-3$',r'$x\ne3$'], a=2, e='Mẫu khác 0.'),
dict(t='mc', q='Biểu thức nào KHÔNG phải phân thức đại số?', c=[r'$\dfrac{x}{2}$',r'$3x^2-1$',r'$\dfrac{1}{\sqrt x}$',r'$\dfrac{x+1}{x-1}$'], a=2, e=r'$\sqrt x$ không phải đa thức.')]))

L.append(dict(id='b22', chap=6, title='Bài 22. Tính chất cơ bản của phân thức đại số', model='fraction',
goals=['Vận dụng tính chất cơ bản để rút gọn và quy đồng mẫu phân thức.'],
theory=[
r'<div class="box"><b>Tính chất cơ bản:</b> $$\frac AB=\frac{A\cdot M}{B\cdot M}\ (M\ne0),\qquad \frac AB=\frac{A:N}{B:N}\ (N\text{ là nhân tử chung}).$$ <b>Quy tắc đổi dấu:</b> $\dfrac AB=\dfrac{-A}{-B}$.</div>',
r'<p><b>Rút gọn phân thức:</b> phân tích tử và mẫu thành nhân tử, rồi chia cả tử và mẫu cho nhân tử chung.</p>',
r'<p><b>Quy đồng mẫu:</b> phân tích các mẫu thành nhân tử; tìm mẫu thức chung (MTC) là tích các nhân tử với số mũ lớn nhất; tìm nhân tử phụ của từng mẫu rồi nhân cả tử và mẫu với nhân tử phụ.</p>'],
mistakes=[r'Rút gọn từng số hạng: $\dfrac{x+2}{x+5}=\dfrac{2}{5}$ (sai — chỉ được chia cho <i>nhân tử</i>).'],
examples=[
dict(q=r'Rút gọn $\dfrac{x^2-9}{x^2+3x}$.', a=r'$\dfrac{(x-3)(x+3)}{x(x+3)}=\dfrac{x-3}{x}$.'),
dict(q=r'Quy đồng $\dfrac{1}{x-1}$ và $\dfrac{2}{x^2-1}$.', a=r'MTC $=(x-1)(x+1)$: $\dfrac{x+1}{(x-1)(x+1)}$ và $\dfrac{2}{(x-1)(x+1)}$.')],
ex=[
dict(t='mc', q=r'Rút gọn $\dfrac{2x+6}{x^2+3x}$ được', c=[r'$\dfrac{2}{x}$',r'$\dfrac{6}{3x}$',r'$2$',r'$\dfrac{2}{x+3}$'], a=0, e=r'$\dfrac{2(x+3)}{x(x+3)}$.'),
dict(t='num', q=r'Rút gọn $\dfrac{x^2-4}{x-2}$ rồi tính giá trị tại $x=5$.', a=7, e=r'$=x+2=7$.'),
dict(t='mc', q=r'Mẫu thức chung của $\dfrac{1}{2x}$ và $\dfrac{1}{3x^2}$ là', c=[r'$6x^3$',r'$6x^2$',r'$5x^2$',r'$x^2$'], a=1, e='BCNN(2,3)=6, lũy thừa lớn nhất $x^2$.'),
dict(t='tf', q=r'$\dfrac{x-y}{y-x}=-1$ (với $x\ne y$).', a=True, e='Đổi dấu.'),
dict(t='num', q=r'Rút gọn $\dfrac{x^2+2x+1}{x+1}$ rồi tính tại $x=9$.', a=10, e=r'$=x+1$.')]))

L.append(dict(id='ltc6a', chap=6, title='Luyện tập chung (Bài 21–22)', model='fraction',
goals=['Ôn điều kiện xác định, rút gọn, quy đồng.'], theory=[], mistakes=[], examples=[
dict(q=r'Rút gọn $\dfrac{x^3-1}{x^2+x+1}$.', a=r'$\dfrac{(x-1)(x^2+x+1)}{x^2+x+1}=x-1$.')],
ex=[
dict(t='num', q=r'Rút gọn $\dfrac{x^3-8}{x^2+2x+4}$ rồi tính tại $x=10$.', a=8, e=r'$=x-2$.'),
dict(t='num', q=r'Tìm $x$ để $\dfrac{x-4}{x+1}$ có giá trị bằng $0$.', a=4, e=r'Tử $=0$ và mẫu $\ne0$.'),
dict(t='mc', q=r'$\dfrac{3}{x-2}$ bằng phân thức nào?', c=[r'$\dfrac{-3}{2-x}$',r'$\dfrac{3}{2-x}$',r'$\dfrac{-3}{x-2}$',r'$\dfrac{3}{x+2}$'], a=0, e='Đổi dấu cả tử và mẫu.'),
dict(t='num', q=r'Giá trị $\dfrac{x^2-1}{x+1}$ tại $x=-0{,}5$?', a=-1.5, e=r'$=x-1$.')]))

L.append(dict(id='b23', chap=6, title='Bài 23. Phép cộng và phép trừ phân thức đại số', model='fraction',
goals=['Thực hiện phép cộng, trừ phân thức; vận dụng tính chất giao hoán, kết hợp.'],
theory=[
r'<div class="box">Cùng mẫu: $\dfrac AM\pm\dfrac BM=\dfrac{A\pm B}{M}$.<br>Khác mẫu: quy đồng rồi cộng/trừ.<br>Phân thức đối: $-\dfrac AB=\dfrac{-A}{B}=\dfrac{A}{-B}$; $\ \dfrac AB-\dfrac CD=\dfrac AB+\left(-\dfrac CD\right)$.</div>',
r'<p>Phép cộng phân thức có tính chất giao hoán, kết hợp; có thể nhóm các phân thức cùng mẫu để tính nhanh.</p>'],
mistakes=[r'Cộng tử với tử, mẫu với mẫu: $\dfrac1x+\dfrac1y=\dfrac{2}{x+y}$ (sai).', r'Quên đặt ngoặc khi trừ: $\dfrac{A-(B-C)}{M}$.'],
examples=[
dict(q=r'Tính $\dfrac{1}{x}+\dfrac{2}{x+1}$.', a=r'$=\dfrac{x+1+2x}{x(x+1)}=\dfrac{3x+1}{x(x+1)}$.'),
dict(q=r'Tính $\dfrac{x}{x-1}-\dfrac{1}{x-1}$.', a=r'$=\dfrac{x-1}{x-1}=1$.')],
ex=[
dict(t='num', q=r'Tính $\dfrac{x+3}{x}-\dfrac{3}{x}$ (kết quả là một số).', a=1, e=r'$\dfrac{x}{x}=1$.'),
dict(t='mc', q=r'$\dfrac{1}{x-1}-\dfrac{1}{x+1}=$', c=[r'$\dfrac{2}{x^2-1}$',r'$\dfrac{-2}{x^2-1}$',r'$0$',r'$\dfrac{2x}{x^2-1}$'], a=0, e=r'$\dfrac{x+1-(x-1)}{x^2-1}$.'),
dict(t='num', q=r'Tính giá trị $\dfrac{x}{x-2}+\dfrac{2}{2-x}$ tại $x=7$.', a=1, e=r'$=\dfrac{x-2}{x-2}=1$.'),
dict(t='mc', q=r'$\dfrac{a}{b}+\dfrac{c}{d}=$', c=[r'$\dfrac{a+c}{b+d}$',r'$\dfrac{ad+bc}{bd}$',r'$\dfrac{ac}{bd}$',r'$\dfrac{a+c}{bd}$'], a=1, e='Quy đồng mẫu $bd$.'),
dict(t='tf', q=r'$\dfrac{1}{x}+\dfrac{1}{x}=\dfrac{2}{2x}$.', a=False, e=r'$=\dfrac{2}{x}$.')]))

L.append(dict(id='b24', chap=6, title='Bài 24. Phép nhân và phép chia phân thức đại số', model='fraction',
goals=['Thực hiện phép nhân, chia phân thức; tính giá trị biểu thức phân thức.'],
theory=[
r'<div class="box">$\dfrac AB\cdot\dfrac CD=\dfrac{A\cdot C}{B\cdot D}$. &nbsp; Phân thức nghịch đảo của $\dfrac AB$ ($A\ne0$) là $\dfrac BA$.<br>$\dfrac AB:\dfrac CD=\dfrac AB\cdot\dfrac DC$ (với $\dfrac CD\ne0$).</div>',
r'<p>Nên phân tích thành nhân tử và rút gọn <b>trước</b> khi nhân. Phép nhân có tính giao hoán, kết hợp, phân phối với phép cộng.</p>'],
mistakes=['Chia mà không đảo phân thức thứ hai.', 'Nhân ra rồi mới rút gọn, làm biểu thức phức tạp.'],
examples=[
dict(q=r'Tính $\dfrac{x^2-1}{x}\cdot\dfrac{x^2}{x+1}$.', a=r'$=\dfrac{(x-1)(x+1)x^2}{x(x+1)}=x(x-1)$.'),
dict(q=r'Tính $\dfrac{4x}{y}:\dfrac{2x^2}{y^2}$.', a=r'$=\dfrac{4x}{y}\cdot\dfrac{y^2}{2x^2}=\dfrac{2y}{x}$.')],
ex=[
dict(t='num', q=r'Tính $\dfrac{3x}{5}\cdot\dfrac{10}{x}$ (với $x\ne0$).', a=6, e=r'$\dfrac{30x}{5x}=6$.'),
dict(t='mc', q=r'Phân thức nghịch đảo của $\dfrac{x-1}{x+2}$ là', c=[r'$\dfrac{x+2}{x-1}$',r'$\dfrac{1-x}{x+2}$',r'$-\dfrac{x-1}{x+2}$',r'$\dfrac{x+1}{x-2}$'], a=0, e='Đảo tử và mẫu.'),
dict(t='num', q=r'Tính $\dfrac{x^2-9}{x}:\dfrac{x-3}{x}$ tại $x=4$.', a=7, e=r'$=x+3$.'),
dict(t='mc', q=r'$\dfrac{a}{b}:\dfrac{c}{d}=$', c=[r'$\dfrac{ac}{bd}$',r'$\dfrac{ad}{bc}$',r'$\dfrac{bc}{ad}$',r'$\dfrac{a+c}{b+d}$'], a=1, e='Nhân với nghịch đảo.'),
dict(t='num', q=r'Rút gọn $\dfrac{x+1}{x}\cdot\dfrac{x^2}{x^2-1}\cdot(x-1)$ rồi tính tại $x=5$.', a=5, e=r'$=x$.')]))

L.append(dict(id='ltc6b', chap=6, title='Luyện tập chung (Bài 23–24)', model='fraction',
goals=['Ôn bốn phép tính phân thức.'], theory=[], mistakes=[], examples=[
dict(q=r'Rút gọn $A=\left(\dfrac{1}{x-1}+\dfrac{1}{x+1}\right):\dfrac{2x}{x^2-1}$.', a=r'Ngoặc $=\dfrac{2x}{x^2-1}$, nên $A=1$ (với $x\ne0,\pm1$).')],
ex=[
dict(t='num', q=r'Tính $\left(1-\dfrac{1}{x}\right):\dfrac{x-1}{x^2}$ tại $x=6$.', a=6, e=r'$=\dfrac{x-1}{x}\cdot\dfrac{x^2}{x-1}=x$.'),
dict(t='num', q=r'Tính $\dfrac{1}{1\cdot2}+\dfrac{1}{2\cdot3}+\dfrac{1}{3\cdot4}$ (số thập phân).', a=0.75, e=r'$\dfrac{1}{n(n+1)}=\dfrac1n-\dfrac{1}{n+1}$, tổng $=1-\tfrac14$.'),
dict(t='mc', q=r'$\dfrac{x}{y}\cdot\dfrac{y}{z}\cdot\dfrac{z}{x}=$', c=['$0$','$1$','$xyz$',r'$\dfrac{1}{xyz}$'], a=1, e='Rút gọn hết.'),
dict(t='num', q=r'Tính $\dfrac{2}{x+1}+\dfrac{2x}{x+1}$.', a=2, e=r'$\dfrac{2(1+x)}{x+1}$.')]))

L.append(dict(id='btc6', chap=6, title='Bài tập cuối chương VI', model='fraction',
goals=['Tổng hợp Chương VI.'], theory=[], mistakes=[], examples=[],
ex=[
dict(t='mc', q=r'Điều kiện xác định của $\dfrac{x}{x^2-x}$ là', c=[r'$x\ne0$',r'$x\ne1$',r'$x\ne0;\ x\ne1$',r'$x\ne-1$'], a=2, e=r'$x(x-1)\ne0$.'),
dict(t='num', q=r'Rút gọn $\dfrac{x^2-6x+9}{x-3}$ rồi tính tại $x=10$.', a=7, e=r'$=x-3$.'),
dict(t='num', q=r'Tính $\dfrac{x^2}{x-1}-\dfrac{1}{x-1}$ tại $x=2{,}5$.', a=3.5, e=r'$=x+1$.'),
dict(t='num', q=r'Tính $\dfrac{x^2-4}{3x}\cdot\dfrac{6x}{x+2}$ tại $x=5$.', a=6, e=r'$=2(x-2)$.'),
dict(t='tf', q=r'$\dfrac{x+5}{x+7}=\dfrac57$ với mọi $x\ne-7$.', a=False, e=r'Không được "rút gọn" số hạng $x$.'),
dict(t='num', q=r'Có bao nhiêu số nguyên dương $x$ để $\dfrac{6}{x+1}$ là số nguyên?', a=3, e=r'$x+1\in\{2;3;6\}$ nên $x\in\{1;2;5\}$.'),
dict(t='mc', q=r'$\dfrac{1}{x}-\dfrac{1}{x+1}=$', c=[r'$\dfrac{1}{x(x+1)}$',r'$\dfrac{-1}{x(x+1)}$',r'$\dfrac{2x+1}{x(x+1)}$','$0$'], a=0, e=r'$\dfrac{x+1-x}{x(x+1)}$.')]))
