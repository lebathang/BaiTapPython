chi_phi_bua_an = float(input("Nhập chi phí bữa ăn: "))

tien_boa = chi_phi_bua_an * 0.18
tien_thue = chi_phi_bua_an * 0.05
tong_tien = chi_phi_bua_an + tien_boa + tien_thue

print(f"Tiền boa: {tien_boa:.2f}")
print(f"Tiền thuế: {tien_thue:.2f}")
print(f"Tổng tiền: {tong_tien:.2f}")