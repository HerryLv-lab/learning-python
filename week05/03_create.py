# W5 第三课：增（CRUD 的 C）—— POST 新建用户
# 启动（在 week05 目录下）：
#   ..\.venv\Scripts\python.exe -m uvicorn 03_create:app --reload --port 8000

from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="新建用户")

# 内存数据
users = [
    {"id": 1, "name": "王五", "age": 18},
    {"id": 2, "name": "张三", "age": 20},
    {"id": 3, "name": "李四", "age": 19},
]


# TODO 1：定义 Pydantic 模型 UserCreate
# 作用：约定"新建用户时，交过来的数据长什么样"（字段名 + 类型）
# 提示：
# class UserCreate(BaseModel):
#     name: str
#     age: int
class UserCreate(BaseModel):
    name: str
    age: int

# TODO 2：POST /users，把新用户追加进列表并返回
# 提示：
# @app.post("/users")
# def create_user(user: UserCreate):
#     new_id = len(users) + 1
#     new_user = {"id": new_id, "name": user.name, "age": user.age}
#     users.append(new_user)
#     return new_user
@app.post("/users")
def create_user(user: UserCreate):
    new_id = len(users) + 1
    new_user = {"id": new_id, "name": user.name, "age": user.age}
    users.append(new_user)
    return new_user
@app.get("/users")                                                                                                
def list_users():
    return users