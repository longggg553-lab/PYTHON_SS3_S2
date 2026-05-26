# PHÂN TÍCH LỖI

# Ví dụ code cũ do thực tập sinh viết:

total_budget = 0

for i in range(3):

    salary = int(input("Nhập lương nhân viên: "))

    # LỖI LOGIC
    total_budget = salary

print("Tổng quỹ lương:", total_budget)

# -----------------------------------
# TRACE CODE
# -----------------------------------

# Nhập:
# Nhân viên 1 -> 5.000.000
# Nhân viên 2 -> 4.000.000
# Nhân viên 3 -> 6.000.000

# Lần lặp 1:
# total_budget = 5000000

# Lần lặp 2:
# total_budget = 4000000
# Giá trị cũ bị ghi đè

# Lần lặp 3:
# total_budget = 6000000
# Giá trị cũ tiếp tục bị ghi đè

# Kết quả cuối cùng:
# total_budget = 6000000

# -----------------------------------
# NGUYÊN NHÂN LỖI
# -----------------------------------

# Biến total_budget không cộng dồn.

# Dòng:
# total_budget = salary

# chỉ gán lại giá trị mới cho biến,
# làm mất toàn bộ kết quả trước đó.

# Đây là lỗi logic rất phổ biến khi dùng vòng lặp.


# CODE ĐÃ SỬA ĐÚNG

# Khởi tạo tổng quỹ lương ban đầu
total_budget = 0

# Lặp nhập lương cho 3 nhân viên
for i in range(3):

    print(f"\nNhân viên thứ {i + 1}")

    salary = int(input("Nhập lương: "))

    # CỘNG DỒN LƯƠNG
    total_budget += salary

# Hiển thị kết quả cuối cùng
print("\nTổng quỹ lương cần chuẩn bị là:", total_budget, "VNĐ")

# Ví dụ:
# 5.000.000 + 4.000.000 + 6.000.000
# = 15.000.000 VNĐ