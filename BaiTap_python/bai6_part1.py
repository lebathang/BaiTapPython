# Import thư viện math để sử dụng hằng số pi
import math

print("--- Chương trình tính thể tích hình trụ ---")

# Đọc bán kính r và chiều cao h từ người dùng
# Sử dụng float() để chấp nhận số thực (ví dụ: 1.5)
try:
    r = float(input("Nhập bán kính đáy (r): "))
    h = float(input("Nhập chiều cao (h): "))

    # Tính thể tích theo công thức V = pi * r^2 * h
    # r ** 2 là r lũy thừa 2 (r bình phương)
    the_tich = math.pi * (r ** 2) * h

    # In kết quả ra màn hình
    # :.2f dùng để làm tròn kết quả đến 2 chữ số thập phân
    print(f"Thể tích của hình trụ là: {the_tich:.2f}")

except ValueError:
    print("Lỗi: Vui lòng chỉ nhập số.")