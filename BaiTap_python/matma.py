import pyDes

# Khóa DES phải có độ dài 8 byte (64 bit)
key = b"mykey123" 

# Dữ liệu cần mã hóa
data = b"This is a test message"

# Khởi tạo đối tượng DES với khóa, chế độ CBC và IV
# IV cũng phải có độ dài 8 byte
# Sử dụng PAD_PKCS5 để tự động đệm dữ liệu nếu cần
k = pyDes.des(key, pyDes.CBC, b"\0\0\0\0\0\0\0\0", pad=None, padmode=pyDes.PAD_PKCS5)

print("Dữ liệu gốc: %r" % data)

# Mã hóa dữ liệu
encrypted_data = k.encrypt(data)
print("Dữ liệu đã mã hóa: %r" % encrypted_data)

# Giải mã dữ liệu
decrypted_data = k.decrypt(encrypted_data)
print("Dữ liệu đã giải mã: %r" % decrypted_data)

# So sánh dữ liệu gốc và dữ liệu đã giải mã để kiểm tra tính chính xác
if decrypted_data == data:
    print("Mã hóa và giải mã thành công!")
else:
    print("Có lỗi xảy ra.")