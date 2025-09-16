import math

# Nhập hai số nguyên từ người dùng
a = int(input("Nhập số nguyên a: "))
b = int(input("Nhập số nguyên b: "))

# 1. Tính tổng
tong = a + b

# 2. Tính hiệu
hieu = a - b

# 3. Tính tích
tich = a * b

# 4. Tính thương
thuong = a / b

# 5. Tính phần còn lại (phần dư)
phan_du = a % b

# 6. Tính logarit cơ số 10 của a
logarit = math.log10(a)

# 7. Tính a mũ b
mu = a ** b

# Hiển thị tất cả các kết quả
print(f"Tổng của a và b là: {tong}")
print(f"Hiệu của a và b là: {hieu}")
print(f"Tích của a và b là: {tich}")
print(f"Thương của a và b là: {thuong}")
print(f"Phần còn lại của a khi chia cho b là: {phan_du}")
print(f"logarit cơ số 10 của a là: {logarit}")
print(f"a mũ b là: {mu}")