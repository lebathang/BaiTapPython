MET_VUONG_PER_MAU_ANH = 43560

chieu_rong = float(input("Nhập chiều rộng (m): "))
chieu_dai = float(input("Nhập chiều dài (m): "))

dien_tich_met_vuong = chieu_rong * chieu_dai
dien_tich_mau_anh = dien_tich_met_vuong / MET_VUONG_PER_MAU_ANH

print("Diện tích cánh đồng là:", dien_tich_mau_anh, "Mẫu Anh")