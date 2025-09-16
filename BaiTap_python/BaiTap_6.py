import math

# Nhập giá trị bán kính và chiều cao từ bàn phím
r = float(input("Nhập bán kính (r): "))
h = float(input("Nhập chiều cao (h): "))

# Tính thể tích
V = math.pi * r**2 * h

# In kết quả
print("Thể tích hình trụ là:", V)