
# PHÂN TÍCH BÀI 11 - GIẢM GIÁ HÀNG LOẠT

## 1. Phân tích Input/Output

### 1.1. Hàm discounted_price(price, percent)

- Input:
  - price: số nguyên, là giá niêm yết của sản phẩm.
  - percent: số nguyên từ 1 đến 90, là phần trăm giảm giá.
- Output:
  - Trả về một số nguyên là giá sau giảm.
  - Giá được làm tròn xuống đến nghìn đồng và không thấp hơn 1.000 đồng.
- Trường hợp lỗi:
  - Nếu percent nhỏ hơn 1 hoặc lớn hơn 90, báo ValueError với thông báo: "Phần trăm giảm phải từ 1 đến 90."

### 1.2. Hàm apply_discount_in_place(prices, percent)

- Input:
  - prices: list các số nguyên, chứa giá sản phẩm.
  - percent: số nguyên từ 1 đến 90.
- Output:
  - Cập nhật trực tiếp giá mới trên list prices.
  - Không trả về list, giá trị trả về là None.
- Trường hợp lỗi:
  - Nếu percent không hợp lệ, báo ValueError trước khi thay đổi list.
  - Nếu prices là list rỗng, hàm chạy bình thường và không thay đổi gì.

### 1.3. Hàm discounted_copy(prices, percent)

- Input:
  - prices: list các số nguyên.
  - percent: số nguyên từ 1 đến 90.
- Output:
  - Trả về một list mới chứa giá sau giảm theo đúng thứ tự ban đầu.
  - List prices gốc không bị thay đổi.
- Trường hợp lỗi:
  - Nếu percent không hợp lệ, discounted_price sẽ báo ValueError.
  - Nếu prices rỗng, trả về list rỗng [].

### 1.4. Hàm total_after_discount(prices, percent)

- Input:
  - prices: list các số nguyên.
  - percent: số nguyên từ 1 đến 90.
- Output:
  - Trả về một số nguyên là tổng giá sau giảm của tất cả sản phẩm.
  - Không tạo list mới.
- Trường hợp lỗi:
  - Nếu percent không hợp lệ, discounted_price sẽ báo ValueError.
  - Nếu prices rỗng, trả về 0.

## 2. Thiết kế giải pháp

### 2.1. Công thức giảm giá và làm tròn

Đầu tiên tính giá sau giảm bằng phép chia nguyên:

Giá tạm = price * (100 - percent) // 100

Sau đó làm tròn xuống đến nghìn đồng:

Giá sau làm tròn = Giá tạm // 1000 * 1000

Cuối cùng đảm bảo giá sàn:

Nếu giá sau làm tròn nhỏ hơn 1.000 thì lấy 1.000.

Ví dụ với mức giảm 15%:

- Giá 259.000:
  - Giá tạm = 259000 * 85 // 100 = 220150.
  - Giá sau làm tròn = 220150 // 1000 * 1000 = 220000.

- Giá 99.000:
  - Giá tạm = 99000 * 85 // 100 = 84150.
  - Giá sau làm tròn = 84150 // 1000 * 1000 = 84000.

- Giá 1.500:
  - Giá tạm = 1500 * 85 // 100 = 1275.
  - Giá sau làm tròn = 1275 // 1000 * 1000 = 1000.

Công thức chỉ sử dụng phép tính số nguyên, không dùng phép làm tròn gần nhất.

### 2.2. Bộ nhớ của apply_discount_in_place

Hàm sửa trực tiếp các phần tử trong list ban đầu, không tạo list mới.

Trước khi gọi:

prices ──────> [259000, 99000, 1490000, 1500]

Sau khi gọi:

prices ──────> [220000, 84000, 1266000, 1000]

Trong bộ nhớ vẫn chỉ có 1 list. Tên biến prices vẫn trỏ tới list ban đầu, nhưng các phần tử đã được thay đổi.

### 2.3. Bộ nhớ của discounted_copy

Hàm tạo một list mới để lưu kết quả, không sửa list ban đầu.

Sau khi gọi:

prices ──────> [259000, 99000, 1490000, 1500]

result ──────> [220000, 84000, 1266000, 1000]

Trong bộ nhớ có 2 list khác nhau. Biến prices trỏ tới list gốc, biến result trỏ tới list mới.

### 2.4. Bộ nhớ của total_after_discount

Hàm chỉ cần một biến total để cộng dồn kết quả.

Sau khi gọi:

prices ──────> [259000, 99000, 1490000, 1500]

total = 1571000

Trong bộ nhớ vẫn chỉ có 1 list ban đầu. Không tạo thêm list nào, chỉ sử dụng một biến số nguyên để lưu tổng.

## 3. Phân tích kiểm tra percent và tính an toàn

Hàm discounted_price kiểm tra percent ở đầu hàm.

Với 200.000 sản phẩm, khi gọi discounted_copy, hàm discounted_price được gọi 200.000 lần nên phép kiểm tra percent cũng chạy 200.000 lần.

Việc kiểm tra này không làm thay đổi Big-O vì mỗi lần kiểm tra chỉ thực hiện một số phép so sánh có thời gian O(1). Tổng thời gian vẫn là O(n).

Đối với apply_discount_in_place, hàm kiểm tra percent trước vòng lặp. Vì vậy nếu percent sai, chương trình báo ValueError ngay lập tức và không sửa bất kỳ phần tử nào trong list.

Việc kiểm tra trước giúp tránh tình trạng list bị giảm giá một nửa rồi mới phát hiện phần trăm không hợp lệ.

## 4. Độ phức tạp Big-O

Gọi n là số sản phẩm trong gian hàng.

| Hàm | Thời gian | Bộ nhớ phụ |
|---|---|---|
| discounted_price | O(1) | O(1) |
| apply_discount_in_place | O(n) | O(1) |
| discounted_copy | O(n) | O(n) |
| total_after_discount | O(n) | O(1) |

Giải thích:

- discounted_price chỉ thực hiện một số phép tính và so sánh cố định nên thời gian O(1).
- apply_discount_in_place duyệt qua n sản phẩm và cập nhật trực tiếp từng phần tử, không tạo list mới nên bộ nhớ phụ O(1).
- discounted_copy duyệt qua n sản phẩm và tạo list mới có n phần tử nên bộ nhớ phụ O(n).
- total_after_discount duyệt qua n sản phẩm và cộng dồn vào một biến total nên bộ nhớ phụ O(1).

Với 200.000 sản phẩm, discounted_copy tạo thêm một list chứa 200.000 phần tử.

Màn hình Áp dụng không nên gọi discounted_copy rồi gán đè vì cách đó tạo thêm một list mới gồm 200.000 phần tử, gây tốn bộ nhớ không cần thiết.

Thay vào đó, apply_discount_in_place sửa trực tiếp từng phần tử trong list cũ, giúp tiết kiệm bộ nhớ.
