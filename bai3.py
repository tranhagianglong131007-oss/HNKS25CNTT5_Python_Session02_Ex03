""" 
input
    Họ và tên bệnh nhân (Kiểu chuỗi)
    Tuổi của bệnh nhân (Kiểu số nguyên)
output 
    in ra một Phiếu khám bệnh điện tử tổng hợp gồm: Tên, Tuổi và Kết quả phân luồng. 

Đề xuất giải pháp: 
    Sử dụng cấu trúc điều kiện (if-elif-else), 
    điều kiện lồng nhau hoặc toán tử logic 
    để vừa kiểm tra lỗi vừa phân luồng
"""

name = input("Nhập tên bệnh nhân")
age = int(input("nhập tuổi bệnh nhân"))

#Bẫy 1 - Bỏ trống hoặc nhập dữ liệu rác
if name.strip() == "" or age < 0 or age > 150 :
    print( "LỖI: Tên không hợp lệ hoặc Tuổi nằm ngoài phạm vi con người (0-150)!")
    exit()

#Bẫy 2 - Tuổi phi logic
if age < 6 :
    rating = "ƯU TIÊN: Bệnh nhi - Chuyển thẳng phòng khám Nhi."

elif age >= 80:
    rating = "ƯU TIÊN: Người cao tuổi - Hỗ trợ xe lăn, chuyển phòng khám Lão khoa."

else :
    rating = "KHÁM THƯỜNG: Vui lòng lấy số thứ tự và chờ tới lượt tại sảnh."

print("Tên bệnh nhân :", name)
print("tuổi bệnh nhân: ", age)
print("kết quả phân luồng",rating)