print("--- Chương trình kiểm tra nguyên âm/phụ âm ---")

# Đọc một chữ cái từ người dùng
chu_cai = input("Nhập một chữ cái: ")

# Chuyển về chữ thường để việc so sánh đơn giản hơn
chu_cai_thuong = chu_cai.lower()

# Kiểm tra nếu người dùng nhập nhiều hơn 1 ký tự hoặc không phải chữ
if len(chu_cai_thuong) != 1 or not chu_cai_thuong.isalpha():
    print(f"Lỗi: '{chu_cai}' không phải là một chữ cái đơn.")
else:
    # Kiểm tra các trường hợp
    if chu_cai_thuong in ('a', 'e', 'i', 'o', 'u'):
        print(f"Chữ cái '{chu_cai}' là một nguyên âm.")
    elif chu_cai_thuong == 'y':
        print(f"Chữ cái '{chu_cai}' có thể là nguyên âm hoặc phụ âm.")
    else:
        print(f"Chữ cái '{chu_cai}' là một phụ âm.")