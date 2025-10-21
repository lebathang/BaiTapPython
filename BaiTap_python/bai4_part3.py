import zipfile
import os # Import thư viện os để quản lý file và thư mục

# --- ĐỊNH NGHĨA TÊN FILE VÀ THƯ MỤC ---
ten_file_goc = 'noi_dung_can_nen.txt'
ten_file_zip = 'archive.zip'
thu_muc_giai_nen = 'da_giai_nen'

print(f"--- Bắt đầu chương trình Nén và Giải nén (Bài 4, Part 3) ---")

try:
    # --- BƯỚC 1: TẠO MỘT FILE VÍ DỤ ĐỂ NÉN ---
    # Ghi một file text mẫu
    with open(ten_file_goc, 'w', encoding='utf-8') as f:
        f.write('Đây là nội dung để kiểm tra nén file.\n')
        f.write('Nội dung dòng thứ 2.\n')
    print(f"[OK] 1. Đã tạo file mẫu '{ten_file_goc}' thành công.")


    # --- BƯỚC 2: NÉN FILE (COMPRESS) ---
    # Mở file 'archive.zip' ở chế độ 'w' (write)
    # Sử dụng 'with' để đảm bảo file được đóng lại ngay cả khi có lỗi
    with zipfile.ZipFile(ten_file_zip, 'w') as zf:
        # Ghi file 'noi_dung_can_nen.txt' vào trong file zip
        zf.write(ten_file_goc)
    print(f"[OK] 2. Đã nén file '{ten_file_goc}' vào '{ten_file_zip}' thành công.")


    # --- BƯỚC 3: GIẢI NÉN FILE (DECOMPRESS) ---
    # Tạo thư mục 'da_giai_nen' nếu nó chưa tồn tại
    os.makedirs(thu_muc_giai_nen, exist_ok=True)
    
    # Mở file 'archive.zip' ở chế độ 'r' (read)
    with zipfile.ZipFile(ten_file_zip, 'r') as zf:
        # Giải nén tất cả các file bên trong zip vào thư mục 'da_giai_nen'
        zf.extractall(thu_muc_giai_nen)
    print(f"[OK] 3. Đã giải nén '{ten_file_zip}' vào thư mục '{thu_muc_giai_nen}'.")

    
    # (Tùy chọn) Xóa file mẫu và file zip để dọn dẹp
    os.remove(ten_file_goc)
    os.remove(ten_file_zip)
    print(f"[OK] 4. Đã dọn dẹp file tạm.")

# --- BƯỚC 4: XỬ LÝ NGOẠI LỆ (THEO CHỦ ĐỀ CỦA PART 3) ---
# Xử lý nếu file zip không tìm thấy để giải nén
except FileNotFoundError:
    print(f"[LỖI] Không tìm thấy file. Vui lòng kiểm tra lại đường dẫn.")
# Xử lý nếu file zip bị hỏng hoặc không đúng định dạng
except zipfile.BadZipFile:
    print(f"[LỖI] File '{ten_file_zip}' không phải là file zip hợp lệ.")
# Bắt các lỗi chung khác
except Exception as e:
    print(f"[LỖI] Một lỗi không mong muốn đã xảy ra: {e}")