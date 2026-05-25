'''
Phân tích
Input
quantity (int): Số lượng phiếu đăng ký.
user (str): Chuỗi dữ liệu đăng ký
ouput:
Hiển thị phiếu đăng ký đã chuẩn hóa
-- Giải pháp:
dùng split("|") để tách dữ liệu thành 4 phần
dùng strip() để xóa khoảng trắng thừa
dùng title() để chuẩn hóa họ tên và khóa học
dùng upper() để chuẩn hóa mã học viên
dùng lower() để chuẩn hóa email
Kiểm tra:
len(new_user) != 4 → dữ liệu sai
"@" not in email → email sai
len(student_id) < 5 → mã học viên sai
dùng:
replace(" ", "-")
để tạo mã xác nhận
dùng continue để bỏ qua phiếu lỗi
-- ý tưởng
Nhập quantity
Nếu quantity <= 0:
    Báo lỗi
Ngược lại:
    Lặp theo số lượng phiếu: Nhập dữ liệu đăng ký
        Tách dữ liệu bằng "|" : Nếu không đủ 4 phần: Báo lỗi -> continue
        Chuẩn hóa:
            name -> title()
            course -> title()
            student_id -> upper()
            email -> lower()
        Nếu email không chứa "@": Báo lỗi -> continue
        Nếu độ dài student_id < 5: Báo lỗi -> continue
        Tạo mã xác nhận:
            course.upper().replace(" ", "-")
        In thông tin chuẩn hóa
'''
quantity = int(input("Nhập số lượng phiếu đăng ký: "))
if quantity <= 0:
    print("Số lượng phiếu đăng ký không hợp lệ")
else:
    for i in range(quantity):
        print(f"nhập phiếu đăng ký {i + 1}: ")
        user = input("nhập dữ liệu đăng ký gồm (Họ tên học viên | Tên khóa học | Mã học viên | Email): ")
        new_user = user.strip().split("|")
        if len(new_user) != 4:
            print("Dữ liệu đăng ký không hợp lệ. Bỏ qua phiếu này")
            continue
        name = new_user[0].strip().title()
        course = new_user[1].strip().title()
        student_id = new_user[2].strip().upper()
        email = new_user[3].strip().lower()
        if "@" not in email:
            print("Email không hợp lệ. Bỏ qua phiếu này")
            continue
        if len(student_id) < 5:
            print("Mã học viên không hợp lệ. Bỏ qua phiếu này")
            continue
        # tạo mã
        save_upper_course = course.upper().replace(" ", "-")
        course_code = student_id + "_" + save_upper_course
        print("\n===== PHIẾU ĐĂNG KÝ ĐÃ CHUẨN HÓA =====")
        print("Học viên:", name)
        print("Khóa học:", course)
        print("Mã học viên:", student_id)
        print("Email:", email)
        print("Mã xác nhận:", course_code)