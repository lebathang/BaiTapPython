print("--- Chương trình tính tổng từ 1 đến n ---")

try:
    # Đọc số nguyên dương n từ người dùng
    # Sử dụng int() để chuyển đổi đầu vào sang kiểu số nguyên
    n = int(input("Nhập số nguyên dương n: "))

    if n <= 0:
        print("Lỗi: Vui lòng nhập số nguyên dương (lớn hơn 0).")
    else:
        # Áp dụng công thức tính tổng
        tong = (n * (n + 1)) / 2
        
        # Kết quả của phép chia luôn là float (ví dụ 10.0)
        # nên ta chuyển về int() để hiển thị cho đẹp
        print(f"Tổng của các số nguyên từ 1 đến {n} là: {int(tong)}")

except ValueError:
    print("Lỗi: Vui lòng chỉ nhập số nguyên.")