# Kịch bản video lý thuyết cho 32 bài Toán 9 (chữ Unicode, không cần LaTeX)
S = {}
S['b1'] = [('title','Bài 1. Khái niệm phương trình và hệ hai phương trình bậc nhất hai ẩn'),
 ('text','Phương trình bậc nhất hai ẩn',['Có dạng ax + by = c, trong đó a khác 0 hoặc b khác 0.','Cặp số (x₀; y₀) là nghiệm nếu thay vào ta được đẳng thức đúng.','Mỗi phương trình bậc nhất hai ẩn có vô số nghiệm.']),
 ('anim','lineeq'),
 ('text','Hệ hai phương trình bậc nhất hai ẩn',['Gồm hai phương trình bậc nhất với cùng hai ẩn x, y.','Nghiệm của hệ là nghiệm chung của cả hai phương trình.']),
 ('example','Cặp số (2; 1) có là nghiệm của hệ gồm x + y = 3 và x − y = 1 không?',['2 + 1 = 3: đúng','2 − 1 = 1: đúng','Vậy (2; 1) là nghiệm của hệ']),
 ('summary',['Phương trình bậc nhất hai ẩn có vô số nghiệm','Nghiệm của hệ phải thỏa mãn cả hai phương trình'])]
S['b2'] = [('title','Bài 2. Giải hệ hai phương trình bậc nhất hai ẩn'),
 ('text','Phương pháp thế',['Bước 1: từ một phương trình, biểu diễn một ẩn theo ẩn kia.','Bước 2: thế vào phương trình còn lại để được phương trình một ẩn.','Bước 3: giải rồi suy ra ẩn còn lại.']),
 ('text','Phương pháp cộng đại số',['Nhân hai vế với số thích hợp để hệ số của một ẩn bằng nhau hoặc đối nhau.','Cộng hoặc trừ từng vế hai phương trình để khử ẩn đó.']),
 ('example','Giải hệ gồm 3x + 2y = 7 và x − 2y = −3.',['Cộng từng vế: 4x = 4, suy ra x = 1','Thay vào: 1 − 2y = −3, suy ra y = 2','Nghiệm của hệ là (1; 2)']),
 ('anim','system','cat'),('anim','system','song'),
 ('summary',['Thế: đưa về phương trình một ẩn','Cộng đại số: khử bớt một ẩn','Hệ có một nghiệm, vô nghiệm hoặc vô số nghiệm'])]
S['b3'] = [('title','Bài 3. Giải bài toán bằng cách lập hệ phương trình'),
 ('text','Các bước giải',['Bước 1: chọn hai ẩn, đặt điều kiện, lập hai phương trình.','Bước 2: giải hệ phương trình.','Bước 3: đối chiếu điều kiện rồi trả lời.']),
 ('anim','cars'),
 ('example','Hai xe cách nhau 180 km, đi ngược chiều, gặp nhau sau 2 giờ. Xe thứ nhất nhanh hơn 10 km/h.',['x + y = 180 : 2 = 90','x − y = 10','x = 50, y = 40']),
 ('summary',['Nhớ đơn vị và điều kiện của ẩn','Mỗi dữ kiện cho một phương trình'])]
S['b4'] = [('title','Bài 4. Phương trình quy về phương trình bậc nhất một ẩn'),
 ('text','Phương trình tích',['Muốn giải A · B = 0, ta giải A = 0 và B = 0 rồi lấy tất cả các nghiệm.']),
 ('anim','prod'),
 ('text','Phương trình chứa ẩn ở mẫu',['Bước 1: tìm điều kiện xác định.','Bước 2: quy đồng mẫu rồi khử mẫu.','Bước 3: giải phương trình vừa nhận được.','Bước 4: đối chiếu điều kiện rồi kết luận.']),
 ('example','Giải phương trình 6/(x − 1) = 3.',['Điều kiện: x ≠ 1','6 = 3(x − 1)','x − 1 = 2, suy ra x = 3','x = 3 thỏa mãn điều kiện']),
 ('summary',['Không chia hai vế cho biểu thức có thể bằng 0','Luôn đối chiếu điều kiện xác định'])]
S['b5'] = [('title','Bài 5. Bất đẳng thức và tính chất'),
 ('text','Bất đẳng thức',['Hệ thức dạng a < b, a > b, a ≤ b hoặc a ≥ b là bất đẳng thức.','Bắc cầu: nếu a < b và b < c thì a < c.']),
 ('formula','Tính chất',['a < b  ⇒  a + c < b + c','a < b và c > 0  ⇒  ac < bc','a < b và c < 0  ⇒  ac > bc']),
 ('anim','ineq'),
 ('example','Cho a > b. So sánh 3 − 2a và 3 − 2b.',['Nhân với −2: −2a < −2b','Cộng 3: 3 − 2a < 3 − 2b']),
 ('summary',['Cộng cùng một số: giữ chiều','Nhân với số dương: giữ chiều','Nhân với số âm: đổi chiều'])]
S['b6'] = [('title','Bài 6. Bất phương trình bậc nhất một ẩn'),
 ('text','Định nghĩa',['Bất phương trình dạng ax + b > 0, với a khác 0, là bất phương trình bậc nhất một ẩn.','Cũng có thể gặp dấu <, ≤ hoặc ≥.']),
 ('text','Cách giải',['Chuyển hạng tử tự do sang vế kia và đổi dấu.','Chia hai vế cho hệ số của x.','Nếu hệ số âm thì phải đổi chiều bất phương trình.']),
 ('anim','ray'),
 ('example','Giải bất phương trình −3x + 6 ≥ 0.',['−3x ≥ −6','x ≤ 2 (chia cho −3 nên đổi chiều)']),
 ('summary',['Chuyển vế thì đổi dấu','Chia cho số âm thì đổi chiều'])]
S['b7'] = [('title','Bài 7. Căn bậc hai và căn thức bậc hai'),
 ('text','Căn bậc hai',['Căn bậc hai của số a không âm là số x sao cho x² = a.','Số dương a có hai căn bậc hai là √a và −√a.','√a là căn bậc hai số học, luôn không âm.']),
 ('anim','root'),
 ('formula','Căn thức bậc hai',['√A xác định khi A ≥ 0','√(A²) = A nếu A ≥ 0','√(A²) = −A nếu A < 0']),
 ('example','Tìm điều kiện của x để √(2x − 6) xác định.',['2x − 6 ≥ 0','x ≥ 3']),
 ('summary',['√25 = 5, không phải ±5','Biểu thức dưới căn phải không âm','Khai căn của bình phương: nhớ dấu giá trị tuyệt đối'])]
S['b8'] = [('title','Bài 8. Khai căn bậc hai với phép nhân và phép chia'),
 ('formula','Quy tắc',['√A · √B = √(A · B)  với A ≥ 0, B ≥ 0','√A : √B = √(A : B)  với A ≥ 0, B > 0']),
 ('anim','rootmul'),
 ('example','Tính √2 · √18.',['= √(2 · 18)','= √36 = 6']),
 ('example','Tính √75 : √3.',['= √(75 : 3)','= √25 = 5']),
 ('summary',['Căn của tích bằng tích các căn','Căn của thương bằng thương các căn','Căn của tổng KHÔNG bằng tổng các căn'])]
S['b9'] = [('title','Bài 9. Biến đổi đơn giản và rút gọn biểu thức chứa căn thức bậc hai'),
 ('formula','Đưa thừa số ra ngoài, vào trong dấu căn',['√(a² · b) = a√b  với a ≥ 0, b ≥ 0','√72 = √(36 · 2) = 6√2','3√5 = √(9 · 5) = √45']),
 ('anim','spiral'),
 ('text','Trục căn thức ở mẫu',['Mẫu là √b: nhân cả tử và mẫu với √b.','Mẫu là √a − b: nhân cả tử và mẫu với √a + b.']),
 ('example','Trục căn thức ở mẫu của 6/√3.',['= 6√3 : 3','= 2√3']),
 ('summary',['Tách số dưới căn thành tích có thừa số chính phương','Chỉ cộng trừ các căn đồng dạng'])]
S['b10'] = [('title','Bài 10. Căn bậc ba và căn thức bậc ba'),
 ('text','Căn bậc ba',['Căn bậc ba của số a là số x sao cho x³ = a.','Mỗi số thực có đúng một căn bậc ba.','Căn bậc ba của số âm là số âm.']),
 ('anim','cbrt'),
 ('example','Tính ∛64 + ∛(−27).',['∛64 = 4 vì 4³ = 64','∛(−27) = −3','Kết quả: 4 − 3 = 1']),
 ('summary',['∛(A³) = A với mọi A','Không cần điều kiện cho biểu thức dưới căn bậc ba nguyên'])]
S['b11'] = [('title','Bài 11. Tỉ số lượng giác của góc nhọn'),
 ('anim','trig'),
 ('formula','Góc phụ nhau',['sin (90° − α) = cos α','tan (90° − α) = cot α']),
 ('formula','Giá trị đặc biệt',['sin 30° = cos 60° = ½','tan 45° = cot 45° = 1','tan 60° = cot 30° = √3']),
 ('example','Tam giác vuông tại A có AB = 3, AC = 4, BC = 5. Tính sin B và cos B.',['sin B = AC : BC = 4 : 5 = 0,8','cos B = AB : BC = 3 : 5 = 0,6']),
 ('summary',['Sin là đối chia huyền, cô sin là kề chia huyền','Tang là đối chia kề, cô tang là kề chia đối'])]
S['b12'] = [('title','Bài 12. Một số hệ thức giữa cạnh, góc trong tam giác vuông và ứng dụng'),
 ('text','Hai định lí',['Cạnh góc vuông bằng cạnh huyền nhân sin góc đối, hoặc nhân cos góc kề.','Cạnh góc vuông bằng cạnh góc vuông kia nhân tan góc đối, hoặc nhân cot góc kề.']),
 ('anim','tower'),
 ('example','Thang dài 4 m tạo với mặt đất góc 60°. Thang chạm tường ở độ cao bao nhiêu?',['h = 4 · sin 60°','h ≈ 3,46 m']),
 ('summary',['Vẽ hình, xác định góc và cạnh đã biết','Chọn tỉ số lượng giác nối cạnh đã biết với cạnh cần tìm'])]
S['b13'] = [('title','Bài 13. Mở đầu về đường tròn'),
 ('text','Đường tròn',['Đường tròn tâm O bán kính R gồm tất cả các điểm cách O một khoảng bằng R.']),
 ('anim','circle'),
 ('example','Hình chữ nhật có hai cạnh 6 cm và 8 cm. Bốn đỉnh thuộc đường tròn bán kính bao nhiêu?',['Đường chéo: √(36 + 64) = 10 cm','Bán kính: 10 : 2 = 5 cm']),
 ('summary',['So sánh khoảng cách đến tâm với bán kính','Đường tròn có một tâm đối xứng và vô số trục đối xứng'])]
S['b14'] = [('title','Bài 14. Cung và dây của một đường tròn'),
 ('text','Dây và cung',['Đoạn thẳng nối hai điểm của đường tròn là một dây.','Đường kính là dây lớn nhất.','Góc có đỉnh trùng với tâm gọi là góc ở tâm.']),
 ('anim','chord'),
 ('example','Đường tròn bán kính 5 cm, dây AB cách tâm 3 cm. Tính AB.',['Nửa dây: √(25 − 9) = 4 cm','AB = 2 · 4 = 8 cm']),
 ('summary',['Số đo cung nhỏ bằng số đo góc ở tâm chắn cung đó','Số đo cung lớn bằng 360° trừ số đo cung nhỏ'])]
S['b15'] = [('title','Bài 15. Độ dài của cung tròn. Diện tích hình quạt tròn và hình vành khuyên'),
 ('anim','sector'),
 ('formula','Công thức',['Độ dài cung: l = n/180 · π · R','Diện tích hình quạt: S = n/360 · π · R²','Diện tích vành khuyên: S = π · (R² − r²)']),
 ('example','Tính độ dài cung 60° của đường tròn bán kính 9 cm.',['l = 60/180 · π · 9','l = 3π cm']),
 ('summary',['Cung: chia cho 180. Hình quạt: chia cho 360','Diện tích quạt cũng bằng độ dài cung nhân bán kính, chia 2'])]
S['b16'] = [('title','Bài 16. Vị trí tương đối của đường thẳng và đường tròn'),
 ('anim','linecircle'),
 ('text','Tiếp tuyến',['Tiếp tuyến vuông góc với bán kính đi qua tiếp điểm.','Đường thẳng vuông góc với bán kính tại đầu mút trên đường tròn là tiếp tuyến.','Hai tiếp tuyến cắt nhau tại P thì P cách đều hai tiếp điểm.']),
 ('example','Đường tròn bán kính 6 cm, OP = 10 cm, PA là tiếp tuyến. Tính PA.',['Tam giác OAP vuông tại A','PA = √(100 − 36) = 8 cm']),
 ('summary',['So sánh khoảng cách d với bán kính R','Gặp tiếp tuyến: nghĩ ngay đến góc vuông'])]
S['b17'] = [('title','Bài 17. Vị trí tương đối của hai đường tròn'),
 ('anim','twocircles'),
 ('text','Tính chất đường nối tâm',['Hai đường tròn cắt nhau tại A, B: đường nối tâm là đường trung trực của AB.','Hai đường tròn tiếp xúc nhau: tiếp điểm nằm trên đường nối tâm.']),
 ('example','Hai đường tròn bán kính 5 cm và 3 cm, khoảng cách hai tâm 6 cm. Xét vị trí tương đối.',['5 + 3 = 8 và 5 − 3 = 2','2 < 6 < 8','Hai đường tròn cắt nhau']),
 ('summary',['So sánh khoảng cách hai tâm với tổng và hiệu hai bán kính'])]
S['b18'] = [('title','Bài 18. Hàm số y = ax² (a ≠ 0)'),
 ('text','Đồ thị',['Đồ thị là một parabol có đỉnh là gốc tọa độ O.','Trục đối xứng là Oy.']),
 ('anim','parabola'),
 ('example','Đồ thị y = ax² đi qua điểm (2; −2). Tìm a.',['−2 = a · 2²','a = −½']),
 ('summary',['a dương: parabol nằm phía trên trục hoành','a âm: parabol nằm phía dưới trục hoành','Lấy các cặp điểm đối xứng để vẽ nhanh'])]
S['b19'] = [('title','Bài 19. Phương trình bậc hai một ẩn'),
 ('formula','Công thức nghiệm',['ax² + bx + c = 0  (a ≠ 0)','Δ = b² − 4ac','x₁ = (−b + √Δ)/(2a);  x₂ = (−b − √Δ)/(2a)']),
 ('anim','quad'),
 ('example','Giải phương trình x² − 5x + 6 = 0.',['Δ = 25 − 24 = 1','x₁ = (5 + 1)/2 = 3','x₂ = (5 − 1)/2 = 2']),
 ('summary',['Tính biệt thức trước, xét dấu rồi mới tính nghiệm','Chú ý dấu của b và c khi thay số'])]
S['b20'] = [('title','Bài 20. Định lí Viète và ứng dụng'),
 ('formula','Định lí Viète',['x₁ + x₂ = −b/a','x₁ · x₂ = c/a']),
 ('text','Tính nhẩm nghiệm',['Nếu a + b + c = 0 thì phương trình có nghiệm 1 và c/a.','Nếu a − b + c = 0 thì phương trình có nghiệm −1 và −c/a.']),
 ('anim','viete'),
 ('example','Nhẩm nghiệm của 2x² − 7x + 5 = 0.',['2 − 7 + 5 = 0','x₁ = 1;  x₂ = 5/2']),
 ('summary',['Chỉ dùng Viète khi phương trình có nghiệm','Hai số có tổng S, tích P là nghiệm của x² − Sx + P = 0'])]
S['b21'] = [('title','Bài 21. Giải bài toán bằng cách lập phương trình'),
 ('text','Các bước',['Bước 1: chọn ẩn, đặt điều kiện, lập phương trình.','Bước 2: giải phương trình bậc hai.','Bước 3: loại nghiệm không thỏa mãn rồi trả lời.']),
 ('anim','garden'),
 ('example','Gửi 100 triệu đồng, sau 2 năm được 121 triệu đồng, lãi nhập gốc. Tìm lãi suất năm.',['100 · (1 + x)² = 121','1 + x = 1,1','x = 0,1 = 10%']),
 ('summary',['Kiểm tra điều kiện của ẩn trước khi kết luận','Đổi đơn vị thời gian cho thống nhất'])]
S['b22'] = [('title','Bài 22. Bảng tần số và biểu đồ tần số'),
 ('text','Tần số',['Tần số của một giá trị là số lần giá trị đó xuất hiện trong mẫu dữ liệu.','Tổng các tần số bằng cỡ mẫu.']),
 ('anim','bars'),
 ('example','Dãy số liệu 5; 7; 7; 8; 5; 7; 9. Tìm tần số của giá trị 7.',['Giá trị 7 xuất hiện 3 lần','Tần số bằng 3']),
 ('summary',['Đếm cẩn thận rồi cộng lại để kiểm tra','Chiều cao cột cho biết tần số'])]
S['b23'] = [('title','Bài 23. Bảng tần số tương đối và biểu đồ tần số tương đối'),
 ('text','Tần số tương đối',['Tần số tương đối bằng tần số chia cho cỡ mẫu, viết dưới dạng phần trăm.','Tổng các tần số tương đối bằng 100%.']),
 ('anim','pie'),
 ('example','Trong 40 học sinh có 14 bạn đi xe đạp. Tính tần số tương đối.',['14 : 40 = 0,35','Tần số tương đối là 35%']),
 ('summary',['Tần số tương đối giúp so sánh các mẫu có cỡ khác nhau','Mỗi 1% ứng với 3,6° trên biểu đồ quạt'])]
S['b24'] = [('title','Bài 24. Bảng tần số, tần số tương đối ghép nhóm và biểu đồ'),
 ('text','Ghép nhóm',['Khi có nhiều giá trị khác nhau, ta chia dữ liệu thành các nhóm.','Nhóm từ a đến b gồm các giá trị lớn hơn hoặc bằng a và nhỏ hơn b.','Tần số của nhóm là số giá trị thuộc nhóm đó.']),
 ('anim','histo'),
 ('example','Nhóm từ 160 đến 165 có 12 bạn trong 40 bạn. Tính tần số tương đối và giá trị đại diện.',['12 : 40 = 30%','Giá trị đại diện: (160 + 165) : 2 = 162,5']),
 ('summary',['Đầu mút phải không thuộc nhóm','Mỗi giá trị chỉ thuộc đúng một nhóm'])]
S['b25'] = [('title','Bài 25. Phép thử ngẫu nhiên và không gian mẫu'),
 ('text','Khái niệm',['Phép thử ngẫu nhiên: không đoán trước được kết quả, nhưng biết mọi kết quả có thể.','Không gian mẫu là tập hợp tất cả các kết quả có thể.']),
 ('anim','grid'),
 ('example','Hộp có ba thẻ 1, 2, 3. Rút lần lượt hai thẻ, không trả lại. Có bao nhiêu kết quả?',['Lần đầu có 3 cách, lần sau còn 2 cách','3 · 2 = 6 kết quả']),
 ('summary',['Liệt kê bằng bảng hoặc sơ đồ cây để không sót','Để ý thứ tự và việc có trả lại hay không'])]
S['b26'] = [('title','Bài 26. Xác suất của biến cố liên quan tới phép thử'),
 ('text','Cách tính',['Các kết quả phải đồng khả năng.','Xác suất bằng số kết quả thuận lợi chia cho tổng số kết quả.']),
 ('anim','urn'),
 ('example','Gieo hai con xúc xắc. Tính xác suất để tổng số chấm bằng 7.',['Không gian mẫu có 36 kết quả','Có 6 kết quả thuận lợi','Xác suất = 6/36 = 1/6']),
 ('summary',['Bước 1: đếm không gian mẫu','Bước 2: đếm kết quả thuận lợi','Bước 3: lập tỉ số'])]
S['b27'] = [('title','Bài 27. Góc nội tiếp'),
 ('text','Định nghĩa',['Góc nội tiếp có đỉnh nằm trên đường tròn, hai cạnh chứa hai dây của đường tròn.']),
 ('anim','inscribed'),
 ('text','Hệ quả',['Các góc nội tiếp cùng chắn một cung thì bằng nhau.','Góc nội tiếp chắn nửa đường tròn là góc vuông.']),
 ('example','Góc nội tiếp chắn cung có số đo 80°. Tính số đo góc.',['80° : 2 = 40°']),
 ('summary',['Góc nội tiếp bằng nửa số đo cung bị chắn','Bằng nửa góc ở tâm cùng chắn cung nhỏ đó'])]
S['b28'] = [('title','Bài 28. Đường tròn ngoại tiếp và đường tròn nội tiếp của một tam giác'),
 ('anim','tricircle'),
 ('text','Trường hợp đặc biệt',['Tam giác vuông: tâm đường tròn ngoại tiếp là trung điểm cạnh huyền.','Tam giác đều: hai tâm trùng nhau.','Tam giác đều: bán kính ngoại tiếp gấp đôi bán kính nội tiếp.']),
 ('example','Tam giác vuông có hai cạnh góc vuông 6 cm và 8 cm. Tính bán kính đường tròn ngoại tiếp.',['Cạnh huyền: √(36 + 64) = 10 cm','R = 10 : 2 = 5 cm']),
 ('summary',['Ngoại tiếp: trung trực, đi qua ba đỉnh','Nội tiếp: phân giác, tiếp xúc ba cạnh'])]
S['b29'] = [('title','Bài 29. Tứ giác nội tiếp'),
 ('text','Định nghĩa',['Tứ giác có bốn đỉnh nằm trên một đường tròn gọi là tứ giác nội tiếp.']),
 ('anim','cyclic'),
 ('text','Hình chữ nhật và hình vuông',['Luôn nội tiếp được đường tròn.','Tâm là giao điểm hai đường chéo, bán kính bằng nửa đường chéo.']),
 ('example','Tứ giác nội tiếp ABCD có góc A bằng 75°. Tính góc C.',['Góc C = 180° − 75°','Góc C = 105°']),
 ('summary',['Tổng hai góc đối của tứ giác nội tiếp bằng 180°'])]
S['b30'] = [('title','Bài 30. Đa giác đều'),
 ('text','Định nghĩa',['Đa giác đều có các cạnh bằng nhau và các góc bằng nhau.','Các đỉnh của nó cùng nằm trên một đường tròn.']),
 ('anim','polygon'),
 ('example','Tính số đo mỗi góc của ngũ giác đều.',['Tổng các góc: 3 · 180° = 540°','Mỗi góc: 540° : 5 = 108°']),
 ('summary',['Phép quay giữ đa giác đều n cạnh: góc quay là bội của 360° : n','Hình thoi, hình chữ nhật chưa chắc là đa giác đều'])]
S['b31'] = [('title','Bài 31. Hình trụ và hình nón'),
 ('text','Cách tạo thành',['Quay hình chữ nhật quanh một cạnh, ta được hình trụ.','Quay tam giác vuông quanh một cạnh góc vuông, ta được hình nón.']),
 ('anim','cylcone'),
 ('formula','Công thức',['Hình trụ: Sxq = 2πrh;  V = πr²h','Hình nón: Sxq = πrl;  V = ⅓πr²h']),
 ('example','Hình nón có bán kính đáy 3 cm, chiều cao 4 cm. Tính đường sinh và thể tích.',['Đường sinh: √(9 + 16) = 5 cm','V = ⅓ · π · 9 · 4 = 12π cm³']),
 ('summary',['Hình nón: bình phương đường sinh bằng tổng bình phương bán kính và chiều cao','Đổi đơn vị trước khi tính'])]
S['b32'] = [('title','Bài 32. Hình cầu'),
 ('text','Hình cầu và mặt cầu',['Quay nửa hình tròn quanh đường kính, ta được hình cầu.','Mọi điểm trên mặt cầu cách tâm một khoảng bằng bán kính.']),
 ('anim','sphere'),
 ('formula','Công thức',['Diện tích mặt cầu: S = 4πR²','Thể tích hình cầu: V = 4/3 · πR³']),
 ('example','Tính thể tích hình cầu bán kính 3 cm.',['V = 4/3 · π · 27','V = 36π cm³']),
 ('summary',['Diện tích có bình phương, thể tích có lập phương','Gấp đôi bán kính thì thể tích gấp 8 lần'])]
SCRIPTS = S
