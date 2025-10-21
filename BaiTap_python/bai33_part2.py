print("--- Chương trình kiểm tra Palindrome ---")

chuoi_goc = input("Nhập một chuỗi: ")

# --- CÁCH 1: Dùng slicing (Pythonic) ---
# chuoi_goc[::-1] tạo ra một chuỗi mới đảo ngược
chuoi_dao_nguoc = chuoi_goc[::-1]

print("\n--- Kiểm tra bằng Slicing ---")
if chuoi_goc == chuoi_dao_nguoc:
    print(f"Chuỗi '{chuoi_goc}' LÀ một Palindrome.")
else:
    print(f"Chuỗi '{chuoi_goc}' KHÔNG phải là một Palindrome.")


# --- CÁCH 2: Dùng vòng lặp (theo gợi ý đề bài) ---
la_palindrome = True
do_dai = len(chuoi_goc)

# Lặp qua một nửa chuỗi
for i in range(do_dai // 2):
    # So sánh ký tự đầu với ký tự cuối,
    # ký tự thứ 2 với ký tự kế cuối, ...
    if chuoi_goc[i] != chuoi_goc[do_dai - 1 - i]:
        la_palindrome = False
        break # Nếu tìm thấy 1 cặp không khớp, dừng vòng lặp

print("\n--- Kiểm tra bằng vòng lặp ---")
if la_palindrome:
    print(f"Chuỗi '{chuoi_goc}' LÀ một Palindrome.")
else:
    print(f"Chuỗi '{chuoi_goc}' KHÔNG phải là một Palindrome.")