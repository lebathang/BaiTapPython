# Cài đặt hằng số
NHIET_DUNG_RIENG_NUOC = 4.186  # J/g.C
JOULES_PER_KWH = 2.777e-7  # kWh/J
CHI_PHI_PER_KWH = 8.9  # cents/kWh

# Yêu cầu người dùng nhập khối lượng và độ thay đổi nhiệt độ
M = float(input("Nhập khối lượng nước (gram): "))
delta_T = float(input("Nhập độ thay đổi nhiệt độ (độ C): "))

# Tính năng lượng Q
Q = M * NHIET_DUNG_RIENG_NUOC * delta_T

# Tính chi phí
chi_phi_kWh = Q * JOULES_PER_KWH
chi_phi = chi_phi_kWh * CHI_PHI_PER_KWH

# Hiển thị kết quả
print(f"Tổng năng lượng cần thiết: {Q:.2f} Joules")
print(f"Tổng chi phí để thay đổi nhiệt độ: {chi_phi:.2f} cents")