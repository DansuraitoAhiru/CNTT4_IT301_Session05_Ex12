"""Dọn danh sách đơn GrabFood của nhà hàng tại chỗ."""


def is_cancelled(status):
    """Có sẵn. True nếu trạng thái là đã hủy (không phân biệt hoa thường, bỏ khoảng trắng hai đầu)."""
    return status.strip().upper() == "CANCELLED"


def remove_cancelled(orders):
    """Xóa tại chỗ mọi đơn đã hủy khỏi orders (list các bộ (mã, trạng thái)), giữ thứ tự đơn còn lại; trả về số đơn đã xóa."""
    write = 0 # vị trí ghi đơn hợp lệ tiếp theo, vị trí trống sau khi phần tử bị xóa ấy
    for read in range(len(orders)):
        if not is_cancelled(orders[read][1]):    # nếu đơn ko bị hủy thì giữ
            orders[write] = orders[read]         # gán các đơn hợp lệ vào vị trí đang trống
            write += 1                           # sau mỗi lần ghi đè, thì phải tiến tới vị trí tiếp theo để ghi đè tiếp
    deleted_orders = len(orders) - write  # xóa các phần thừa cuối ds
    del orders[write:]            # del là lệnh xóa có sẵn trong cú pháp Py
    return deleted_orders

def keep_last(orders, k):
    """Chỉ giữ k đơn mới nhất (cuối list) tại chỗ, theo đúng thứ tự; trả về số đơn đã bỏ."""
    n = len(orders)   # lưu lại số lượng đơn trc khi bị xóa
    if k <= 0:
        del orders[:]  # giữ lại 0 đơn, thì xóa hết
        return n   # Trả về số đơn đã xóa
    if k >= n:
        return 0   # giữ lại hết mò
    start = n - k    # vị trí bắt đầu của ds đơn muốn giữ
    for i in range(k):
        orders[i] = orders[start+i]    # ghi đè đơn về vị trí phía trước
    del orders[k:]
    return n - k   # trả lại số đơn đã bỏ để còn ghi đc vào msg

def cleanup_message(orders, k):
    """Dọn đơn đã hủy rồi giữ k đơn mới nhất; trả về dòng thông báo."""
    cancelled_orders = remove_cancelled(orders)
    last_orders = keep_last(orders, k)
    return f"Đã xóa {cancelled_orders} đơn hủy, bỏ {last_orders} đơn cũ, còn {len(orders)} đơn."


if __name__ == "__main__":
    orders = [("GF1", "DONE"), ("GF2", "CANCELLED"), ("GF3", " cancelled "), ("GF4", "DONE"),
              ("GF5", "PENDING"), ("GF6", "Cancelled"), ("GF7", "DONE")]
    same = orders
    print("Xóa đơn hủy:", remove_cancelled(orders), "|", orders)
    print("Giữ 3 đơn mới nhất:", keep_last(orders, 3), "|", orders)
    print("Vẫn là cùng một list:", same is orders)
    big = [(f"GF{k}", "CANCELLED" if k % 3 == 0 else "DONE") for k in range(200000)]
    print(cleanup_message(big, 1000), "| đơn đầu:", big[0][0])