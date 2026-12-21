# Chương III. Tứ giác — nội dung tự soạn
L = []

L.append(dict(id='b10', chap=3, title='Bài 10. Tứ giác', model='quad',
goals=['Nhận biết tứ giác, tứ giác lồi, đỉnh, cạnh, đường chéo.',
       'Giải thích được định lí tổng các góc trong một tứ giác lồi bằng $360^\circ$.'],
theory=[
r'<p><b>Tứ giác</b> $ABCD$ là hình gồm bốn đoạn thẳng $AB, BC, CD, DA$, trong đó không có hai đoạn thẳng nào cùng nằm trên một đường thẳng.</p>',
r'<p><b>Tứ giác lồi</b> là tứ giác luôn nằm về một phía của đường thẳng chứa bất kì cạnh nào của nó. Từ nay, khi nói "tứ giác" mà không nói gì thêm, ta hiểu là tứ giác lồi.</p>',
r'<p>Hai cạnh kề nhau: $AB$ và $BC$; hai cạnh đối nhau: $AB$ và $CD$. Hai <b>đường chéo</b>: $AC$ và $BD$.</p>',
r'<div class="box"><b>Định lí.</b> Tổng các góc của một tứ giác bằng $360^\circ$: $$\hat A+\hat B+\hat C+\hat D=360^\circ.$$</div>',
r'<p><i>Vì sao?</i> Kẻ đường chéo $AC$ chia tứ giác thành hai tam giác $ABC$ và $ACD$. Tổng các góc của mỗi tam giác là $180^\circ$, nên tổng các góc của tứ giác là $2\cdot180^\circ=360^\circ$.</p>'],
mistakes=['Gọi tên tứ giác không theo thứ tự đỉnh liên tiếp (ví dụ viết $ACBD$ thay cho $ABCD$).',
          'Nhầm đường chéo ($AC$, $BD$) với cạnh.'],
examples=[
dict(q=r'Tứ giác $ABCD$ có $\hat A=110^\circ$, $\hat B=70^\circ$, $\hat C=95^\circ$. Tính $\hat D$.',
     a=r'$\hat D=360^\circ-(110^\circ+70^\circ+95^\circ)=360^\circ-275^\circ=85^\circ$.'),
dict(q=r'Tứ giác $MNPQ$ có $\hat M=\hat N=\hat P=\hat Q$. Tính mỗi góc.',
     a=r'Bốn góc bằng nhau, tổng là $360^\circ$ nên mỗi góc bằng $360^\circ:4=90^\circ$.')],
ex=[
dict(t='num', q=r'Tứ giác $ABCD$ có $\hat A=80^\circ,\ \hat B=100^\circ,\ \hat C=120^\circ$. Tính số đo $\hat D$ (độ).', a=60, e=r'$360-(80+100+120)=60$.'),
dict(t='mc', q='Một tứ giác có bao nhiêu đường chéo?', c=['1','2','3','4'], a=1, e='Mỗi đỉnh nối với đỉnh đối diện: $AC$ và $BD$.'),
dict(t='tf', q='Một tứ giác lồi có thể có cả bốn góc đều là góc tù.', a=False, e=r'Bốn góc tù thì tổng lớn hơn $4\cdot 90^\circ=360^\circ$, vô lí.'),
dict(t='num', q=r'Tứ giác có các góc tỉ lệ với $1:2:3:4$. Góc lớn nhất bằng bao nhiêu độ?', a=144, e=r'Tổng $10$ phần $=360^\circ$, một phần $36^\circ$, góc lớn nhất $4\cdot36^\circ=144^\circ$.'),
dict(t='mc', q=r'Trong tứ giác $ABCD$, cạnh đối của cạnh $BC$ là', c=['$AB$','$CD$','$DA$','$AC$'], a=2, e='Cạnh đối không có đỉnh chung: $BC$ và $DA$.'),
dict(t='num', q=r'Tứ giác $ABCD$ có $\hat A=\hat C=70^\circ$ và $\hat B=\hat D$. Tính $\hat B$ (độ).', a=110, e=r'$2\hat B=360-140=220$ nên $\hat B=110^\circ$.')]))

L.append(dict(id='b11', chap=3, title='Bài 11. Hình thang cân', model='trapezoid',
goals=['Nhận biết hình thang, hình thang vuông, hình thang cân.',
       'Giải thích tính chất về góc kề một đáy, cạnh bên, đường chéo của hình thang cân và dấu hiệu nhận biết.'],
theory=[
r'<p><b>Hình thang</b> là tứ giác có hai cạnh đối song song. Hai cạnh song song gọi là <b>hai đáy</b>, hai cạnh còn lại là <b>hai cạnh bên</b>. Hình thang có một góc vuông là <b>hình thang vuông</b>.</p>',
r'<p>Trong hình thang $ABCD$ ($AB\parallel CD$), hai góc kề một cạnh bên bù nhau: $\hat A+\hat D=180^\circ$, $\hat B+\hat C=180^\circ$.</p>',
r'<div class="box"><b>Hình thang cân</b> là hình thang có hai góc kề một đáy bằng nhau.<br><b>Tính chất:</b> trong hình thang cân, hai cạnh bên bằng nhau và hai đường chéo bằng nhau.</div>',
r'<p><b>Dấu hiệu nhận biết:</b> hình thang có hai đường chéo bằng nhau là hình thang cân.</p>',
r'<p><i>Lưu ý:</i> hình thang có hai cạnh bên bằng nhau <b>chưa chắc</b> là hình thang cân (có thể là hình bình hành).</p>'],
mistakes=['Cho rằng hình thang có hai cạnh bên bằng nhau thì là hình thang cân.',
          'Quên rằng hai góc kề một cạnh bên của hình thang bù nhau (tổng $180^\circ$), không phải bằng nhau.'],
examples=[
dict(q=r'Hình thang cân $ABCD$ ($AB\parallel CD$) có $\hat D=65^\circ$. Tính các góc còn lại.',
     a=r'$\hat C=\hat D=65^\circ$ (hai góc kề đáy $CD$). $\hat A=180^\circ-65^\circ=115^\circ$, $\hat B=115^\circ$.'),
dict(q=r'Hình thang cân $ABCD$ có đáy nhỏ $AB=4$ cm, đáy lớn $CD=10$ cm, cạnh bên $5$ cm. Tính chiều cao.',
     a=r'Hạ $AH\perp CD$. Do cân nên $DH=(10-4):2=3$ cm. Theo Pythagore $AH=\sqrt{5^2-3^2}=4$ cm.')],
ex=[
dict(t='num', q=r'Hình thang $ABCD$ ($AB\parallel CD$) có $\hat A=3\hat D$. Tính $\hat D$ (độ).', a=45, e=r'$\hat A+\hat D=180^\circ\Rightarrow 4\hat D=180^\circ$, $\hat D=45^\circ$.'),
dict(t='mc', q='Dấu hiệu nào sau đây đủ để kết luận hình thang là hình thang cân?', c=['Hai cạnh bên bằng nhau','Hai đường chéo bằng nhau','Hai đáy bằng nhau','Có một góc vuông'], a=1, e='Hình thang có hai đường chéo bằng nhau là hình thang cân.'),
dict(t='tf', q='Hình thang cân có hai cạnh bên bằng nhau.', a=True, e='Đây là tính chất của hình thang cân.'),
dict(t='num', q=r'Hình thang cân có một góc bằng $72^\circ$. Góc tù của nó bằng bao nhiêu độ?', a=108, e=r'$180-72=108$.'),
dict(t='num', q=r'Hình thang cân $ABCD$ có $AB=6$, $CD=14$, chiều cao $3$. Tính cạnh bên.', a=5, e=r'Phần chiếu $=(14-6):2=4$, cạnh bên $=\sqrt{4^2+3^2}=5$.'),
dict(t='mc', q='Hình thang vuông là hình thang có', c=['hai cạnh bên bằng nhau','một góc vuông','hai đường chéo vuông góc','hai đáy bằng nhau'], a=1, e='Định nghĩa hình thang vuông.')]))

L.append(dict(id='ltc3a', chap=3, title='Luyện tập chung (Bài 10–11)', model='trapezoid',
goals=['Ôn tổng các góc của tứ giác và tính chất hình thang cân.'],
theory=[r'<p>Nhắc lại: $\hat A+\hat B+\hat C+\hat D=360^\circ$. Hình thang cân: hai góc kề một đáy bằng nhau, hai cạnh bên bằng nhau, hai đường chéo bằng nhau.</p>'],
mistakes=[], examples=[
dict(q=r'Hình thang cân $ABCD$ ($AB\parallel CD$), $O$ là giao điểm hai đường chéo. Chứng minh $OA=OB$.',
     a=r'$\triangle ABD=\triangle BAC$ (c.g.c: $AB$ chung, $\widehat{DAB}=\widehat{CBA}$, $AD=BC$) nên $\widehat{ABD}=\widehat{BAC}$, tức $\triangle OAB$ cân tại $O$, $OA=OB$.')],
ex=[
dict(t='num', q=r'Tứ giác $ABCD$ có góc ngoài tại $A$ bằng $100^\circ$, $\hat B=90^\circ$, $\hat C=75^\circ$. Tính $\hat D$ (độ).', a=115, e=r'$\hat A=80^\circ$; $\hat D=360-80-90-75=115$.'),
dict(t='num', q=r'Hình thang cân $ABCD$ ($AB\parallel CD$) có $\hat A-\hat D=40^\circ$. Tính $\hat A$ (độ).', a=110, e=r'$\hat A+\hat D=180$, $\hat A-\hat D=40$ ⇒ $\hat A=110^\circ$.'),
dict(t='tf', q='Tổng các góc ngoài (mỗi đỉnh một góc) của tứ giác bằng $360^\circ$.', a=True, e=r'Tổng (góc trong + góc ngoài) $=4\cdot180=720$, trừ $360$ còn $360^\circ$.'),
dict(t='num', q=r'Hình thang cân có hai đáy $5$ cm và $11$ cm, cạnh bên $5$ cm. Chiều cao là bao nhiêu cm?', a=4, e=r'$(11-5):2=3$, $h=\sqrt{25-9}=4$.'),
dict(t='mc', q='Tứ giác có bốn góc bằng nhau thì mỗi góc bằng', c=['$45^\circ$','$60^\circ$','$90^\circ$','$120^\circ$'], a=2, e='$360:4=90$.')]))

L.append(dict(id='b12', chap=3, title='Bài 12. Hình bình hành', model='parallelogram',
goals=['Giải thích tính chất về cạnh, góc, đường chéo của hình bình hành.',
       'Nhận biết hình bình hành qua các dấu hiệu.'],
theory=[
r'<p><b>Hình bình hành</b> là tứ giác có các cạnh đối song song.</p>',
r'<div class="box"><b>Tính chất.</b> Trong hình bình hành:<br>a) các cạnh đối bằng nhau;<br>b) các góc đối bằng nhau;<br>c) hai đường chéo cắt nhau tại trung điểm của mỗi đường.</div>',
r'<p><b>Dấu hiệu nhận biết.</b> Tứ giác là hình bình hành nếu có một trong các điều kiện:<br>1) các cạnh đối song song;<br>2) các cạnh đối bằng nhau;<br>3) hai cạnh đối song song và bằng nhau;<br>4) các góc đối bằng nhau;<br>5) hai đường chéo cắt nhau tại trung điểm mỗi đường.</p>',
r'<p>Giao điểm hai đường chéo là <b>tâm đối xứng</b> của hình bình hành.</p>'],
mistakes=['Dùng "hai cạnh đối song song, hai cạnh kia bằng nhau" để kết luận hình bình hành (sai: có thể là hình thang cân).',
          'Cho rằng hai đường chéo hình bình hành bằng nhau (chỉ đúng với hình chữ nhật).'],
examples=[
dict(q=r'Hình bình hành $ABCD$ có $\hat A=125^\circ$. Tính các góc còn lại.',
     a=r'$\hat C=\hat A=125^\circ$; $\hat B=\hat D=180^\circ-125^\circ=55^\circ$.'),
dict(q=r'Cho hình bình hành $ABCD$, $O$ là giao điểm hai đường chéo, $AC=10$ cm, $BD=6$ cm. Tính $OA$, $OB$.',
     a=r'Hai đường chéo cắt nhau tại trung điểm mỗi đường: $OA=5$ cm, $OB=3$ cm.')],
ex=[
dict(t='num', q=r'Hình bình hành $ABCD$ có $\hat B=2\hat A$. Tính $\hat A$ (độ).', a=60, e=r'$\hat A+\hat B=180$ ⇒ $3\hat A=180$, $\hat A=60^\circ$.'),
dict(t='num', q=r'Hình bình hành có hai cạnh kề $7$ cm và $4$ cm. Tính chu vi (cm).', a=22, e=r'$2(7+4)=22$.'),
dict(t='mc', q='Tứ giác nào chắc chắn là hình bình hành?', c=['Có hai cạnh đối song song','Có hai đường chéo bằng nhau','Có hai đường chéo cắt nhau tại trung điểm mỗi đường','Có hai góc kề một cạnh bằng nhau'], a=2, e='Dấu hiệu 5.'),
dict(t='tf', q='Hai đường chéo của mọi hình bình hành bằng nhau.', a=False, e='Chỉ hình chữ nhật mới có hai đường chéo bằng nhau.'),
dict(t='num', q=r'Hình bình hành $ABCD$, $O$ là giao điểm hai đường chéo, $OB=4{,}5$ cm. Tính $BD$ (cm).', a=9, e=r'$BD=2\cdot OB=9$.'),
dict(t='mc', q='Tứ giác có hai cạnh đối vừa song song vừa bằng nhau là', c=['hình thang cân','hình bình hành','tứ giác bất kì','hình thang vuông'], a=1, e='Dấu hiệu 3.')]))

L.append(dict(id='ltc3b', chap=3, title='Luyện tập chung (Bài 12)', model='parallelogram',
goals=['Vận dụng tính chất và dấu hiệu nhận biết hình bình hành để chứng minh.'],
theory=[r'<p>Chiến lược chứng minh hình bình hành: chọn dấu hiệu phù hợp với dữ kiện. Có trung điểm → dùng dấu hiệu đường chéo; có đoạn bằng nhau + song song → dùng "hai cạnh đối song song và bằng nhau".</p>'],
mistakes=[], examples=[
dict(q=r'Cho hình bình hành $ABCD$. Lấy $E$ trên $AB$, $F$ trên $CD$ sao cho $AE=CF$. Chứng minh $DEBF$ là hình bình hành.',
     a=r'$EB=AB-AE=CD-CF=DF$ và $EB\parallel DF$ (vì $AB\parallel CD$). Tứ giác có hai cạnh đối song song và bằng nhau nên là hình bình hành.')],
ex=[
dict(t='num', q=r'Hình bình hành có chu vi $30$ cm, một cạnh dài hơn cạnh kia $3$ cm. Cạnh lớn dài bao nhiêu cm?', a=9, e=r'Nửa chu vi $15$; $x+(x-3)=15$, $x=9$.'),
dict(t='num', q=r'Hình bình hành $ABCD$ có $\hat A-\hat B=30^\circ$. Tính $\hat C$ (độ).', a=105, e=r'$\hat A+\hat B=180$ ⇒ $\hat A=105=\hat C$.'),
dict(t='tf', q='Tứ giác có các góc đối bằng nhau là hình bình hành.', a=True, e='Dấu hiệu 4.'),
dict(t='mc', q=r'Cho $\triangle ABC$, $M$ là trung điểm $BC$, lấy $D$ sao cho $M$ là trung điểm $AD$. Tứ giác $ABDC$ là', c=['hình thang cân','hình bình hành','hình thang vuông','không xác định'], a=1, e='Hai đường chéo $AD$, $BC$ cắt nhau tại trung điểm mỗi đường.')]))

L.append(dict(id='b13', chap=3, title='Bài 13. Hình chữ nhật', model='rectangle',
goals=['Giải thích tính chất hai đường chéo của hình chữ nhật.', 'Nhận biết hình chữ nhật.'],
theory=[
r'<p><b>Hình chữ nhật</b> là tứ giác có bốn góc vuông. Hình chữ nhật cũng là một hình bình hành và một hình thang cân.</p>',
r'<div class="box"><b>Tính chất.</b> Hình chữ nhật có mọi tính chất của hình bình hành và hình thang cân. Đặc biệt: <b>hai đường chéo bằng nhau và cắt nhau tại trung điểm mỗi đường.</b></div>',
r'<p><b>Dấu hiệu nhận biết:</b><br>1) Tứ giác có ba góc vuông;<br>2) Hình thang cân có một góc vuông;<br>3) Hình bình hành có một góc vuông;<br>4) Hình bình hành có hai đường chéo bằng nhau.</p>',
r'<p><b>Ứng dụng cho tam giác vuông:</b> trong tam giác vuông, đường trung tuyến ứng với cạnh huyền bằng nửa cạnh huyền. Ngược lại, tam giác có trung tuyến bằng nửa cạnh tương ứng là tam giác vuông.</p>'],
mistakes=['Kết luận "tứ giác có hai đường chéo bằng nhau là hình chữ nhật" (thiếu điều kiện hình bình hành).',
          'Quên trung tuyến ứng với cạnh huyền bằng nửa cạnh huyền.'],
examples=[
dict(q=r'Hình chữ nhật $ABCD$ có $AB=8$ cm, $BC=6$ cm. Tính đường chéo $AC$.',
     a=r'$AC=\sqrt{8^2+6^2}=\sqrt{100}=10$ cm.'),
dict(q=r'Tam giác $ABC$ vuông tại $A$, $BC=13$ cm, $M$ là trung điểm $BC$. Tính $AM$.',
     a=r'$AM=\dfrac{BC}{2}=6{,}5$ cm.')],
ex=[
dict(t='num', q=r'Hình chữ nhật có hai cạnh $5$ cm và $12$ cm. Đường chéo dài bao nhiêu cm?', a=13, e=r'$\sqrt{25+144}=13$.'),
dict(t='num', q=r'Tam giác vuông có cạnh huyền $18$ cm. Trung tuyến ứng với cạnh huyền dài bao nhiêu cm?', a=9, e='Bằng nửa cạnh huyền.'),
dict(t='mc', q='Hình bình hành trở thành hình chữ nhật khi', c=['hai cạnh kề bằng nhau','hai đường chéo vuông góc','có một góc vuông','có một đường chéo là phân giác'], a=2, e='Dấu hiệu 3.'),
dict(t='tf', q='Tứ giác có hai đường chéo bằng nhau là hình chữ nhật.', a=False, e='Phải là hình bình hành có hai đường chéo bằng nhau (ví dụ hình thang cân cũng có hai đường chéo bằng nhau).'),
dict(t='num', q=r'Hình chữ nhật $ABCD$, $O$ là giao hai đường chéo, $OA=5$ cm. Tính $BD$ (cm).', a=10, e=r'$BD=AC=2OA=10$.'),
dict(t='num', q=r'Hình chữ nhật có đường chéo $10$ cm, một cạnh $6$ cm. Tính diện tích (cm²).', a=48, e=r'Cạnh kia $=\sqrt{100-36}=8$; $S=6\cdot8=48$.')]))

L.append(dict(id='b14', chap=3, title='Bài 14. Hình thoi và hình vuông', model='rhombus',
goals=['Giải thích tính chất đường chéo của hình thoi, hình vuông.', 'Nhận biết hình thoi, hình vuông.'],
theory=[
r'<p><b>Hình thoi</b> là tứ giác có bốn cạnh bằng nhau. Hình thoi là một hình bình hành.</p>',
r'<div class="box"><b>Tính chất hình thoi:</b> có mọi tính chất của hình bình hành; ngoài ra <b>hai đường chéo vuông góc</b> với nhau và <b>mỗi đường chéo là phân giác</b> của các góc ở hai đỉnh nó đi qua.</div>',
r'<p><b>Dấu hiệu hình thoi:</b> tứ giác có bốn cạnh bằng nhau; hình bình hành có hai cạnh kề bằng nhau; hình bình hành có hai đường chéo vuông góc; hình bình hành có một đường chéo là phân giác của một góc.</p>',
r'<p><b>Hình vuông</b> là tứ giác có bốn góc vuông và bốn cạnh bằng nhau. Hình vuông vừa là hình chữ nhật vừa là hình thoi, nên hai đường chéo <b>bằng nhau, vuông góc</b> và cắt nhau tại trung điểm mỗi đường.</p>',
r'<p><b>Dấu hiệu hình vuông:</b> hình chữ nhật có hai cạnh kề bằng nhau, hoặc hai đường chéo vuông góc, hoặc một đường chéo là phân giác; hình thoi có một góc vuông, hoặc hai đường chéo bằng nhau.</p>',
r'<p>Diện tích hình thoi: $S=\dfrac{d_1\cdot d_2}{2}$.</p>'],
mistakes=['Cho rằng hai đường chéo hình thoi bằng nhau.', 'Nhầm: hình chữ nhật có hai đường chéo vuông góc là hình thoi (đúng ra là hình vuông).'],
examples=[
dict(q=r'Hình thoi có hai đường chéo $6$ cm và $8$ cm. Tính cạnh.',
     a=r'Hai đường chéo vuông góc tại trung điểm, nên cạnh $=\sqrt{3^2+4^2}=5$ cm.'),
dict(q=r'Hình vuông có cạnh $a$. Tính đường chéo.', a=r'$d=\sqrt{a^2+a^2}=a\sqrt2$.')],
ex=[
dict(t='num', q=r'Hình thoi có hai đường chéo $10$ cm và $24$ cm. Tính cạnh (cm).', a=13, e=r'$\sqrt{5^2+12^2}=13$.'),
dict(t='num', q=r'Hình thoi có hai đường chéo $10$ cm và $24$ cm. Tính diện tích (cm²).', a=120, e=r'$10\cdot24:2=120$.'),
dict(t='mc', q='Hình chữ nhật có hai đường chéo vuông góc là', c=['hình thoi','hình vuông','hình bình hành','hình thang cân'], a=1, e='Dấu hiệu hình vuông.'),
dict(t='tf', q='Mỗi đường chéo của hình thoi là phân giác của hai góc mà nó đi qua.', a=True, e='Tính chất hình thoi.'),
dict(t='num', q=r'Hình thoi $ABCD$ có $\hat A=60^\circ$, cạnh $4$ cm. Tính đường chéo $BD$ (cm).', a=4, e=r'$\triangle ABD$ cân có góc $60^\circ$ nên đều, $BD=4$.'),
dict(t='num', q=r'Hình vuông có chu vi $20$ cm. Tính diện tích (cm²).', a=25, e=r'Cạnh $5$, diện tích $25$.')]))

L.append(dict(id='ltc3c', chap=3, title='Luyện tập chung (Bài 13–14)', model='rhombus',
goals=['Phân biệt và nhận biết hình chữ nhật, hình thoi, hình vuông.'],
theory=[r'<table class="tbl"><tr><th>Hình</th><th>Đường chéo</th></tr><tr><td>Hình bình hành</td><td>cắt nhau tại trung điểm</td></tr><tr><td>Hình chữ nhật</td><td>+ bằng nhau</td></tr><tr><td>Hình thoi</td><td>+ vuông góc, là phân giác</td></tr><tr><td>Hình vuông</td><td>+ bằng nhau và vuông góc</td></tr></table>'],
mistakes=[], examples=[
dict(q=r'Cho $\triangle ABC$ vuông tại $A$, $M$ trung điểm $BC$. Kẻ $MD\perp AB$, $ME\perp AC$. Tứ giác $ADME$ là hình gì?',
     a=r'Có ba góc vuông $\hat A,\hat D,\hat E$ nên $ADME$ là hình chữ nhật.')],
ex=[
dict(t='mc', q='Hình bình hành có hai đường chéo vừa bằng nhau vừa vuông góc là', c=['hình chữ nhật','hình thoi','hình vuông','hình thang cân'], a=2, e='Bằng nhau → chữ nhật; vuông góc → thoi; cả hai → vuông.'),
dict(t='num', q=r'Hình vuông có đường chéo $6$ cm. Tính diện tích (cm²).', a=18, e=r'Hình vuông cũng là hình thoi: $S=6\cdot6:2=18$.'),
dict(t='tf', q='Hình thoi có một góc vuông là hình vuông.', a=True, e='Dấu hiệu hình vuông.'),
dict(t='num', q=r'Hình thoi có cạnh $5$ cm, một đường chéo $6$ cm. Đường chéo kia dài bao nhiêu cm?', a=8, e=r'Nửa đường chéo kia $=\sqrt{25-9}=4$, đường chéo $8$.'),
dict(t='mc', q='Tứ giác có bốn cạnh bằng nhau và hai đường chéo bằng nhau là', c=['hình thoi','hình chữ nhật','hình vuông','hình bình hành'], a=2, e='Hình thoi có hai đường chéo bằng nhau là hình vuông.')]))

L.append(dict(id='btc3', chap=3, title='Bài tập cuối chương III', model='quad',
goals=['Tổng hợp kiến thức về tứ giác và các tứ giác đặc biệt.'],
theory=[r'<p>Sơ đồ quan hệ: Tứ giác ⊃ Hình thang ⊃ Hình bình hành ⊃ {Hình chữ nhật, Hình thoi} ⊃ Hình vuông. Hình thang cân ⊃ Hình chữ nhật.</p>'],
mistakes=[], examples=[],
ex=[
dict(t='num', q=r'Tứ giác $ABCD$ có $\hat A=\hat B=90^\circ$, $\hat C=2\hat D$. Tính $\hat C$ (độ).', a=120, e=r'$\hat C+\hat D=180$, $3\hat D=180$, $\hat D=60$, $\hat C=120$.'),
dict(t='mc', q='Khẳng định nào SAI?', c=['Hình vuông là hình thoi','Hình chữ nhật là hình thang cân','Hình thoi là hình chữ nhật','Hình vuông là hình chữ nhật'], a=2, e='Hình thoi chỉ là hình chữ nhật khi có góc vuông.'),
dict(t='num', q=r'Hình thang cân có hai đáy $8$ cm và $20$ cm, cạnh bên $10$ cm. Tính chiều cao (cm).', a=8, e=r'$(20-8):2=6$, $h=\sqrt{100-36}=8$.'),
dict(t='num', q=r'Hình chữ nhật có chu vi $28$ cm, đường chéo $10$ cm. Tính diện tích (cm²).', a=48, e=r'$a+b=14$, $a^2+b^2=100$ ⇒ $2ab=196-100=96$, $ab=48$.'),
dict(t='tf', q='Tứ giác có hai đường chéo vuông góc là hình thoi.', a=False, e='Cần thêm điều kiện là hình bình hành (cắt nhau tại trung điểm).'),
dict(t='num', q=r'Hình thoi có một góc $120^\circ$, đường chéo ngắn $7$ cm. Tính cạnh hình thoi (cm).', a=7, e=r'Đường chéo ngắn chia hình thoi thành hai tam giác đều cạnh bằng cạnh hình thoi.'),
dict(t='mc', q=r'Cho $\triangle ABC$ cân tại $A$, $M$ trung điểm $BC$, $D$ đối xứng với $A$ qua $M$. $ABDC$ là', c=['hình chữ nhật','hình thoi','hình vuông','hình thang cân'], a=1, e=r'Là hình bình hành (đường chéo cắt nhau tại trung điểm) có $AB=AC$ nên là hình thoi.'),
dict(t='num', q=r'Hình vuông có diện tích $50$ cm². Tính đường chéo (cm).', a=10, e=r'$d^2/2=50$ ⇒ $d=10$.')]))
