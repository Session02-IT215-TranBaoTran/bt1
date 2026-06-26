# 1. Phân tích lỗi (Analysis)
# Trace luồng xử lý khi gọi /getStudents
# Frontend gửi một HTTP request với phương thức GET đến endpoint /getStudents.

# FastAPI Backend tiếp nhận request, xử lý logic (ví dụ: truy vấn database hoặc đọc từ list), sau đó nối các chuỗi dữ liệu của sinh viên lại với nhau thành một chuỗi văn bản thuần túy (String) bằng cách nối chuỗi (string concat) hoặc ép kiểu.

# Backend phản hồi về Frontend với mã trạng thái 200 OK, nhưng header Content-Type lại là text/plain hoặc một chuỗi JSON chứa một giá trị String duy nhất chứ không phải là một mảng cấu trúc.

# Frontend nhận được một chuỗi văn bản dài thay vì một JSON Array (mảng các object). Do đó, hàm response.json() ở Frontend không thể bóc tách dữ liệu theo các trường (id, name, age...) để hiển thị lên bảng, dẫn đến lỗi giao diện.

# Vì sao FastAPI không nên trả về String trong API JSON?
# Mất cấu trúc dữ liệu: JSON sinh ra để truyền tải dữ liệu có cấu trúc (Key-Value hoặc Array). Trả về một String thuần khiến Frontend phải tự viết hàm bóc tách chuỗi (parse string), vừa dễ sai sót vừa tốn hiệu năng.

# Tối ưu hóa của FastAPI: FastAPI được tích hợp sẵn thư viện Pydantic. Khi trả về list hoặc object, FastAPI sẽ tự động chuyển đổi dữ liệu thành JSON chuẩn (application/json) và tạo tài liệu Swagger UI chính xác. Trả về String sẽ làm mất đi tính năng tự động chuẩn hóa này.

# Lỗi trong thiết kế REST endpoint (Naming Convention)
# Endpoint hiện tại đặt tên là /getStudents.

# Theo chuẩn RESTful API, endpoint đại diện cho một tài nguyên (Resource) và nên là một Danh từ (số nhiều), không chứa động từ hành động như get, post, delete. Hành động đã được thể hiện qua HTTP Method (GET). Do đó, đặt tên /getStudents là vi phạm nguyên tắc thiết kế REST.


# sửa lỗi:
from fastapi import FastAPI
add = FastAPI()
class Student(BaseModel):
    id:int
    name:str
    grade:str
student_db =[
    {"id": 1, "name": "Nguyen Van A", "grade": "HNKS25CNTT1"},
    {"id": 2, "name": "Tran Thi B", "grade": "HNKS25CNTT1"},
    {"id": 3, "name": "Le Van C", "grade": "HNKS25CNTT1"}
]
@app.get('students',response_model=List[Student])
def get_students():
    return student_db











