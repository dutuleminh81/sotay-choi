# Chương X. Một số hình khối trong thực tiễn
L = []
L.append(dict(id='b38', chap=10, title='Bài 38. Hình chóp tam giác đều', model='pyr3',
goals=['Mô tả đỉnh, mặt đáy, mặt bên, cạnh bên của hình chóp tam giác đều.', 'Tính diện tích xung quanh, thể tích.'],
theory=[
r'<p><b>Hình chóp tam giác đều</b> $S.ABC$ có đáy $ABC$ là tam giác đều, các cạnh bên $SA=SB=SC$, các mặt bên là các tam giác cân bằng nhau. Chân đường cao $SH$ là trọng tâm (tâm) $H$ của tam giác đáy. Đường cao của mặt bên kẻ từ $S$ gọi là <b>trung đoạn</b> $d$.</p>',
r'<div class="box">$$S_{xq}=p\cdot d,\qquad V=\frac13 S_{đáy}\cdot h$$ trong đó $p$ là nửa chu vi đáy, $d$ là trung đoạn, $h$ là chiều cao.</div>',
r'<p>Diện tích toàn phần $S_{tp}=S_{xq}+S_{đáy}$. Tam giác đều cạnh $a$ có diện tích $\dfrac{a^2\sqrt3}{4}$.</p>'],
mistakes=['Dùng cạnh bên thay cho trung đoạn khi tính $S_{xq}$.', r'Quên hệ số $\dfrac13$ trong công thức thể tích.'],
examples=[
dict(q=r'Hình chóp tam giác đều có cạnh đáy $6$ cm, trung đoạn $5$ cm. Tính $S_{xq}$.', a=r'$p=9$; $S_{xq}=9\cdot5=45$ cm².'),
dict(q=r'Hình chóp tam giác đều có diện tích đáy $20$ cm², chiều cao $9$ cm. Tính thể tích.', a=r'$V=\dfrac13\cdot20\cdot9=60$ cm³.')],
ex=[
dict(t='num', q=r'Hình chóp tam giác đều có cạnh đáy $4$ cm, trung đoạn $7$ cm. $S_{xq}$ (cm²)?', a=42, e=r'$p=6$, $6\cdot7$.'),
dict(t='num', q=r'Diện tích đáy $15$ cm², chiều cao $8$ cm. Thể tích (cm³)?', a=40, e=r'$\dfrac13\cdot15\cdot8$.'),
dict(t='num', q='Hình chóp tam giác đều có bao nhiêu mặt?', a=4, e='1 đáy + 3 mặt bên.'),
dict(t='num', q='Hình chóp tam giác đều có bao nhiêu cạnh?', a=6, e='3 cạnh đáy + 3 cạnh bên.'),
dict(t='mc', q='Mặt bên của hình chóp tam giác đều là', c=['tam giác đều','tam giác cân','tam giác vuông','hình vuông'], a=1, e='Các tam giác cân bằng nhau (trường hợp đặc biệt có thể đều).'),
dict(t='num', q=r'Hình chóp tam giác đều cạnh đáy $5$, cạnh bên $6{,}5$. Trung đoạn?', a=6, e=r'$\sqrt{6{,}5^2-2{,}5^2}=\sqrt{36}$.')]))

L.append(dict(id='b39', chap=10, title='Bài 39. Hình chóp tứ giác đều', model='pyr4',
goals=['Mô tả hình chóp tứ giác đều.', 'Tính diện tích xung quanh, thể tích; giải bài toán thực tiễn.'],
theory=[
r'<p><b>Hình chóp tứ giác đều</b> $S.ABCD$ có đáy là hình vuông, bốn cạnh bên bằng nhau, bốn mặt bên là các tam giác cân bằng nhau. Chân đường cao là tâm $O$ của hình vuông đáy.</p>',
r'<div class="box">$$S_{xq}=p\cdot d,\qquad V=\frac13 S_{đáy}\cdot h=\frac13 a^2 h$$ ($a$: cạnh đáy, $p=2a$: nửa chu vi đáy, $d$: trung đoạn, $h$: chiều cao).</div>',
r'<p>Liên hệ: $d^2=h^2+\left(\dfrac a2\right)^2$ (tam giác vuông tạo bởi đường cao, trung đoạn và nửa cạnh đáy).</p>'],
mistakes=['Lấy chu vi đáy (không phải nửa chu vi) nhân trung đoạn.'],
examples=[
dict(q=r'Kim tự tháp mô hình: đáy hình vuông cạnh $10$ cm, chiều cao $12$ cm. Tính thể tích và $S_{xq}$.', a=r'$V=\dfrac13\cdot100\cdot12=400$ cm³. $d=\sqrt{12^2+5^2}=13$, $S_{xq}=20\cdot13=260$ cm².')],
ex=[
dict(t='num', q=r'Hình chóp tứ giác đều cạnh đáy $6$ cm, chiều cao $10$ cm. Thể tích (cm³)?', a=120, e=r'$\dfrac13\cdot36\cdot10$.'),
dict(t='num', q=r'Cạnh đáy $8$ cm, trung đoạn $5$ cm. $S_{xq}$ (cm²)?', a=80, e=r'$p=16$, $16\cdot5$.'),
dict(t='num', q=r'Cạnh đáy $6$, chiều cao $4$. Trung đoạn?', a=5, e=r'$\sqrt{16+9}$.'),
dict(t='num', q=r'Cạnh đáy $8$ cm, trung đoạn $5$ cm. Diện tích toàn phần (cm²)?', a=144, e=r'$80+64$.'),
dict(t='num', q='Hình chóp tứ giác đều có bao nhiêu cạnh?', a=8, e='4 cạnh đáy + 4 cạnh bên.'),
dict(t='mc', q='Đáy của hình chóp tứ giác đều là', c=['hình chữ nhật','hình thoi','hình vuông','tứ giác bất kì'], a=2, e='Định nghĩa.')]))

L.append(dict(id='ltc10', chap=10, title='Luyện tập chung (Chương X)', model='pyr4',
goals=['Ôn hình chóp đều.'], theory=[], mistakes=[], examples=[],
ex=[
dict(t='num', q=r'Lều trại hình chóp tứ giác đều: cạnh đáy $3$ m, chiều cao $2$ m. Thể tích không khí trong lều (m³)?', a=6, e=r'$\dfrac13\cdot9\cdot2$.'),
dict(t='num', q=r'Lều trên có trung đoạn $2{,}5$ m. Diện tích vải phủ bốn mặt bên (m²)?', a=15, e=r'$p=6$, $6\cdot2{,}5$.'),
dict(t='num', q=r'Hình chóp tam giác đều có $S_{xq}=54$, nửa chu vi đáy $9$. Trung đoạn?', a=6, e=r'$54:9$.'),
dict(t='tf', q='Thể tích hình chóp bằng một phần ba thể tích hình lăng trụ có cùng đáy và chiều cao.', a=True, e='Đúng.')]))

L.append(dict(id='btc10', chap=10, title='Bài tập cuối chương X', model='pyr3',
goals=['Tổng hợp Chương X.'], theory=[], mistakes=[], examples=[],
ex=[
dict(t='num', q=r'Hình chóp tứ giác đều có thể tích $48$ cm³, cạnh đáy $4$ cm. Chiều cao (cm)?', a=9, e=r'$48=\dfrac13\cdot16\cdot h$.'),
dict(t='num', q=r'Chóp tam giác đều cạnh đáy $10$, trung đoạn $12$. $S_{xq}$?', a=180, e=r'$15\cdot12$.'),
dict(t='num', q=r'Chóp tứ giác đều cạnh đáy $10$, chiều cao $12$. $S_{xq}$?', a=260, e=r'$d=13$, $20\cdot13$.'),
dict(t='num', q='Hình chóp tứ giác đều có bao nhiêu mặt?', a=5, e='1 đáy + 4 mặt bên.'),
dict(t='mc', q='Chân đường cao của hình chóp tam giác đều là', c=['trung điểm một cạnh đáy','một đỉnh đáy','trọng tâm tam giác đáy','ngoài đáy'], a=2, e='Tâm tam giác đều.')]))
