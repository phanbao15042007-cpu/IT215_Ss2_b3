# 1. Input của bài toán là gì?

# Input là danh sách (list) dữ liệu sinh viên có sẵn trong hệ thống (gồm các thuộc tính id, name, status). API này không yêu cầu Client gửi thêm bất kỳ dữ liệu nào (không sử dụng path parameter, query parameter hay request body).

# 2. Output mong muốn là gì?

# Output là một JSON Object có cấu trúc chuẩn gồm 2 trường:

# message: Chuỗi văn bản thông báo trạng thái.

# data: Mảng (Array) chứa thông tin các sinh viên thỏa mãn điều kiện. Nếu không có sinh viên nào, trường này sẽ là một mảng rỗng [].

# 3. Điều kiện nào dùng để xác định sinh viên đang học?

# Điều kiện xác định là thuộc tính status của đối tượng sinh viên phải có giá trị bằng chính xác chuỗi "active".

# 4. Các bước xử lý API GET /students/active

# Bước 1: Tiếp nhận request thông qua HTTP GET method tại endpoint /students/active.

# Bước 2: Tạo một danh sách mới để lưu trữ kết quả. Duyệt qua mảng dữ liệu students ban đầu, kiểm tra nếu sinh viên có status == "active" thì đưa vào danh sách kết quả.

# Bước 3: Kiểm tra số lượng phần tử của danh sách kết quả vừa lọc:

# Nếu danh sách rỗng (không có phần tử nào): Trả về JSON với message là "Không có sinh viên đang học" và data là [].

# Nếu danh sách có dữ liệu: Trả về JSON với message là "Danh sách sinh viên đang học" và data là danh sách vừa lọc được.

from fastapi import FastAPI

app = FastAPI()

students = [
    {"id": 1, "name": "An", "status": "active"},
    {"id": 2, "name": "Binh", "status": "inactive"},
    {"id": 3, "name": "Cuong", "status": "active"},
    {"id": 4, "name": "Dung", "status": "pending"}
]

@app.get("/students/active")
def get_active_students():
    active_students = [student for student in students if student.get("status") == "active"]
    
    if not active_students:
        return {
            "message": "Không có sinh viên đang học",
            "data": []
        }
        
    return {
        "message": "Danh sách sinh viên đang học",
        "data": active_students
    }