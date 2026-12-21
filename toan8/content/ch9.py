# Chương IX. Tam giác đồng dạng
L = []
L.append(dict(id='b33', chap=9, title='Bài 33. Hai tam giác đồng dạng', model='similar',
goals=['Mô tả định nghĩa hai tam giác đồng dạng, tỉ số đồng dạng.', 'Nhận biết định lí về đường thẳng song song tạo tam giác đồng dạng.'],
theory=[
r'<div class="box">$\triangle A^\prime B^\prime C^\prime\backsim\triangle ABC$ nếu $$\hat A^\prime=\hat A,\ \hat B^\prime=\hat B,\ \hat C^\prime=\hat C\quad\text{và}\quad\frac{A^\prime B^\prime}{AB}=\frac{B^\prime C^\prime}{BC}=\frac{C^\prime A^\prime}{CA}=k.$$ $k$ là <b>tỉ số đồng dạng</b>.</div>',
r'<p>Tính chất: mỗi tam giác đồng dạng với chính nó; nếu $\triangle A^\prime B^\prime C^\prime\backsim\triangle ABC$ theo tỉ số $k$ thì $\triangle ABC\backsim\triangle A^\prime B^\prime C^\prime$ theo tỉ số $\dfrac1k$; tính chất bắc cầu.</p>',
r'<p><b>Định lí:</b> nếu một đường thẳng cắt hai cạnh của tam giác và song song với cạnh còn lại thì nó tạo thành một tam giác mới đồng dạng với tam giác đã cho.</p>',
r'<p>Tỉ số chu vi của hai tam giác đồng dạng bằng tỉ số đồng dạng $k$.</p>'],
mistakes=['Viết sai thứ tự đỉnh tương ứng khi kí hiệu đồng dạng.'],
examples=[
dict(q=r'$\triangle A^\prime B^\prime C^\prime\backsim\triangle ABC$ với $k=\dfrac23$, $AB=9$. Tính $A^\prime B^\prime$.', a=r'$A^\prime B^\prime=\dfrac23\cdot9=6$.')],
ex=[
dict(t='num', q=r'$\triangle DEF\backsim\triangle ABC$, $DE=4$, $AB=10$, $BC=15$. Tính $EF$.', a=6, e=r'$k=0{,}4$.'),
dict(t='num', q=r'Hai tam giác đồng dạng theo tỉ số $3$. Chu vi tam giác nhỏ là $12$ cm. Chu vi tam giác lớn (cm)?', a=36, e='Tỉ số chu vi bằng $k$.'),
dict(t='mc', q=r'Nếu $\triangle MNP\backsim\triangle ABC$ thì', c=[r'$\hat M=\hat B$',r'$\hat N=\hat B$',r'$\dfrac{MN}{BC}=\dfrac{NP}{AB}$',r'$\hat P=\hat A$'], a=1, e='Đỉnh tương ứng theo thứ tự.'),
dict(t='tf', q='Hai tam giác bằng nhau thì đồng dạng với tỉ số 1.', a=True, e='Đúng.'),
dict(t='num', q=r'$MN\parallel BC$ ($M\in AB, N\in AC$), $AM=2$, $MB=4$, $BC=9$. Tính $MN$.', a=3, e=r'$\triangle AMN\backsim\triangle ABC$, $k=\dfrac26$.')]))

L.append(dict(id='b34', chap=9, title='Bài 34. Ba trường hợp đồng dạng của hai tam giác', model='similar',
goals=['Giải thích các trường hợp đồng dạng c.c.c, c.g.c, g.g.'],
theory=[
r'<div class="box"><b>c.c.c:</b> ba cạnh tỉ lệ $\dfrac{A^\prime B^\prime}{AB}=\dfrac{B^\prime C^\prime}{BC}=\dfrac{C^\prime A^\prime}{CA}$.<br><b>c.g.c:</b> hai cạnh tỉ lệ và góc xen giữa bằng nhau: $\dfrac{A^\prime B^\prime}{AB}=\dfrac{A^\prime C^\prime}{AC}$, $\hat A^\prime=\hat A$.<br><b>g.g:</b> hai góc bằng nhau: $\hat A^\prime=\hat A$, $\hat B^\prime=\hat B$.</div>',
r'<p>Trường hợp g.g thường dùng nhất vì chỉ cần hai cặp góc bằng nhau.</p>'],
mistakes=['Dùng c.g.c với góc không xen giữa hai cạnh.'],
examples=[
dict(q=r'$\triangle ABC$ có $AB=4, BC=6, CA=8$; $\triangle DEF$ có $DE=6, EF=9, FD=12$. Hai tam giác có đồng dạng?', a=r'$\dfrac64=\dfrac96=\dfrac{12}8=1{,}5$: đồng dạng (c.c.c).')],
ex=[
dict(t='mc', q='Hai tam giác có hai cặp góc bằng nhau thì đồng dạng theo trường hợp', c=['c.c.c','c.g.c','g.g','không đồng dạng'], a=2, e='g.g.'),
dict(t='tf', q=r'Tam giác có cạnh $3,4,5$ và tam giác có cạnh $6,8,10$ đồng dạng.', a=True, e='Tỉ số $2$.'),
dict(t='num', q=r'$\triangle ABC\backsim\triangle DEF$ (g.g), $AB=5$, $DE=15$, $AC=7$. Tính $DF$.', a=21, e=r'$k=3$.'),
dict(t='num', q=r'$\triangle ABC$ có $\hat A=50^\circ,\hat B=70^\circ$; $\triangle MNP$ có $\hat M=50^\circ,\hat P=60^\circ$. Tính $\hat N$ (độ).', a=70, e='Và hai tam giác đồng dạng (g.g).'),
dict(t='mc', q=r'Cặp tam giác nào đồng dạng?', c=[r'$2,3,4$ và $4,6,9$',r'$2,3,4$ và $6,9,12$',r'$2,3,4$ và $3,4,5$',r'$2,3,4$ và $4,5,6$'], a=1, e='Tỉ số đều bằng 3.')]))

L.append(dict(id='ltc9a', chap=9, title='Luyện tập chung (Bài 33–34)', model='similar',
goals=['Ôn chứng minh đồng dạng.'], theory=[], mistakes=[], examples=[
dict(q=r'Cho $\triangle ABC$, $AB=8$, $AC=12$; $D\in AB$, $AD=6$; $E\in AC$, $AE=4$. Chứng minh $\triangle AED\backsim\triangle ABC$.', a=r'$\dfrac{AE}{AB}=\dfrac48=\dfrac12$, $\dfrac{AD}{AC}=\dfrac6{12}=\dfrac12$, góc $A$ chung: c.g.c.')],
ex=[
dict(t='num', q=r'Hai tam giác đồng dạng có cạnh tương ứng $6$ và $9$. Cạnh $8$ của tam giác nhỏ tương ứng cạnh nào của tam giác lớn?', a=12, e=r'$k=1{,}5$.'),
dict(t='num', q=r'$\triangle ABC\backsim\triangle A^\prime B^\prime C^\prime$, $AB=3$, $A^\prime B^\prime=4{,}5$, chu vi $ABC$ là $14$. Chu vi $A^\prime B^\prime C^\prime$?', a=21, e=r'$14\cdot1{,}5$.'),
dict(t='tf', q='Hai tam giác đều bất kì luôn đồng dạng.', a=True, e='Các góc đều $60^\circ$.')]))

L.append(dict(id='b35', chap=9, title='Bài 35. Định lí Pythagore và ứng dụng', model='pythagoras',
goals=['Giải thích định lí Pythagore (thuận, đảo).', 'Tính độ dài đoạn thẳng; giải bài toán thực tiễn.'],
theory=[
r'<div class="box"><b>Định lí Pythagore.</b> Trong tam giác vuông, bình phương cạnh huyền bằng tổng bình phương hai cạnh góc vuông: $\triangle ABC$ vuông tại $A$ ⇒ $$BC^2=AB^2+AC^2.$$</div>',
r'<div class="box"><b>Đảo.</b> Nếu $BC^2=AB^2+AC^2$ thì $\triangle ABC$ vuông tại $A$.</div>',
r'<p>Bộ ba Pythagore quen thuộc: $(3;4;5)$, $(5;12;13)$, $(8;15;17)$, $(7;24;25)$.</p>'],
mistakes=['Cộng bình phương cạnh huyền với cạnh góc vuông.', 'Kiểm tra tam giác vuông nhưng không lấy cạnh lớn nhất làm cạnh huyền.'],
examples=[
dict(q=r'Một chiếc thang dài $5$ m dựa vào tường, chân thang cách tường $3$ m. Đầu thang cao bao nhiêu?', a=r'$\sqrt{5^2-3^2}=4$ m.'),
dict(q=r'Tam giác có ba cạnh $9, 12, 15$ có vuông không?', a=r'$9^2+12^2=81+144=225=15^2$: vuông.')],
ex=[
dict(t='num', q=r'Tam giác vuông có hai cạnh góc vuông $6$ và $8$. Cạnh huyền?', a=10, e=r'$\sqrt{100}$.'),
dict(t='num', q=r'Tam giác vuông có cạnh huyền $13$, một cạnh góc vuông $5$. Cạnh còn lại?', a=12, e=r'$\sqrt{169-25}$.'),
dict(t='tf', q=r'Tam giác có cạnh $4, 5, 6$ là tam giác vuông.', a=False, e=r'$16+25=41\ne36$.'),
dict(t='num', q=r'Màn hình TV có chiều rộng $48$ cm, chiều cao $36$ cm. Đường chéo (cm)?', a=60, e=r'$\sqrt{2304+1296}=60$.'),
dict(t='num', q=r'Hình vuông cạnh $1$. Đường chéo (2 chữ số thập phân)?', a=1.41, tol=0.01, e=r'$\sqrt2\approx1{,}41$.')]))

L.append(dict(id='b36', chap=9, title='Bài 36. Các trường hợp đồng dạng của hai tam giác vuông', model='similar',
goals=['Giải thích các trường hợp đồng dạng của tam giác vuông.'],
theory=[
r'<div class="box">Hai tam giác vuông đồng dạng nếu:<br>• có một góc nhọn bằng nhau; hoặc<br>• hai cạnh góc vuông tỉ lệ; hoặc<br>• cạnh huyền và một cạnh góc vuông tỉ lệ.</div>',
r'<p>Hệ quả: tỉ số hai đường cao tương ứng bằng $k$; tỉ số diện tích bằng $k^2$.</p>',
r'<p><i>Hệ thức quen thuộc:</i> $\triangle ABC$ vuông tại $A$, đường cao $AH$: $AB^2=BH\cdot BC$, $AC^2=CH\cdot BC$, $AH^2=BH\cdot CH$.</p>'],
mistakes=['Quên tỉ số diện tích là $k^2$, không phải $k$.'],
examples=[
dict(q=r'$\triangle ABC$ vuông tại $A$, đường cao $AH$, $BH=4$, $CH=9$. Tính $AH$.', a=r'$\triangle HBA\backsim\triangle HAC$ ⇒ $AH^2=BH\cdot CH=36$, $AH=6$.')],
ex=[
dict(t='num', q=r'Hai tam giác vuông đồng dạng tỉ số $2$. Diện tích tam giác nhỏ là $5$. Diện tích tam giác lớn?', a=20, e=r'$5\cdot2^2$.'),
dict(t='num', q=r'$\triangle ABC$ vuông tại $A$, đường cao $AH$, $BH=2$, $HC=8$. Tính $AH$.', a=4, e=r'$\sqrt{16}$.'),
dict(t='num', q=r'$\triangle ABC$ vuông tại $A$, đường cao $AH$, $BH=3$, $BC=12$. Tính $AB$.', a=6, e=r'$AB^2=3\cdot12=36$.'),
dict(t='tf', q='Hai tam giác vuông cân luôn đồng dạng.', a=True, e=r'Cùng có góc nhọn $45^\circ$.')]))

L.append(dict(id='b37', chap=9, title='Bài 37. Hình đồng dạng', model='homothety',
goals=['Nhận biết hình đồng dạng phối cảnh (vị tự), hình đồng dạng qua hình ảnh cụ thể.'],
theory=[
r'<p><b>Hình đồng dạng phối cảnh</b> (hình vị tự): hình $H^\prime$ là hình vị tự của $H$ với tâm $O$, tỉ số $k>0$ nếu với mỗi điểm $M$ thuộc $H$, điểm $M^\prime$ thuộc tia $OM$ và $OM^\prime=k\cdot OM$.</p>',
r'<div class="box">Hình $H$ được gọi là <b>đồng dạng</b> với hình $H^\prime$ nếu có hình $H_1$ bằng $H^\prime$ và là hình đồng dạng phối cảnh của $H$.</div>',
r'<p>Ví dụ trong thực tế: ảnh phóng to/thu nhỏ, bản đồ, mô hình. Hai đường tròn bất kì, hai hình vuông bất kì luôn đồng dạng.</p>'],
mistakes=['Cho rằng hai hình chữ nhật bất kì luôn đồng dạng.'],
examples=[
dict(q='Bản đồ tỉ lệ $1:50\\,000$. Đoạn $4$ cm trên bản đồ ứng với bao nhiêu km thực tế?', a=r'$4\cdot50\,000=200\,000$ cm $=2$ km.')],
ex=[
dict(t='num', q=r'Vị tự tâm $O$ tỉ số $3$, $OM=2$. Tính $OM^\prime$.', a=6, e=r'$3\cdot2$.'),
dict(t='mc', q='Cặp hình nào luôn đồng dạng?', c=['Hai hình chữ nhật','Hai hình thoi','Hai hình vuông','Hai tam giác cân'], a=2, e='Cùng hình dạng, chỉ khác kích thước.'),
dict(t='num', q=r'Ảnh $4\times6$ cm phóng to thành chiều rộng $12$ cm. Chiều dài mới (cm)?', a=18, e=r'$k=3$.'),
dict(t='num', q=r'Bản đồ tỉ lệ $1:100\,000$, đoạn $3{,}5$ cm ứng với bao nhiêu km?', a=3.5, e=r'$350\,000$ cm.')]))

L.append(dict(id='ltc9b', chap=9, title='Luyện tập chung (Bài 35–37)', model='pythagoras',
goals=['Ôn Pythagore và đồng dạng tam giác vuông.'], theory=[], mistakes=[], examples=[],
ex=[
dict(t='num', q=r'Cây cao $8$ m, bóng dài $6$ m. Khoảng cách từ đỉnh cây đến đầu bóng (m)?', a=10, e=r'$\sqrt{64+36}$.'),
dict(t='num', q=r'Người cao $1{,}5$ m có bóng $2$ m; cột cờ có bóng $12$ m. Cột cao (m)?', a=9, e=r'$12\cdot0{,}75$.'),
dict(t='num', q=r'Tam giác vuông cân có cạnh góc vuông $5$. Bình phương cạnh huyền?', a=50, e=r'$25+25$.'),
dict(t='tf', q=r'Tam giác cạnh $8,15,17$ vuông.', a=True, e=r'$64+225=289$.')]))

L.append(dict(id='btc9', chap=9, title='Bài tập cuối chương IX', model='similar',
goals=['Tổng hợp Chương IX.'], theory=[], mistakes=[], examples=[],
ex=[
dict(t='num', q=r'$\triangle ABC\backsim\triangle DEF$, $k=\dfrac{AB}{DE}=\dfrac23$, $S_{DEF}=45$. Tính $S_{ABC}$.', a=20, e=r'$45\cdot\dfrac49$.'),
dict(t='num', q=r'Hình chữ nhật có cạnh $9$ và $12$. Đường chéo?', a=15, e=r'$\sqrt{225}$.'),
dict(t='num', q=r'$\triangle ABC$ vuông tại $A$, $AB=6$, $AC=8$, đường cao $AH$. Tính $AH$ (số thập phân).', a=4.8, e=r'$AH=\dfrac{AB\cdot AC}{BC}=\dfrac{48}{10}$.'),
dict(t='mc', q='Hai tam giác vuông có một góc nhọn bằng nhau thì', c=['bằng nhau','đồng dạng','không đồng dạng','chưa kết luận được'], a=1, e='Trường hợp g.g.'),
dict(t='num', q=r'Thang dài $6{,}5$ m, đặt chân cách tường $2{,}5$ m. Đầu thang cao (m)?', a=6, e=r'$\sqrt{42{,}25-6{,}25}=6$.')]))
