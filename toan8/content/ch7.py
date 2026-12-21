# Chương VII. Phương trình bậc nhất và hàm số bậc nhất
L = []
L.append(dict(id='b25', chap=7, title='Bài 25. Phương trình bậc nhất một ẩn', model='balance',
goals=['Nhận biết phương trình bậc nhất một ẩn.', 'Giải phương trình bậc nhất và phương trình đưa được về dạng $ax+b=0$.'],
theory=[
r'<p>Phương trình một ẩn $x$ có dạng $A(x)=B(x)$. Số $x_0$ là <b>nghiệm</b> nếu $A(x_0)=B(x_0)$. Giải phương trình là tìm tất cả các nghiệm.</p>',
r'<div class="box"><b>Phương trình bậc nhất một ẩn:</b> $ax+b=0$ với $a\ne0$. Nghiệm duy nhất: $$x=-\frac ba.$$</div>',
r'<p><b>Hai quy tắc biến đổi:</b><br>• <i>Chuyển vế:</i> chuyển một hạng tử sang vế kia thì đổi dấu hạng tử đó.<br>• <i>Nhân (chia):</i> nhân hoặc chia cả hai vế với cùng một số khác $0$.</p>',
r'<p><b>Phương trình đưa về dạng $ax+b=0$:</b> bỏ ngoặc, quy đồng khử mẫu, chuyển các hạng tử chứa ẩn sang một vế, thu gọn rồi giải.</p>'],
mistakes=['Chuyển vế nhưng quên đổi dấu.', 'Khử mẫu nhưng quên nhân các hạng tử không có mẫu.'],
examples=[
dict(q=r'Giải $3x-7=2x+5$.', a=r'$3x-2x=5+7\Rightarrow x=12$.'),
dict(q=r'Giải $\dfrac{x-1}{2}-\dfrac{x}{3}=1$.', a=r'Nhân hai vế với $6$: $3(x-1)-2x=6\Rightarrow x-3=6\Rightarrow x=9$.')],
ex=[
dict(t='num', q=r'Giải $2x+6=0$. $x=$', a=-3, e=r'$x=-6:2$.'),
dict(t='num', q=r'Giải $5x-3=2x+9$. $x=$', a=4, e=r'$3x=12$.'),
dict(t='num', q=r'Giải $3(x-2)=x+4$. $x=$', a=5, e=r'$3x-6=x+4\Rightarrow 2x=10$.'),
dict(t='num', q=r'Giải $\dfrac{x}{2}+\dfrac{x}{3}=10$. $x=$', a=12, e=r'$3x+2x=60$.'),
dict(t='mc', q='Phương trình nào là phương trình bậc nhất một ẩn?', c=[r'$x^2-1=0$',r'$0x+3=0$',r'$\dfrac1x+2=0$',r'$-2x+5=0$'], a=3, e=r'Dạng $ax+b=0$, $a\ne0$.'),
dict(t='tf', q=r'$x=2$ là nghiệm của $4x-1=7$.', a=True, e=r'$4\cdot2-1=7$.')]))

L.append(dict(id='b26', chap=7, title='Bài 26. Giải bài toán bằng cách lập phương trình', model='balance',
goals=['Giải bài toán thực tiễn bằng cách lập phương trình bậc nhất.'],
theory=[
r'<div class="box"><b>Các bước:</b><br>1) Chọn ẩn, đặt đơn vị và điều kiện cho ẩn.<br>2) Biểu diễn các đại lượng chưa biết qua ẩn; lập phương trình.<br>3) Giải phương trình.<br>4) Đối chiếu điều kiện, kết luận.</div>',
r'<p>Các dạng hay gặp: chuyển động ($s=v\cdot t$), năng suất (khối lượng $=$ năng suất $\times$ thời gian), phần trăm, số học (tìm số), hình học (chu vi, diện tích).</p>'],
mistakes=['Không đặt điều kiện cho ẩn rồi nhận nghiệm vô lí (số người âm, số không nguyên).'],
examples=[
dict(q=r'Một ô tô đi từ A đến B với vận tốc $50$ km/h, lúc về $40$ km/h, tổng thời gian $9$ giờ. Tính quãng đường AB.',
     a=r'Gọi $x$ (km) là AB, $x>0$. $\dfrac{x}{50}+\dfrac{x}{40}=9\Rightarrow 4x+5x=1800\Rightarrow x=200$ km.')],
ex=[
dict(t='num', q=r'Tổng hai số là $50$, số này gấp $4$ lần số kia. Số nhỏ là?', a=10, e=r'$x+4x=50$.'),
dict(t='num', q=r'Chu vi hình chữ nhật $60$ m, chiều dài hơn chiều rộng $6$ m. Chiều rộng (m)?', a=12, e=r'$2(x+x+6)=60$.'),
dict(t='num', q=r'Giá sau khi giảm $20\%$ là $240$ nghìn. Giá gốc (nghìn đồng)?', a=300, e=r'$0{,}8x=240$.'),
dict(t='num', q=r'Năm nay mẹ $40$ tuổi, con $10$ tuổi. Sau bao nhiêu năm tuổi mẹ gấp $3$ lần tuổi con?', a=5, e=r'$40+x=3(10+x)$.'),
dict(t='num', q=r'Xe đạp đi $12$ km/h, sau $1$ giờ xe máy đuổi theo với $36$ km/h. Sau bao lâu (giờ) xe máy đuổi kịp? (số thập phân)', a=0.5, e=r'$36t=12(t+1)\Rightarrow t=0{,}5$.')]))

L.append(dict(id='ltc7a', chap=7, title='Luyện tập chung (Bài 25–26)', model='balance',
goals=['Ôn giải phương trình và bài toán lập phương trình.'], theory=[], mistakes=[], examples=[],
ex=[
dict(t='num', q=r'Giải $2(x+1)-3(x-2)=5$. $x=$', a=3, e=r'$-x+8=5$.'),
dict(t='num', q=r'Giải $\dfrac{2x+1}{3}=\dfrac{x+2}{2}$. $x=$', a=4, e=r'$4x+2=3x+6$.'),
dict(t='num', q=r'Ba số tự nhiên liên tiếp có tổng $72$. Số lớn nhất?', a=25, e=r'$3x+3=72$, $x=23$.'),
dict(t='num', q=r'Một lớp có $40$ HS, số nữ nhiều hơn số nam $4$. Số HS nam?', a=18, e=r'$2x+4=40$.')]))

L.append(dict(id='b27', chap=7, title='Bài 27. Khái niệm hàm số và đồ thị của hàm số', model='graph',
goals=['Nhận biết hàm số, giá trị của hàm số; mặt phẳng tọa độ, tọa độ một điểm; đồ thị hàm số.'],
theory=[
r'<p>Nếu đại lượng $y$ phụ thuộc vào đại lượng thay đổi $x$ sao cho với mỗi giá trị của $x$ ta luôn xác định được <b>chỉ một</b> giá trị tương ứng của $y$ thì $y$ là <b>hàm số</b> của $x$, $x$ là biến số. Kí hiệu $y=f(x)$.</p>',
r'<p><b>Mặt phẳng tọa độ</b> $Oxy$: trục hoành $Ox$, trục tung $Oy$, gốc $O$. Điểm $M$ có tọa độ $(x_0;y_0)$: $x_0$ là hoành độ, $y_0$ là tung độ.</p>',
r'<div class="box"><b>Đồ thị</b> của hàm số $y=f(x)$ là tập hợp tất cả các điểm $(x;f(x))$ trên mặt phẳng tọa độ.</div>'],
mistakes=['Đọc ngược tọa độ $(y;x)$.', 'Cho rằng bảng có một $x$ ứng với hai $y$ vẫn là hàm số.'],
examples=[
dict(q=r'Cho $f(x)=2x^2-1$. Tính $f(-2)$.', a=r'$f(-2)=2\cdot4-1=7$.'),
dict(q=r'Điểm $A(2;-3)$ nằm ở góc phần tư nào?', a='Hoành độ dương, tung độ âm: góc phần tư IV.')],
ex=[
dict(t='num', q=r'Cho $f(x)=3x-5$. Tính $f(4)$.', a=7, e=r'$12-5$.'),
dict(t='num', q=r'Cho $f(x)=x^2+1$. Tính $f(-3)$.', a=10, e=r'$9+1$.'),
dict(t='mc', q=r'Điểm $(-1;4)$ thuộc góc phần tư', c=['I','II','III','IV'], a=1, e='$x<0$, $y>0$.'),
dict(t='tf', q=r'Điểm $M(2;5)$ thuộc đồ thị hàm số $y=2x+1$.', a=True, e=r'$2\cdot2+1=5$.'),
dict(t='mc', q=r'Điểm nằm trên trục tung có hoành độ bằng', c=['$0$','$1$','tung độ','bất kì'], a=0, e='Trục $Oy$: $x=0$.')]))

L.append(dict(id='b28', chap=7, title='Bài 28. Hàm số bậc nhất và đồ thị của hàm số bậc nhất', model='graph',
goals=['Nhận biết hàm số bậc nhất $y=ax+b$ ($a\\ne0$).', 'Vẽ đồ thị hàm số bậc nhất.'],
theory=[
r'<div class="box"><b>Hàm số bậc nhất:</b> $y=ax+b$ với $a\ne0$.<br><b>Đồ thị</b> là một đường thẳng: cắt trục tung tại $(0;b)$; nếu $b\ne0$, cắt trục hoành tại $\left(-\dfrac ba;0\right)$. Khi $b=0$, đồ thị đi qua gốc tọa độ.</div>',
r'<p><b>Cách vẽ:</b> xác định hai điểm thuộc đồ thị (thường là giao với hai trục) rồi vẽ đường thẳng đi qua hai điểm đó.</p>',
r'<p>Hàm số bậc nhất đồng biến (tăng) khi $a>0$, nghịch biến (giảm) khi $a<0$.</p>'],
mistakes=[r'Coi $y=0x+3$ là hàm bậc nhất (cần $a\ne0$).', 'Tính sai giao điểm với trục hoành (cho $y=0$).'],
examples=[
dict(q=r'Vẽ đồ thị $y=2x-4$.', a=r'Cho $x=0\Rightarrow y=-4$: điểm $(0;-4)$. Cho $y=0\Rightarrow x=2$: điểm $(2;0)$. Nối hai điểm.')],
ex=[
dict(t='num', q=r'Đồ thị $y=3x+6$ cắt trục hoành tại điểm có hoành độ?', a=-2, e=r'$3x+6=0$.'),
dict(t='num', q=r'Đồ thị $y=-2x+7$ cắt trục tung tại điểm có tung độ?', a=7, e='$b=7$.'),
dict(t='mc', q='Hàm số nào là hàm số bậc nhất?', c=[r'$y=x^2$',r'$y=\dfrac{2}{x}$',r'$y=5-2x$',r'$y=0x+1$'], a=2, e=r'$a=-2\ne0$.'),
dict(t='num', q=r'Tìm $m$ để đồ thị $y=mx+1$ đi qua $A(2;7)$.', a=3, e=r'$7=2m+1$.'),
dict(t='tf', q=r'Đồ thị $y=-x$ đi qua gốc tọa độ.', a=True, e='$b=0$.')]))

L.append(dict(id='b29', chap=7, title='Bài 29. Hệ số góc của đường thẳng', model='slope',
goals=['Nhận biết hệ số góc; quan hệ giữa hệ số góc và góc tạo với $Ox$; hai đường thẳng song song, cắt nhau.'],
theory=[
r'<p>Với $y=ax+b$ ($a\ne0$), $a$ gọi là <b>hệ số góc</b> của đường thẳng. Gọi $\alpha$ là góc tạo bởi đường thẳng và tia $Ox$: $a>0$ thì $\alpha$ nhọn, $a<0$ thì $\alpha$ tù; $a>0$ càng lớn thì $\alpha$ càng lớn.</p>',
r'<div class="box">Cho $d: y=ax+b$ và $d^\prime: y=a^\prime x+b^\prime$ ($a,a^\prime\ne0$):<br>• $d\parallel d^\prime\Leftrightarrow a=a^\prime,\ b\ne b^\prime$;<br>• $d\equiv d^\prime\Leftrightarrow a=a^\prime,\ b=b^\prime$;<br>• $d$ cắt $d^\prime\Leftrightarrow a\ne a^\prime$.</div>'],
mistakes=['Nhầm hệ số góc với tung độ gốc $b$.'],
examples=[
dict(q=r'Tìm $m$ để $y=(m-1)x+2$ song song với $y=3x-5$.', a=r'$m-1=3$ và $2\ne-5$, nên $m=4$.')],
ex=[
dict(t='num', q=r'Hệ số góc của $y=5-3x$?', a=-3, e='Hệ số của $x$.'),
dict(t='num', q=r'Tìm $m$ để $y=(2m+1)x-3$ song song với $y=5x+1$.', a=2, e=r'$2m+1=5$.'),
dict(t='mc', q=r'Đường thẳng nào tạo với $Ox$ góc tù?', c=[r'$y=2x+1$',r'$y=-x+3$',r'$y=0{,}5x$',r'$y=x-4$'], a=1, e=r'$a<0$.'),
dict(t='tf', q=r'Hai đường thẳng $y=2x+1$ và $y=-2x+1$ cắt nhau.', a=True, e=r'$2\ne-2$.'),
dict(t='mc', q=r'Trong $y=x$, $y=2x$, $y=3x$, đường nào tạo với $Ox$ góc lớn nhất?', c=[r'$y=x$',r'$y=2x$',r'$y=3x$','bằng nhau'], a=2, e=r'$a>0$ lớn hơn thì góc lớn hơn.')]))

L.append(dict(id='ltc7b', chap=7, title='Luyện tập chung (Bài 27–29)', model='graph',
goals=['Ôn hàm số và đồ thị bậc nhất.'], theory=[], mistakes=[], examples=[
dict(q=r'Tìm giao điểm của $y=2x-1$ và $y=-x+5$.', a=r'$2x-1=-x+5\Rightarrow x=2$, $y=3$. Giao điểm $(2;3)$.')],
ex=[
dict(t='num', q=r'Hoành độ giao điểm của $y=3x-2$ và $y=x+4$?', a=3, e=r'$2x=6$.'),
dict(t='num', q=r'Đường thẳng đi qua $(0;2)$ và $(1;5)$ có hệ số góc?', a=3, e=r'$b=2$, $a+2=5$.'),
dict(t='num', q=r'Cước taxi: $y=12x+10$ (nghìn đồng, $x$ km). Đi $8$ km hết bao nhiêu nghìn?', a=106, e=r'$96+10$.'),
dict(t='mc', q=r'Đồ thị $y=-2x+4$ cắt hai trục tại', c=[r'$(0;4)$ và $(2;0)$',r'$(4;0)$ và $(0;2)$',r'$(0;-2)$ và $(4;0)$',r'$(0;4)$ và $(-2;0)$'], a=0, e='Cho $x=0$, $y=0$.')]))

L.append(dict(id='btc7', chap=7, title='Bài tập cuối chương VII', model='graph',
goals=['Tổng hợp Chương VII.'], theory=[], mistakes=[], examples=[],
ex=[
dict(t='num', q=r'Giải $4(x-1)-(x+2)=x+4$. $x=$', a=5, e=r'$3x-6=x+4\Rightarrow x=5$.'),
dict(t='num', q=r'Giải $\dfrac{x+3}{4}-\dfrac{x-1}{6}=1$. $x=$', a=1, e=r'$3(x+3)-2(x-1)=12\Rightarrow x+11=12\Rightarrow x=1$.'),
dict(t='num', q=r'Một bể có $200$ lít, mỗi phút bơm thêm $15$ lít. Sau bao nhiêu phút bể có $500$ lít?', a=20, e=r'$200+15x=500$.'),
dict(t='num', q=r'Tìm $a$ để đồ thị $y=ax-3$ đi qua $(2;5)$.', a=4, e=r'$5=2a-3$.'),
dict(t='mc', q=r'Đường thẳng song song với $y=-3x+2$ là', c=[r'$y=3x+2$',r'$y=-3x-1$',r'$y=2x-3$',r'$y=-3x+2$'], a=1, e=r'Cùng $a$, khác $b$.'),
dict(t='num', q=r'Hai xe khởi hành cùng lúc từ hai đầu quãng đường $180$ km, đi ngược chiều với vận tốc $40$ và $50$ km/h. Sau bao nhiêu giờ gặp nhau?', a=2, e=r'$90t=180$.')]))
