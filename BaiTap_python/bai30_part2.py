print("--- Chương trình kiểm tra năm nhuận ---")

try:
    nam = int(input("Nhập một năm (ví dụ: 2024): "))
    
    la_nam_nhuan = False

    # 1. Bất kỳ năm nào chia hết cho 400 là một năm nhuận 
    if (nam % 400 == 0):
        la_nam_nhuan = True
    # 2. (Các năm còn lại) Bất kỳ năm nào chia hết cho 100 không phải là năm nhuận 
    elif (nam % 100 == 0):
        la_nam_nhuan = False
    # 3. (Các năm còn lại) Bất kỳ năm nào chia hết cho 4 là một năm nhuận 
    elif (nam % 4 == 0):
        la_nam_nhuan = True
    # 4. Tất cả các năm khác không phải là năm nhuận 
    else:
        la_nam_nhuan = False

    # In kết quả
    if la_nam_nhuan:
        print(f"Năm {nam} LÀ một năm nhuận.")
    else:
        print(f"Năm {nam} KHÔNG phải là một năm nhuận.")

except ValueError:
    print("Lỗi: Vui lòng chỉ nhập số nguyên.")