# Chương IV. Định lí Thalès
L = []
L.append(dict(id='b15', chap=4, title='Bài 15. Định lí Thalès trong tam giác', model='thales',
goals=[r'Giải thích định lí Thalès trong tam giác (thuận và đảo).', r'Tính độ dài đoạn thẳng bằng định lí Thalès; giải quyết bài toán thực tiễn.'],
theory=[
r'<p><b>Tỉ số của hai đoạn thẳng</b> là tỉ số độ dài của chúng (cùng đơn vị đo). Hai đoạn $AB, CD$ gọi là <b>tỉ lệ</b> với hai đoạn $A^\prime B^\prime, C^\prime D^\prime$ nếu $\dfrac{AB}{CD}=\dfrac{A^\prime B^\prime}{C^\prime D^\prime}$.</p>',
r'<div class="box"><b>Định lí Thalès.</b> Nếu một đường thẳng song song với một cạnh của tam giác và cắt hai cạnh còn lại thì nó định ra trên hai cạnh đó những đoạn thẳng tương ứng tỉ lệ.<br>$\triangle ABC$, $DE\parallel BC$ ($D\in AB$, $E\in AC$): $$\frac{AD}{AB}=\frac{AE}{AC},\quad \frac{AD}{DB}=\frac{AE}{EC},\quad \frac{DB}{AB}=\frac{EC}{AC}.$$</div>',
r'<div class="box"><b>Định lí Thalès đảo.</b> Nếu một đường thẳng cắt hai cạnh của tam giác và định ra trên hai cạnh này những đoạn thẳng tương ứng tỉ lệ thì đường thẳng đó song song với cạnh còn lại.</div>',
r'<p><b>Hệ quả:</b> nếu $DE\parallel BC$ thì $\dfrac{AD}{AB}=\dfrac{AE}{AC}=\dfrac{DE}{BC}$ (ba cạnh của $\triangle ADE$ tỉ lệ với ba cạnh của $\triangle ABC$).</p>'],
mistakes=[r'Viết sai tỉ số kiểu $\dfrac{AD}{DB}=\dfrac{DE}{BC}$ (sai! tỉ số với $DE$ phải dùng $\dfrac{AD}{AB}$).', 'Đổi đơn vị không thống nhất khi lập tỉ số.'],
examples=[
dict(q=r'$\triangle ABC$, $DE\parallel BC$, $AD=4$, $DB=6$, $AE=5$. Tính $EC$.', a=r'$\dfrac{AD}{DB}=\dfrac{AE}{EC}\Rightarrow EC=\dfrac{6\cdot5}{4}=7{,}5$.'),
dict(q=r'Một cột cao $2$ m có bóng dài $1{,}5$ m; cùng lúc, bóng một cây dài $6$ m. Cây cao bao nhiêu?', a=r'Tia nắng song song tạo hai tam giác có cạnh tỉ lệ: $\dfrac{h}{2}=\dfrac{6}{1{,}5}\Rightarrow h=8$ m.')],
ex=[
dict(t='num', q=r'$DE\parallel BC$, $AD=3$, $AB=9$, $AC=12$. Tính $AE$.', a=4, e=r'$AE=\dfrac{3}{9}\cdot12=4$.'),
dict(t='num', q=r'$DE\parallel BC$, $AD=2$, $DB=3$, $BC=10$. Tính $DE$.', a=4, e=r'$\dfrac{DE}{BC}=\dfrac{AD}{AB}=\dfrac25$, $DE=4$.'),
dict(t='num', q=r'Tỉ số của đoạn $AB=30$ cm và $CD=1{,}2$ m là bao nhiêu? (nhập số thập phân)', a=0.25, e=r'$1{,}2$ m $=120$ cm; $30:120=0{,}25$.'),
dict(t='tf', q=r'$AD=2, DB=4, AE=3, EC=6$ thì $DE\parallel BC$.', a=True, e=r'$\dfrac{2}{4}=\dfrac{3}{6}$, theo Thalès đảo.'),
dict(t='mc', q=r'Với $DE\parallel BC$, tỉ số nào bằng $\dfrac{DE}{BC}$?', c=[r'$\dfrac{AD}{DB}$',r'$\dfrac{AD}{AB}$',r'$\dfrac{DB}{AB}$',r'$\dfrac{AE}{EC}$'], a=1, e='Hệ quả Thalès.'),
dict(t='num', q=r'Bóng của cọc $1$ m dài $0{,}8$ m, bóng tòa nhà dài $20$ m. Tòa nhà cao bao nhiêu m?', a=25, e=r'$h=20\cdot\dfrac{1}{0{,}8}=25$.')]))

L.append(dict(id='b16', chap=4, title='Bài 16. Đường trung bình của tam giác', model='midline',
goals=['Giải thích tính chất đường trung bình của tam giác.'],
theory=[
r'<p><b>Đường trung bình</b> của tam giác là đoạn thẳng nối trung điểm hai cạnh của tam giác. Mỗi tam giác có ba đường trung bình.</p>',
r'<div class="box"><b>Định lí.</b> Đường trung bình của tam giác thì song song với cạnh thứ ba và bằng nửa cạnh đó: $$MN\parallel BC,\quad MN=\frac{BC}{2}.$$</div>',
r'<p><b>Nhận biết:</b> đường thẳng đi qua trung điểm một cạnh và song song với cạnh thứ hai thì đi qua trung điểm cạnh thứ ba.</p>',
r'<p><i>Hệ quả:</i> ba đường trung bình chia tam giác thành bốn tam giác bằng nhau; chu vi tam giác tạo bởi ba đường trung bình bằng nửa chu vi tam giác ban đầu.</p>'],
mistakes=['Nhầm đường trung bình với đường trung tuyến (trung tuyến nối đỉnh với trung điểm cạnh đối).'],
examples=[
dict(q=r'$\triangle ABC$ có $BC=14$ cm; $M,N$ là trung điểm $AB, AC$. Tính $MN$.', a=r'$MN=14:2=7$ cm.'),
dict(q=r'Để đo khoảng cách $BC$ bị vật cản, người ta chọn $A$, đo $MN=25$ m với $M,N$ là trung điểm $AB,AC$. Tính $BC$.', a=r'$BC=2MN=50$ m.')],
ex=[
dict(t='num', q=r'Đường trung bình song song với cạnh $BC=18$ cm dài bao nhiêu cm?', a=9, e='Bằng nửa cạnh.'),
dict(t='num', q=r'Tam giác có ba cạnh $6, 8, 10$ cm. Chu vi tam giác tạo bởi ba đường trung bình là bao nhiêu cm?', a=12, e=r'Nửa chu vi $24:2=12$.'),
dict(t='tf', q='Đường trung bình của tam giác nối một đỉnh với trung điểm cạnh đối diện.', a=False, e='Đó là đường trung tuyến.'),
dict(t='num', q=r'$M,N$ là trung điểm $AB,AC$, $MN=3{,}5$ cm. Tính $BC$ (cm).', a=7, e=r'$BC=2MN$.'),
dict(t='mc', q='Một tam giác có bao nhiêu đường trung bình?', c=['1','2','3','6'], a=2, e='Mỗi cặp cạnh cho một đường trung bình.')]))

L.append(dict(id='b17', chap=4, title='Bài 17. Tính chất đường phân giác của tam giác', model='bisector',
goals=['Giải thích tính chất đường phân giác trong của tam giác.'],
theory=[
r'<div class="box"><b>Định lí.</b> Trong tam giác, đường phân giác của một góc chia cạnh đối diện thành hai đoạn thẳng tỉ lệ với hai cạnh kề hai đoạn ấy.<br>$AD$ là phân giác của $\hat A$ ($D\in BC$): $$\frac{DB}{DC}=\frac{AB}{AC}.$$</div>',
r'<p><i>Gợi ý chứng minh:</i> qua $B$ kẻ đường thẳng song song $AC$, cắt $AD$ tại $E$; $\triangle ABE$ cân tại $B$ nên $BE=AB$, rồi dùng hệ quả Thalès.</p>',
r'<p>Từ $\dfrac{DB}{DC}=\dfrac{AB}{AC}$ suy ra $DB=\dfrac{AB}{AB+AC}\cdot BC$.</p>'],
mistakes=[r'Viết ngược tỉ số: $\dfrac{DB}{DC}=\dfrac{AC}{AB}$.'],
examples=[
dict(q=r'$\triangle ABC$: $AB=6$, $AC=9$, $BC=10$; $AD$ là phân giác. Tính $DB, DC$.', a=r'$\dfrac{DB}{DC}=\dfrac{6}{9}=\dfrac23$; $DB=\dfrac{2}{5}\cdot10=4$, $DC=6$.')],
ex=[
dict(t='num', q=r'$AD$ phân giác, $AB=4$, $AC=6$, $DB=2$. Tính $DC$.', a=3, e=r'$DC=DB\cdot\dfrac{AC}{AB}=3$.'),
dict(t='num', q=r'$AB=5$, $AC=7$, $BC=6$, $AD$ phân giác. Tính $DB$.', a=2.5, e=r'$DB=\dfrac{5}{12}\cdot6=2{,}5$.'),
dict(t='tf', q='Trong tam giác cân tại $A$, phân giác góc $A$ chia $BC$ thành hai đoạn bằng nhau.', a=True, e=r'$AB=AC$ nên $DB=DC$.'),
dict(t='mc', q=r'$AD$ là phân giác góc $A$ của $\triangle ABC$. Đẳng thức đúng là', c=[r'$\dfrac{DB}{DC}=\dfrac{AC}{AB}$',r'$\dfrac{DB}{DC}=\dfrac{AB}{AC}$',r'$\dfrac{DB}{AB}=\dfrac{AC}{DC}$',r'$DB=DC$'], a=1, e='Tính chất đường phân giác.'),
dict(t='num', q=r'Tam giác vuông tại $A$ có $AB=3$, $AC=4$; phân giác $AD$. Tính $DC$ (số thập phân, 2 chữ số).', a=2.86, tol=0.01, e=r'$BC=5$, $DC=\dfrac{4}{7}\cdot5\approx2{,}86$.')]))

L.append(dict(id='ltc4', chap=4, title='Luyện tập chung (Chương IV)', model='thales',
goals=['Vận dụng Thalès, đường trung bình, phân giác.'], theory=[r'<p>Ba công cụ của chương: Thalès ($DE\parallel BC$), đường trung bình ($MN=\tfrac12 BC$), phân giác ($\tfrac{DB}{DC}=\tfrac{AB}{AC}$).</p>'],
mistakes=[], examples=[
dict(q=r'Hình thang $ABCD$ ($AB\parallel CD$), $AB=4$, $CD=10$. $M,N$ là trung điểm $AD, BC$. Tính $MN$.', a=r'Gọi $I$ là trung điểm $AC$. $MI$ là đường trung bình $\triangle ACD$: $MI=5$; $IN$ là đường trung bình $\triangle ABC$: $IN=2$. $M,I,N$ thẳng hàng nên $MN=7=\dfrac{4+10}{2}$.')],
ex=[
dict(t='num', q=r'Hình thang có hai đáy $6$ và $14$. Đoạn nối trung điểm hai cạnh bên dài bao nhiêu?', a=10, e=r'$(6+14):2=10$.'),
dict(t='num', q=r'$DE\parallel BC$, $AD=5$, $DB=10$, $DE=4$. Tính $BC$.', a=12, e=r'$\dfrac{DE}{BC}=\dfrac{5}{15}$ ⇒ $BC=12$.'),
dict(t='num', q=r'$AD$ phân giác, $DB:DC=3:5$, $AC=15$. Tính $AB$.', a=9, e=r'$AB=15\cdot\dfrac35=9$.'),
dict(t='tf', q='Tứ giác nối trung điểm bốn cạnh của một tứ giác bất kì là hình bình hành.', a=True, e='Hai cạnh đối cùng song song và bằng nửa một đường chéo.')]))

L.append(dict(id='btc4', chap=4, title='Bài tập cuối chương IV', model='midline',
goals=['Tổng hợp Chương IV.'], theory=[], mistakes=[], examples=[],
ex=[
dict(t='num', q=r'$DE\parallel BC$, $AD=6$, $AB=15$, $AE=8$. Tính $AC$.', a=20, e=r'$AC=8\cdot\dfrac{15}{6}=20$.'),
dict(t='num', q=r'Tam giác đều cạnh $10$ cm. Chu vi tam giác tạo bởi ba đường trung bình (cm)?', a=15, e=r'Nửa của $30$.'),
dict(t='mc', q='Đường thẳng qua trung điểm một cạnh và song song cạnh thứ hai thì', c=['vuông góc cạnh thứ ba','đi qua trung điểm cạnh thứ ba','đi qua đỉnh đối diện','song song cạnh thứ ba'], a=1, e='Dấu hiệu đường trung bình.'),
dict(t='num', q=r'$AB=8$, $AC=12$, $BC=15$, $AD$ phân giác. Tính $DC$.', a=9, e=r'$DC=\dfrac{12}{20}\cdot15=9$.'),
dict(t='num', q=r'Người cao $1{,}6$ m đứng cách cột đèn $4$ m, bóng người dài $2$ m (đầu bóng trùng đầu bóng đèn chiếu). Cột đèn cao bao nhiêu m?', a=4.8, e=r'$\dfrac{h}{1{,}6}=\dfrac{4+2}{2}$ ⇒ $h=4{,}8$.'),
dict(t='tf', q=r'Nếu $\dfrac{AD}{AB}=\dfrac{AE}{AC}$ ($D\in AB$, $E\in AC$) thì $DE\parallel BC$.', a=True, e='Thalès đảo.')]))
