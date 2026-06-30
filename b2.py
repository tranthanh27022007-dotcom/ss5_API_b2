from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel

app = FastAPI()

enrollments = [
    {
        "id": 1,
        "student_id": "SV001",
        "course_id": 1
    },
    {
        "id": 2,
        "student_id": "SV002",
        "course_id": 1
    }
]

class EnrollmentCreate(BaseModel):
    student_id: str
    course_id: int


@app.post("/enrollments", status_code=status.HTTP_201_CREATED)
def create_enrollment(enrollment: EnrollmentCreate):

    # Kiểm tra đăng ký trùng
    for item in enrollments:
        if (
            item["student_id"] == enrollment.student_id
            and item["course_id"] == enrollment.course_id
        ):
            raise HTTPException(
                status_code=400,
                detail="Học viên đã đăng ký khóa học này"
            )

    # Tạo đăng ký mới
    new_enrollment = {
        "id": len(enrollments) + 1,
        "student_id": enrollment.student_id,
        "course_id": enrollment.course_id
    }

    enrollments.append(new_enrollment)

    return {
        "message": "Enroll successfully",
        "data": new_enrollment
    }

""" 
Lỗi:

API không kiểm tra học viên đã đăng ký khóa học này hay chưa (student_id + course_id), nên cho phép tạo nhiều bản ghi đăng ký trùng.

Cách sửa:

Trước khi thêm đăng ký mới, kiểm tra trong danh sách enrollments xem đã tồn tại bản ghi có cùng student_id và course_id hay chưa. Nếu đã tồn tại thì trả về HTTPException, nếu chưa tồn tại thì thêm đăng ký mới và trả về HTTP 201 Created.
 """