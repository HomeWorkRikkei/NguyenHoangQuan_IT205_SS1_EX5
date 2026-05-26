ma_bn = input("Nhập mã bệnh nhân (e.g. BN999): ")
nhiet_do = float(input("Nhập nhiệt độ cơ thể (°C): ")) 
nhịp_tim = int(input("Nhập nhịp tim (BPM): "))     

print("\n--- KẾT QUẢ CHUẨN HÓA SINH HIỆU ---")
print(f"Mã bệnh nhân: {ma_bn}")
print(f"Nhiệt độ: {nhiet_do}°C | Kiểu dữ liệu: {type(nhiet_do)}")
print(f"Nhịp tim: {nhịp_tim} BPM | Kiểu dữ liệu: {type(nhịp_tim)}")