from fastapi import FastAPI
app = FastAPI()
students = [
    {"id": 1, "name": "An"},
    {"id": 2, "name": "Binh"},
    {"id": 3, "name": "Cuong"},
]
@app.get("/students")
def get_all_the_students():
    return students

""" 
endpoiunt hiện tại trong source code là "/student"

Vì sai khi gọi GET /students bị lỗi 404 vì khi chạy API thì  trong chương tình chỉ khai báo endpoint

nên khi client gọi GET / student thì FastAPI sẽ không timg thấy route tương ứng nên trả về 404 Not Found

trước mà không có decoratiuon đó nên sẽ báo là không có dữ liệu

vì dòng return student[0] chưa đúng yêu cầu nghiệp vụ 
vì đây là lấy tất cả học sinh nên không đúng với yêu cầu nghiệp vụ

API đúng theo yêu cầu khách hàng nên có đường dẫn là "/students"

"""