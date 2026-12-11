# Phân tích và thiết kế: dọn danh sách đơn tại chỗ

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `remove_cancelled` | ds đơn (list) | xóa tại chỗ mọi đơn đã hủy, giữ thứ tự các đơn còn lại; trả về số đơn đã xóa |  Đơn hủy đứng liền nhau: Ví dụ trong kịch bản có `GF2`, `GF3` cùng hủy liền nhau; không được bỏ sót. Không có đơn hủy, hoặc toàn bộ đều hủy: Trả 0 và list giữ nguyên, hoặc list thành rỗng. |
| `keep_last` | ds đơn (list), số đơn cần giữ (int) | giữ lại tại chỗ `k` đơn cuối list theo đúng thứ tự; trả về số đơn đã bỏ |  k ở biên, k lớn hơn hoặc bằng số đơn: giữ nguyên, trả 0; k bằng 0 hoặc âm: list thành rỗng |
| `cleanup_message` | ds đơn (list), số đơn cần giữ (int) | in ra "Đã xóa ... đơn hủy, bỏ ... đơn cũ, còn ... đơn" | Không có đơn hủy, hoặc toàn bộ đều hủy: Trả 0 và list giữ nguyên, hoặc list thành rỗng. k lớn hơn hoặc bằng số đơn: giữ nguyên, trả 0; k bằng 0 hoặc âm: list thành rỗng |

## 2. Bản cũ: vì sao bỏ sót, số tham chiếu phải dịch
vd: [363, 67, 69, 99, 444]
nếu chỉ lấy các phần tử > 70 thì dùng remove, gặp 67 xóa, 69 đẩy sang, thế là khi duyệt hết ds, vẫn sót 69 trong mảng, ta mất 1 lượt để dịch 69 sang, mất thêm 2 lượt dịch nốt 99 và 444 sang, tổng cộng mất 3 lượt tham chiếu

## 3. Cách dọn một lượt; chạy tay ví dụ

| Bước | Chỉ số đọc | Chỉ số ghi | List |
|---|---|---|---|
| Ban đầu       | - | 0 | GF1, GF2, GF3, GF4, GF5, GF6, GF7 |
| Đọc GF1 (giữ) | 0 | 1 | GF1, GF2, GF3, GF4, GF5, GF6, GF7 |
| Đọc GF2 (hủy) | 1 | 1 | GF1, GF2, GF3, GF4, GF5, GF6, GF7 |
| Đọc GF3 (hủy) | 2 | 1 | GF1, GF2, GF3, GF4, GF5, GF6, GF7 |
| Đọc GF4 (giữ) | 3 | 2 | GF1, GF4, GF3, GF4, GF5, GF6, GF7 |
| Đọc GF5 (giữ) | 4 | 3 | GF1, GF4, GF5, GF4, GF5, GF6, GF7 |
| Đọc GF6 (hủy) | 5 | 3 | GF1, GF4, GF5, GF4, GF5, GF6, GF7 |
| Đọc GF7 (giữ) | 6 | 4 | GF1, GF4, GF5, GF7, GF5, GF6, GF7 |

rồi chỉ cần xóa phần thừa từ vị trí 4 đến cuối list


## 4. keep_last có ghi đè không
Không bị ghi đè vì luôn đọc phần tử trước rồi mới ghi vào vị trí phía trước, những phần tử chưa đọc nằm phía sau nên đc giữ nguyên, để đấy

## 5. Bộ dữ liệu thử

| Dữ liệu | Kết quả mong đợi | Kết quả chạy thật |
|---|---|---|
| [("GF1", "DONE"), ("GF2", "CANCELLED"), ("GF3", " cancelled "), ("GF4", "DONE"), ("GF5", "PENDING"), ("GF6", "Cancelled"), ("GF7", "DONE")] | Xóa 3 đơn hủy, còn GF1, GF4, GF5, GF7 | Xóa 3 đơn hủy, danh sách còn 4 đơn |
| 4 đơn còn lại, k = 3 | Bỏ GF1, giữ GF4, GF5, GF7 | Bỏ 1 đơn, còn 3 đơn |
| Kiểm tra same is orders | True, vì chỉnh sửa trực tiếp list cũ | True |
| 200.000 đơn, giữ k = 1000 | Xóa 66667 đơn hủy, bỏ 132333 đơn cũ, còn 1000 đơn | Xóa 66667 đơn hủy, bỏ 132333 đơn cũ, còn 1000 đơn; đơn đầu GF198500 |

## 6. Độ phức tạp

| Cách | Thời gian | Bộ nhớ phụ |
|---|---|---|
| Bản cũ | O(n^2) vì mỗi lần gọi remove(), Python phải tìm đơn cần xóa, sau khi xóa, các đơn phía lại sau phải dịch sang trái lấp chỗ trống, và trường hợp xấu nhất, mỗi lần xóa phải xử lý gần n phần tử và có thể xóa gần n lần | O(1) vì chỉ dùng biến order để lấy từng đơn rồi dùng remove |
| remove_cancelled | O(n) vì phải xét cả ds để đối chiếu tìm ra những đơn có trạng thái huy | O(1) vì chỉ mất bước để tạo biến như read, write |
| keep_last | O(n) vì phải chuyển các đơn được giữ về lại đầu ds | O(1) vì chỉ mất bước để tạo biến như read, write |