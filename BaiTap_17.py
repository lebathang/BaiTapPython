import math

# Nhập nhiệt độ và tốc độ gió từ người dùng
Ta = float(input("Nhập nhiệt độ không khí (độ C): "))
V = float(input("Nhập tốc độ gió (km/h): "))

# Tính toán chỉ số gió lạnh theo công thức
WCI = 13.12 + 0.6215 * Ta - 11.37 * (V**0.16) + 0.3965 * Ta * (V**0.16)

# Làm tròn kết quả đến số nguyên gần nhất
WCI_rounded = round(WCI)

# Hiển thị kết quả
print(f"Chỉ số gió lạnh (WCI) là: {WCI_rounded}")