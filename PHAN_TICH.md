# Phản biện mã do AI viết: thống kê chi tiêu theo nhóm lồng nhau

## 1. Các bộ dữ liệu thử

| Bộ | Dữ liệu | Hàm | Kết quả đúng | Kết quả của mã AI | Đúng / Sai | Sau khi sửa |
|---|---|---|---|---|---|---|
| 1 | [-100, 200] | total_spending | 100 | 200 | Sai | 100 |
| 2 | [[100, -40]] | total_spending, count_transactions | 60, 2 | 100, 3 | Sai | 60, 2 |
| 3 | [10, [20, [30]]] | count_transactions | 3 | 5 | Sai | 3 |
| 4 | [10, [], 20] | count_transactions | 2 | 3 | Sai | 2 |
| 5 | [[[[1]]], [2]] | deepest_level | 4 | 2 | Sai | 4 |
| 6 | Dữ liệu lồng 5.000 cấp, có giao dịch 1 ở trong cùng | deepest_level | 5000 | RecursionError | Sai | 5000 |

## 2. Các lỗi tìm được

| Lỗi | Bộ dữ liệu làm lộ lỗi | Dòng lệnh gây lỗi | Nguyên nhân |
|---|---|---|---|
| 1 | Bộ 1 | elif item > 0: | Chỉ cộng số dương nên bỏ qua giao dịch âm |
| 2 | Bộ 2, 3, 4 | count += 1 + count_transactions(item) | Cộng thêm 1 cho nhóm con, trong khi nhóm chỉ dùng để phân loại, không phải giao dịch |
| 3 | Bộ 5 | deepest = deepest_level(item) + 1 | Mỗi nhóm con đều ghi đè kết quả trước đó nên kết quả cuối cùng phụ thuộc vào vị trí nhóm con trong list |

### Chạy tay lỗi 1
Dữ liệu: items = [-100, 200]
Code AI:
total = 0# Gặp -100: không lớn hơn 0 nên bỏ qua# Gặp 200: cộng vào totaltotal = 200

Kết quả AI trả về 200, nhưng kết quả đúng phải là:
-100 + 200 = 100

Nguyên nhân: Tiền hoàn là giao dịch âm nên phải được cộng vào tổng để trừ đi khoản chi tiêu

### Chạy tay lỗi 2
Dữ liệu: items = [[100, -40]]

Kết quả đúng:
- Nhóm ngoài cùng chứa một nhóm con
- Nhóm con có hai giao dịch: 100 và -40
- Tổng giao dịch: 2
- Tổng tiền: 60
Code AI tính số giao dịch:
count = 0
count = 1 + 2
# Gặp nhóm con: cộng 1
# Trong nhóm con có 2 giao dịch: cộng tiếp 2

Kết quả AI là 3, trong khi kết quả đúng là 2

Nguyên nhân: Dòng count += 1 + count_transactions(item) đã tính nhóm con thành một giao dịch

### Chạy tay lỗi 3
Dữ liệu: items = [[[[1]]], [2]]

Độ sâu đúng là 4 vì nhóm đầu tiên có 4 cấp, còn nhóm thứ hai chỉ có 2 cấp

Code AI xử lý:
1. Gặp nhóm đầu tiên, kết quả độ sâu là 4
2. Gặp nhóm thứ hai, kết quả bị ghi đè thành 2
3. Kết thúc hàm và trả về 2
Kết quả đúng phải là 4

Nguyên nhân: Hàm cần so sánh độ sâu của từng nhóm con và giữ lại giá trị lớn nhất, thay vì ghi đè kết quả liên tục

### Ba câu hỏi kiểm tra cho hàm chứa lỗi
1. Hàm total_spending()
- Trường hợp cơ sở: List rỗng trả về 0
- Bước kết hợp: Cộng tất cả số tiền, kể cả số âm
- Tiến triển: Gặp nhóm con thì gọi lại hàm để tính tổng bên trong
2. Hàm count_transactions()
- Trường hợp cơ sở: List rỗng trả về 0
- Bước kết hợp: Cộng số giao dịch trong các nhóm con
- Tiến triển: Gặp nhóm con thì gọi đệ quy, không tính nhóm con là giao dịch
3. Hàm deepest_level()
- Trường hợp cơ sở: List không có nhóm con trả về 1
- Bước kết hợp: Lấy độ sâu lớn nhất của các nhóm con cộng 1
- Tiến triển: Gặp nhóm con thì gọi đệ quy để kiểm tra độ sâu bên trong

## 3. Độ sâu call stack

Dữ liệu lồng d cấp cần d tầng. Báo RecursionError từ khoảng 1000 cấp (Python 3.12.10, đã thử với 1000 cấp).

## 4. Nhật ký giữ – sửa – loại bỏ

| Phần trong mã của AI | Quyết định (giữ / sửa / loại bỏ) | Lý do |
|---|---|---|
| Cách nhận biết nhóm con `type(item) == list` | Giữ | Nhận biết đúng phần tử là danh sách con |
| `elif item > 0` trong total_spending | Sửa | 	Phải cộng cả số âm vì đó có thể là khoản hoàn tiền |
| `count += 1 + count_transactions(item)` | Sửa | Không cộng thêm 1 vì nhóm con không phải giao dịch |
| `deepest = deepest_level(item) + 1` | Sửa | Phải lấy độ sâu lớn nhất, không ghi đè kết quả ở mỗi nhóm con |
| Lời giải thích "xử lý được mọi độ sâu" | Bỏ | Đệ quy Python có giới hạn, dữ liệu quá sâu có thể gây RecursionError |

## 5. Giải pháp thứ hai

Ý tưởng: Không dùng đệ quy mà dùng một danh sách stack để lưu các nhóm cần kiểm tra. Lấy từng nhóm ra, nếu gặp nhóm con thì đưa vào stack, nếu gặp số thì cộng vào tổng

Mã giả:
    total = 0
    stack = [items]

    Trong khi stack còn phần tử:
        Lấy một nhóm ra khỏi stack
        Duyệt từng phần tử trong nhóm:
            Nếu là danh sách:
                Đưa danh sách đó vào stack
            Ngược lại:
                Cộng số đó vào total

    Trả về total

| Tiêu chí | total_spending (đệ quy, đã sửa) | total_spending_loop |
|---|---|---|
| Thời gian (Big-O) | O(n) | O(n) |
| Bộ nhớ phụ (Big-O) | O(d) | O(n) |
| Độ sâu dữ liệu chịu được | Bị giới hạn bởi đệ quy Python | Có thể xử lý 5.000 cấp nếu đủ bộ nhớ |
| Dễ đọc | Dễ hiểu, code ngắn | Dài hơn một chút |
| Phù hợp với dữ liệu thường / dữ liệu lỗi | Phù hợp dữ liệu thường 2–3 cấp, không phù hợp dữ liệu quá sâu | Phù hợp cả dữ liệu thường và dữ liệu lỗi 5.000 cấp |

Giải pháp chọn cho màn hình và lý do: Chọn total_spending_loop vì giải pháp này không dùng đệ quy, tránh được lỗi RecursionError khi dữ liệu lồng sâu 5.000 cấp. Code dài hơn nhưng an toàn hơn khi xử lý dữ liệu lỗi
