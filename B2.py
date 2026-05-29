# Chương trình thống kê số lượng học viên theo chi nhánh

# Nhập số lượng chi nhánh và số lớp mỗi chi nhánh
branch_count = int(input("Nhập số lượng chi nhánh: "))
class_count = int(input("Nhập số lớp học của mỗi chi nhánh: "))

# Vòng lặp duyệt từng chi nhánh
for branch in range(1, branch_count + 1):
    print(f"\nChi nhánh {branch}")
    
    #  Lỗi cũ: total_students được khai báo ngoài vòng lặp chi nhánh
    # → dẫn đến cộng dồn cả dữ liệu của các chi nhánh trước đó.
    #  Sửa: Reset total_students = 0 cho mỗi chi nhánh
    total_students = 0

    # Vòng lặp duyệt từng lớp trong chi nhánh
    for classroom in range(1, class_count + 1):
        student_count = int(input(f"Nhập số học viên lớp {classroom}: "))
        total_students += student_count  # cộng dồn số học viên của chi nhánh hiện tại

    # Hiển thị tổng số học viên của chi nhánh
    print(f"Chi nhánh {branch}: {total_students} học viên")
