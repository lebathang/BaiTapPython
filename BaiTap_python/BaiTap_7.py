import math

# Nhập giá trị 3 cạnh
a = float(input("Nhập cạnh a: "))
b = float(input("Nhập cạnh b: "))
c = float(input("Nhập cạnh c: "))

# Nhập giá trị 3 góc A, B, C (radian)
goc_A = float(input("Nhập góc A (radian): "))
goc_B = float(input("Nhập góc B (radian): "))
goc_C = float(input("Nhập góc C (radian): "))

# Tính diện tích theo công thức S = 1/2 * ab * sin(C)
S1 = 0.5 * a * b * math.sin(goc_C)

# In kết quả
print("Diện tích tam giác là:", S1)