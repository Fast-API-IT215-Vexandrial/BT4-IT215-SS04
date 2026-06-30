# Phần 1: Phân tích bài toán & Thiết kế Logic Flow
# 1. Phân tích Endpoint và Kỹ thuật áp dụng
# GET /courses: Trả về toàn bộ danh sách. Cấu trúc response bọc trong một dictionary gồm message và data.

# GET /courses/search: Sử dụng Query Parameters không bắt buộc (Optional).

# Nếu rỗng: Trả về tất cả.

# Nếu có mode và/hoặc category: Tiến hành lọc gối đầu (từng bước) để kết hợp điều kiện một cách mượt mà.

# GET /courses/{course_id}: Sử dụng Path Parameter (int). Tự động ép kiểu và tìm kiếm theo ID. Nếu không thấy, trả ra thông báo thích hợp.

# 2. Thiết kế luồng xử lý (Operational Logic Flow)
# Tiếp nhận request: FastAPI đọc các tham số từ URL (Path) hoặc chuỗi truy vấn (Query) tùy theo endpoint.

# Khớp dữ liệu (Type Validation): Kiểm tra course_id phải là số nguyên, các query parameter phải là chuỗi ký tự.

# Lọc dữ liệu:

# Đối với tìm kiếm: Tạo một mảng tạm thời, duyệt qua mảng gốc bằng cấu trúc if độc lập để giữ lại các phần tử thỏa mãn.

# Đối với chi tiết: Dùng vòng lặp quét qua mảng, tìm thấy phần tử trùng ID đầu tiên sẽ lập tức trả về (Early Return).

# Đóng gói phản hồi: Định dạng lại output thành cấu trúc JSON chuẩn có thuộc tính message và data theo đúng yêu cầu đề bài.

from fastapi import FastAPI
from typing import Optional

app = FastAPI()

# Danh sách khóa học ban đầu (Mock Database)
courses = [
    {
        "id": 1,
        "name": "Python Basic",
        "category": "backend",
        "price": 3000000,
        "mode": "online"
    },
    {
        "id": 2,
        "name": "Java Web",
        "category": "backend",
        "price": 5000000,
        "mode": "offline"
    },
    {
        "id": 3,
        "name": "Web Frontend",
        "category": "frontend",
        "price": 4000000,
        "mode": "online"
    }
]

# --- API 1: Lấy toàn bộ danh sách khóa học ---
@app.get("/courses")
def get_all_courses():
    return {
        "message": "Lấy danh sách khóa học thành công",
        "data": courses
    }

# --- API 2: Lọc khóa học bằng Query Parameters ---
@app.get("/courses/search")
def search_courses(
    mode: Optional[str] = None, 
    category: Optional[str] = None
):
    # Khởi tạo danh sách kết quả bằng mảng gốc ban đầu
    filtered_courses = courses
    
    # Lọc theo hình thức học (mode) nếu có truyền vào
    if mode is not None:
        filtered_courses = [c for c in filtered_courses if c["mode"].lower() == mode.lower()]
        
    # Lọc tiếp theo nhóm khóa học (category) nếu có truyền vào
    if category is not None:
        filtered_courses = [c for c in filtered_courses if c["category"].lower() == category.lower()]
        
    return {
        "message": "Lọc danh sách khóa học thành công",
        "data": filtered_courses
    }

# --- API 3: Lấy chi tiết khóa học bằng Path Parameters ---
@app.get("/courses/{course_id}")
def get_course_detail(course_id: int):
    # Duyệt tìm khóa học trùng khớp ID
    for course in courses:
        if course["id"] == course_id:
            return {
                "message": "Tìm thấy khóa học",
                "data": course
            }
            
    # Phản hồi khi không tìm thấy khóa học nào khớp ID
    return {
        "message": "Không tìm thấy khóa học"
    }