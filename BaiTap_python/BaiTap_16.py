import math

# Cài đặt hằng số
GIA_TOC_TRONG_TRUONG = 9.8  # m/s2
TOC_DO_BAN_DAU = 0  # m/s

# Yêu cầu người dùng nhập chiều cao
chieu_cao = float(input("Nhập chiều cao (m): "))

# Tính tốc độ cuối cùng sử dụng công thức
# vf^2 = vi^2 + 2ad -> vf = sqrt(vi^2 + 2ad)
toc_do_cuoi = math.sqrt(TOC_DO_BAN_DAU**2 + 2 * GIA_TOC_TRONG_TRUONG * chieu_cao)

# Hiển thị kết quả
print(f"Tốc độ của vật khi chạm đất là: {toc_do_cuoi:.2f} m/s")