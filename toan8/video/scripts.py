# Kịch bản video lý thuyết cho 39 bài (chữ Unicode, không cần LaTeX)
S = {}
S['b1'] = [('title','Bài 1. Đơn thức'),
 ('text','Đơn thức là gì?',['Đơn thức: một số, một biến, hoặc tích giữa các số và các biến.','Ví dụ: 5;  x;  −3x²y;  ½xy³z.','Không phải đơn thức: x + y;  x/y.']),
 ('text','Đơn thức thu gọn',['Mỗi biến chỉ xuất hiện một lần, số mũ nguyên dương.','−3x²y:  hệ số −3,  phần biến x²y.','Bậc = tổng số mũ các biến = 2 + 1 = 3.']),
 ('anim','blocks',3),
 ('example','Thu gọn 2x²y · (−3)xy² rồi tìm hệ số, bậc.',['= (2 · (−3)) · (x² · x) · (y · y²)','= −6x³y³  →  hệ số −6, bậc 6']),
 ('summary',['Bậc đơn thức = tổng số mũ các biến','Đồng dạng: cùng phần biến (hệ số khác 0)','Cộng đồng dạng: cộng hệ số, giữ phần biến'])]
S['b2'] = [('title','Bài 2. Đa thức'),
 ('text','Đa thức',['Đa thức là tổng của những đơn thức, mỗi đơn thức là một hạng tử.','Ví dụ: P = x²y + 3xy − 2x²y + 1.']),
 ('anim','tiles'),
 ('text','Thu gọn và bậc',['Thu gọn: cộng các hạng tử đồng dạng.','P = −x²y + 3xy + 1.','Bậc của đa thức = bậc cao nhất của các hạng tử (sau khi thu gọn) = 3.']),
 ('example','Tính giá trị x² − 2xy + y² tại x = 5, y = 2.',['= 25 − 20 + 4','= 9']),
 ('summary',['Thu gọn trước, tìm bậc sau','Bậc đa thức = bậc lớn nhất của hạng tử'])]
S['b3'] = [('title','Bài 3. Phép cộng và phép trừ đa thức'),
 ('formula','Quy tắc',['Viết tổng/hiệu có ngoặc','Bỏ ngoặc: trước ngoặc có dấu − thì đổi dấu mọi hạng tử','Nhóm và thu gọn hạng tử đồng dạng']),
 ('example','(2x² − 3x) − (x² − 5x + 1)',['= 2x² − 3x − x² + 5x − 1','= x² + 2x − 1']),
 ('anim','tiles'),
 ('summary',['Dấu trừ trước ngoặc đổi dấu TẤT CẢ hạng tử trong ngoặc','Chỉ cộng các hạng tử đồng dạng'])]
S['b4'] = [('title','Bài 4. Phép nhân đa thức'),
 ('formula','Quy tắc nhân',['A(B + C) = AB + AC','(A + B)(C + D) = AC + AD + BC + BD','xᵐ · xⁿ = xᵐ⁺ⁿ']),
 ('anim','rect4'),
 ('example','Tính (x + 2)(x − 5).',['= x² − 5x + 2x − 10','= x² − 3x − 10']),
 ('summary',['Nhân mỗi hạng tử với từng hạng tử','Cẩn thận dấu khi nhân số âm'])]
S['b5'] = [('title','Bài 5. Phép chia đa thức cho đơn thức'),
 ('text','Chia hết',['A chia hết cho B khi mỗi biến của B đều có trong A với số mũ không lớn hơn.','Chia hệ số cho hệ số; xᵐ : xⁿ = xᵐ⁻ⁿ (m ≥ n).']),
 ('formula','Chia đa thức cho đơn thức',['(A + B) : C = A : C + B : C']),
 ('example','(12x³y² − 6x²y) : 3x²y',['= 12x³y² : 3x²y − 6x²y : 3x²y','= 4xy − 2']),
 ('summary',['Trừ số mũ khi chia lũy thừa cùng cơ số','Chia từng hạng tử rồi cộng kết quả'])]
S['b6'] = [('title','Bài 6. Hiệu hai bình phương. Bình phương của một tổng, một hiệu'),
 ('formula','Ba hằng đẳng thức',['(a + b)² = a² + 2ab + b²','(a − b)² = a² − 2ab + b²','a² − b² = (a − b)(a + b)']),
 ('anim','square_sum'),('anim','diff_sq'),
 ('example','Tính nhanh 99² và 51 · 49.',['99² = (100 − 1)² = 10000 − 200 + 1 = 9801','51 · 49 = 50² − 1² = 2499']),
 ('summary',['(a + b)² ≠ a² + b²: đừng quên 2ab','Hiệu hai bình phương giúp tính nhanh'])]
S['b7'] = [('title','Bài 7. Lập phương của một tổng, một hiệu'),
 ('formula','Hai hằng đẳng thức',['(a + b)³ = a³ + 3a²b + 3ab² + b³','(a − b)³ = a³ − 3a²b + 3ab² − b³']),
 ('anim','cube'),
 ('example','Khai triển (x + 2)³.',['= x³ + 3·x²·2 + 3·x·2² + 2³','= x³ + 6x² + 12x + 8']),
 ('summary',['Hệ số 1 – 3 – 3 – 1','(a − b)³: dấu xen kẽ + − + −'])]
S['b8'] = [('title','Bài 8. Tổng và hiệu hai lập phương'),
 ('formula','Hai hằng đẳng thức',['a³ + b³ = (a + b)(a² − ab + b²)','a³ − b³ = (a − b)(a² + ab + b²)']),
 ('anim','cube',True),
 ('example','Viết x³ + 8 thành tích.',['x³ + 8 = x³ + 2³','= (x + 2)(x² − 2x + 4)']),
 ('summary',['a² ± ab + b² là "bình phương thiếu"','Không nhầm với (a ± b)²'])]
S['b9'] = [('title','Bài 9. Phân tích đa thức thành nhân tử'),
 ('text','Ba phương pháp',['1) Đặt nhân tử chung: AB + AC = A(B + C).','2) Dùng hằng đẳng thức: x² − 9 = (x − 3)(x + 3).','3) Nhóm hạng tử: xy + x + y + 1 = (x + 1)(y + 1).']),
 ('anim','factor'),
 ('example','Phân tích x³ − 4x.',['= x(x² − 4)','= x(x − 2)(x + 2)']),
 ('summary',['Luôn thử đặt nhân tử chung trước','A · B = 0 ⇔ A = 0 hoặc B = 0'])]
S['b10'] = [('title','Bài 10. Tứ giác'),
 ('text','Tứ giác ABCD',['Gồm 4 đoạn AB, BC, CD, DA; không có hai đoạn nào cùng nằm trên một đường thẳng.','Tứ giác lồi: luôn nằm về một phía của đường thẳng chứa bất kì cạnh nào.','Hai đường chéo: AC và BD.']),
 ('anim','quad'),
 ('example','Tứ giác có Â = 110°, B̂ = 70°, Ĉ = 95°. Tính D̂.',['D̂ = 360° − (110° + 70° + 95°)','D̂ = 85°']),
 ('summary',['Tổng bốn góc tứ giác = 360°','Gọi tên theo thứ tự các đỉnh liên tiếp'])]
S['b11'] = [('title','Bài 11. Hình thang cân'),
 ('text','Hình thang',['Hình thang: tứ giác có hai cạnh đối song song (hai đáy).','Hai góc kề một cạnh bên bù nhau: Â + D̂ = 180°.','Hình thang cân: hai góc kề một đáy bằng nhau.']),
 ('anim','trapezoid'),
 ('text','Dấu hiệu',['Hình thang có hai đường chéo bằng nhau là hình thang cân.','Lưu ý: hai cạnh bên bằng nhau CHƯA đủ (có thể là hình bình hành).']),
 ('summary',['Hình thang cân: cạnh bên bằng nhau, đường chéo bằng nhau','Nhận biết bằng góc kề đáy hoặc đường chéo'])]
S['b12'] = [('title','Bài 12. Hình bình hành'),
 ('text','Định nghĩa và tính chất',['Hình bình hành: tứ giác có các cạnh đối song song.','Các cạnh đối bằng nhau; các góc đối bằng nhau.','Hai đường chéo cắt nhau tại trung điểm mỗi đường.']),
 ('anim','para','hbh'),
 ('text','Dấu hiệu nhận biết',['Các cạnh đối song song; hoặc các cạnh đối bằng nhau;','hoặc hai cạnh đối song song và bằng nhau;','hoặc các góc đối bằng nhau; hoặc đường chéo cắt nhau tại trung điểm.']),
 ('summary',['5 dấu hiệu nhận biết hình bình hành','Đường chéo hình bình hành không nhất thiết bằng nhau'])]
S['b13'] = [('title','Bài 13. Hình chữ nhật'),
 ('text','Hình chữ nhật',['Tứ giác có bốn góc vuông.','Là hình bình hành và cũng là hình thang cân.','Hai đường chéo bằng nhau và cắt nhau tại trung điểm mỗi đường.']),
 ('anim','para','hcn'),
 ('text','Ứng dụng',['Trong tam giác vuông, trung tuyến ứng với cạnh huyền bằng nửa cạnh huyền.','Dấu hiệu: hình bình hành có một góc vuông hoặc hai đường chéo bằng nhau.']),
 ('summary',['Hình bình hành + góc vuông = hình chữ nhật','Hình bình hành + đường chéo bằng nhau = hình chữ nhật'])]
S['b14'] = [('title','Bài 14. Hình thoi và hình vuông'),
 ('text','Hình thoi',['Tứ giác có bốn cạnh bằng nhau.','Hai đường chéo vuông góc và là phân giác của các góc.','Diện tích: S = d₁ · d₂ / 2.']),
 ('anim','para','hthoi'),
 ('text','Hình vuông',['Bốn góc vuông, bốn cạnh bằng nhau: vừa là hình chữ nhật vừa là hình thoi.','Hai đường chéo bằng nhau, vuông góc, cắt nhau tại trung điểm.','Đường chéo hình vuông cạnh a bằng a√2.']),
 ('summary',['Hình chữ nhật + hai cạnh kề bằng nhau = hình vuông','Hình thoi + một góc vuông = hình vuông'])]
S['b15'] = [('title','Bài 15. Định lí Thalès trong tam giác'),
 ('formula','Định lí Thalès',['DE ∥ BC  ⇒  AD/AB = AE/AC','AD/DB = AE/EC','Hệ quả: AD/AB = AE/AC = DE/BC']),
 ('anim','thales','thales'),
 ('text','Định lí đảo',['Nếu AD/DB = AE/EC thì DE ∥ BC.']),
 ('example','DE ∥ BC, AD = 4, DB = 6, AE = 5. Tính EC.',['AD/DB = AE/EC ⇒ 4/6 = 5/EC','EC = 6 · 5 : 4 = 7,5']),
 ('summary',['Lập tỉ số đúng các cặp đoạn tương ứng','Ứng dụng đo chiều cao bằng bóng nắng'])]
S['b16'] = [('title','Bài 16. Đường trung bình của tam giác'),
 ('text','Định nghĩa',['Đường trung bình: đoạn nối trung điểm hai cạnh của tam giác.','Mỗi tam giác có 3 đường trung bình.']),
 ('anim','thales','mid'),
 ('example','BC = 14 cm, M, N là trung điểm AB, AC. Tính MN.',['MN = BC : 2 = 7 cm']),
 ('summary',['MN ∥ BC, MN = BC/2','Đường qua trung điểm một cạnh, song song cạnh thứ hai thì qua trung điểm cạnh thứ ba'])]
S['b17'] = [('title','Bài 17. Tính chất đường phân giác của tam giác'),
 ('formula','Định lí',['AD là phân giác góc A  ⇒  DB/DC = AB/AC']),
 ('anim','thales','bis'),
 ('example','AB = 6, AC = 9, BC = 10. Tính DB, DC.',['DB/DC = 6/9 = 2/3','DB = 2/5 · 10 = 4;  DC = 6']),
 ('summary',['Phân giác chia cạnh đối tỉ lệ với hai cạnh kề','Đừng viết ngược tỉ số'])]
S['b18'] = [('title','Bài 18. Thu thập và phân loại dữ liệu'),
 ('text','Thu thập dữ liệu',['Trực tiếp: quan sát, phỏng vấn, lập phiếu hỏi, làm thí nghiệm.','Gián tiếp: sách báo, internet, cơ quan thống kê.']),
 ('text','Phân loại',['Định tính: không là số (màu sắc, môn học yêu thích).','Định lượng: là số — rời rạc (đếm được) hoặc liên tục (đo được).','Kiểm tra tính hợp lí và tính đại diện của dữ liệu.']),
 ('anim','bars'),
 ('summary',['Định tính ≠ định lượng','Mẫu khảo sát phải đại diện'])]
S['b19'] = [('title','Bài 19. Biểu diễn dữ liệu bằng bảng, biểu đồ'),
 ('text','Chọn biểu đồ',['So sánh số lượng: biểu đồ cột (cột kép cho hai bộ dữ liệu).','Thay đổi theo thời gian: biểu đồ đoạn thẳng.','Tỉ lệ các phần của tổng thể: biểu đồ hình quạt tròn.']),
 ('anim','bars'),('anim','bars',True),
 ('summary',['Góc ở tâm = p% · 360°','Tổng các phần của biểu đồ quạt = 100%'])]
S['b20'] = [('title','Bài 20. Phân tích số liệu dựa vào biểu đồ'),
 ('text','Đọc biểu đồ',['Xác định đối tượng, tiêu chí, đơn vị.','Tìm giá trị lớn nhất, nhỏ nhất, xu hướng tăng giảm.']),
 ('formula','Tăng giảm phần trăm',['(b − a) / a · 100%']),
 ('text','Biểu đồ gây hiểu lầm',['Trục dọc không bắt đầu từ 0; khoảng chia không đều;','tổng phần trăm khác 100%.']),
 ('anim','bars'),
 ('summary',['Chia cho giá trị ban đầu khi tính % tăng','Cảnh giác với trục bị cắt'])]
S['b21'] = [('title','Bài 21. Phân thức đại số'),
 ('text','Phân thức',['Phân thức A/B: A, B là đa thức, B ≠ 0.','Điều kiện xác định: mẫu khác 0.','A/B = C/D khi A · D = B · C.']),
 ('anim','fraction'),
 ('example','Điều kiện xác định của (x + 1)/(x² − 4).',['x² − 4 ≠ 0 ⇔ (x − 2)(x + 2) ≠ 0','x ≠ 2 và x ≠ −2']),
 ('summary',['Tìm ĐKXĐ bằng cách cho MẪU khác 0','Không thay giá trị làm mẫu bằng 0'])]
S['b22'] = [('title','Bài 22. Tính chất cơ bản của phân thức'),
 ('formula','Tính chất',['A/B = (A·M)/(B·M)   (M ≠ 0)','A/B = (A:N)/(B:N)   (N là nhân tử chung)','A/B = (−A)/(−B)']),
 ('example','Rút gọn (x² − 9)/(x² + 3x).',['= (x − 3)(x + 3) / [x(x + 3)]','= (x − 3)/x']),
 ('text','Quy đồng mẫu',['Phân tích các mẫu thành nhân tử; tìm mẫu thức chung;','nhân tử và mẫu với nhân tử phụ.']),
 ('summary',['Chỉ rút gọn NHÂN TỬ chung, không rút gọn số hạng'])]
S['b23'] = [('title','Bài 23. Cộng và trừ phân thức'),
 ('formula','Quy tắc',['A/M ± B/M = (A ± B)/M','Khác mẫu: quy đồng rồi cộng, trừ','A/B − C/D = A/B + (−C/D)']),
 ('example','Tính 1/x + 2/(x + 1).',['= (x + 1 + 2x) / [x(x + 1)]','= (3x + 1) / [x(x + 1)]']),
 ('summary',['Không cộng tử với tử, mẫu với mẫu','Đặt ngoặc khi trừ'])]
S['b24'] = [('title','Bài 24. Nhân và chia phân thức'),
 ('formula','Quy tắc',['A/B · C/D = (A·C)/(B·D)','A/B : C/D = A/B · D/C']),
 ('example','Tính 4x/y : 2x²/y².',['= 4x/y · y²/(2x²)','= 2y/x']),
 ('summary',['Phân tích, rút gọn trước khi nhân','Chia = nhân với phân thức nghịch đảo'])]
S['b25'] = [('title','Bài 25. Phương trình bậc nhất một ẩn'),
 ('text','Khái niệm',['Phương trình bậc nhất một ẩn: ax + b = 0 (a ≠ 0).','Nghiệm duy nhất x = −b/a.','Quy tắc chuyển vế (đổi dấu) và quy tắc nhân, chia (khác 0).']),
 ('anim','balance'),
 ('example','Giải (x − 1)/2 − x/3 = 1.',['Nhân hai vế với 6: 3(x − 1) − 2x = 6','x − 3 = 6 ⇒ x = 9']),
 ('summary',['Chuyển vế phải đổi dấu','Khử mẫu: nhân mọi hạng tử'])]
S['b26'] = [('title','Bài 26. Giải bài toán bằng cách lập phương trình'),
 ('text','Các bước',['1) Chọn ẩn, đặt đơn vị và điều kiện.','2) Biểu diễn các đại lượng theo ẩn, lập phương trình.','3) Giải phương trình.  4) Đối chiếu điều kiện, kết luận.']),
 ('example','Đi A → B với 50 km/h, về 40 km/h, tổng 9 giờ. Tính AB.',['Gọi AB = x (km), x > 0: x/50 + x/40 = 9','4x + 5x = 1800 ⇒ x = 200 km']),
 ('anim','balance'),
 ('summary',['Luôn đặt điều kiện cho ẩn','Kiểm tra nghiệm với điều kiện'])]
S['b27'] = [('title','Bài 27. Khái niệm hàm số và đồ thị'),
 ('text','Hàm số',['y là hàm số của x nếu mỗi x cho đúng MỘT giá trị y.','Kí hiệu y = f(x).','Mặt phẳng tọa độ Oxy; điểm M(x₀; y₀).']),
 ('anim','line'),
 ('text','Đồ thị',['Đồ thị hàm số y = f(x) là tập hợp các điểm (x; f(x)).']),
 ('summary',['Mỗi x – đúng một y','Hoành độ trước, tung độ sau'])]
S['b28'] = [('title','Bài 28. Hàm số bậc nhất và đồ thị'),
 ('formula','Hàm số bậc nhất',['y = ax + b   (a ≠ 0)','Cắt Oy tại (0; b),  cắt Ox tại (−b/a; 0)']),
 ('anim','line'),
 ('example','Vẽ y = 2x − 4.',['x = 0 ⇒ y = −4: điểm (0; −4)','y = 0 ⇒ x = 2: điểm (2; 0) — nối hai điểm']),
 ('summary',['Đồ thị là đường thẳng','a > 0 đồng biến, a < 0 nghịch biến'])]
S['b29'] = [('title','Bài 29. Hệ số góc của đường thẳng'),
 ('text','Hệ số góc',['Trong y = ax + b, a là hệ số góc.','a > 0: góc với Ox nhọn; a < 0: góc tù.']),
 ('anim','line',True),
 ('formula','Vị trí hai đường thẳng',['d ∥ d\' ⇔ a = a\', b ≠ b\'','d cắt d\' ⇔ a ≠ a\'']),
 ('summary',['Cùng hệ số góc thì song song hoặc trùng nhau'])]
S['b30'] = [('title','Bài 30. Kết quả có thể và kết quả thuận lợi'),
 ('text','Phép thử ngẫu nhiên',['Các kết quả có thể: mọi kết quả có thể xảy ra.','Kết quả thuận lợi cho biến cố E: kết quả làm E xảy ra.']),
 ('anim','dice'),
 ('summary',['Liệt kê đủ các kết quả có thể','Đếm các kết quả thuận lợi'])]
S['b31'] = [('title','Bài 31. Tính xác suất bằng tỉ số'),
 ('formula','Công thức (kết quả đồng khả năng)',['P(E) = số kết quả thuận lợi / số kết quả có thể','0 ≤ P(E) ≤ 1']),
 ('anim','dice'),
 ('example','Gieo hai đồng xu. Tính xác suất hai mặt giống nhau.',['Kết quả: SS, SN, NS, NN (4 kết quả)','Thuận lợi: SS, NN ⇒ P = 2/4 = 1/2']),
 ('summary',['Biến cố chắc chắn: P = 1','Biến cố không thể: P = 0'])]
S['b32'] = [('title','Bài 32. Xác suất thực nghiệm và xác suất'),
 ('formula','Xác suất thực nghiệm',['số lần E xảy ra / số lần thử']),
 ('anim','freq'),
 ('example','Kiểm tra 1000 sản phẩm thấy 12 lỗi. Ước lượng số lỗi trong 50 000 sản phẩm.',['Xác suất lỗi ≈ 12/1000 = 0,012','0,012 · 50 000 = 600 sản phẩm']),
 ('summary',['Số lần thử lớn ⇒ xác suất thực nghiệm gần xác suất'])]
S['b33'] = [('title','Bài 33. Hai tam giác đồng dạng'),
 ('text','Định nghĩa',['△A\'B\'C\' ∽ △ABC: các góc tương ứng bằng nhau','và A\'B\'/AB = B\'C\'/BC = C\'A\'/CA = k (tỉ số đồng dạng).']),
 ('anim','similar'),
 ('text','Định lí',['Đường thẳng song song với một cạnh, cắt hai cạnh còn lại,','tạo ra tam giác mới đồng dạng với tam giác đã cho.']),
 ('summary',['Viết đúng thứ tự đỉnh tương ứng','Tỉ số chu vi = k'])]
S['b34'] = [('title','Bài 34. Ba trường hợp đồng dạng'),
 ('text','Ba trường hợp',['c.c.c: ba cạnh tương ứng tỉ lệ.','c.g.c: hai cạnh tỉ lệ và góc xen giữa bằng nhau.','g.g: hai góc tương ứng bằng nhau.']),
 ('anim','similar'),
 ('example','Cạnh 4, 6, 8 và 6, 9, 12: có đồng dạng không?',['6/4 = 9/6 = 12/8 = 1,5','Đồng dạng (c.c.c)']),
 ('summary',['g.g là trường hợp dùng nhiều nhất','c.g.c: góc phải XEN GIỮA'])]
S['b35'] = [('title','Bài 35. Định lí Pythagore và ứng dụng'),
 ('formula','Định lí Pythagore',['△ABC vuông tại A ⇒ BC² = AB² + AC²','Đảo: BC² = AB² + AC² ⇒ vuông tại A']),
 ('anim','pyth'),
 ('example','Thang 5 m, chân cách tường 3 m. Đầu thang cao bao nhiêu?',['h² = 5² − 3² = 16','h = 4 m']),
 ('summary',['Bộ ba quen thuộc: 3-4-5, 5-12-13, 8-15-17','Cạnh huyền là cạnh lớn nhất'])]
S['b36'] = [('title','Bài 36. Đồng dạng của tam giác vuông'),
 ('text','Hai tam giác vuông đồng dạng nếu',['có một góc nhọn bằng nhau; hoặc','hai cạnh góc vuông tỉ lệ; hoặc','cạnh huyền và một cạnh góc vuông tỉ lệ.']),
 ('anim','similar'),
 ('formula','Hệ quả',['Tỉ số đường cao = k','Tỉ số diện tích = k²','AH² = BH · CH']),
 ('summary',['Diện tích tỉ lệ k², không phải k'])]
S['b37'] = [('title','Bài 37. Hình đồng dạng'),
 ('text','Hình đồng dạng phối cảnh',['Hình H\' là ảnh của H qua phép vị tự tâm O, tỉ số k > 0:','M\' thuộc tia OM và OM\' = k · OM.']),
 ('anim','homothety'),
 ('text','Trong thực tế',['Ảnh phóng to, thu nhỏ; bản đồ; mô hình.','Hai hình vuông, hai đường tròn bất kì luôn đồng dạng.']),
 ('summary',['Hai hình chữ nhật bất kì KHÔNG luôn đồng dạng'])]
S['b38'] = [('title','Bài 38. Hình chóp tam giác đều'),
 ('text','Hình chóp tam giác đều S.ABC',['Đáy là tam giác đều; các cạnh bên bằng nhau.','Mặt bên là các tam giác cân bằng nhau.','Chân đường cao là tâm của tam giác đáy.']),
 ('anim','pyramid',3),
 ('formula','Công thức',['Sxq = p · d','V = ⅓ · S đáy · h']),
 ('example','Cạnh đáy 6 cm, trung đoạn 5 cm. Tính Sxq.',['p = 9 cm','Sxq = 9 · 5 = 45 cm²']),
 ('summary',['Dùng trung đoạn, không dùng cạnh bên','Đừng quên hệ số ⅓ khi tính thể tích'])]
S['b39'] = [('title','Bài 39. Hình chóp tứ giác đều'),
 ('text','Hình chóp tứ giác đều S.ABCD',['Đáy là hình vuông; bốn cạnh bên bằng nhau.','Bốn mặt bên là các tam giác cân bằng nhau.']),
 ('anim','pyramid',4),
 ('formula','Công thức',['Sxq = p · d   (p = 2a)','V = ⅓ · a² · h','d² = h² + (a/2)²']),
 ('example','Đáy cạnh 10 cm, cao 12 cm. Tính V và Sxq.',['V = ⅓ · 100 · 12 = 400 cm³','d = √(144 + 25) = 13 ⇒ Sxq = 20 · 13 = 260 cm²']),
 ('summary',['Nửa chu vi đáy × trung đoạn = Sxq'])]
SCRIPTS = S
