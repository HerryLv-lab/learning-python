# W5 第二课：读接口（CRUD 的 R）
# 启动方式（在 week05 目录下）：
#   .venv\Scripts\python.exe -m uvicorn 02_read:app --reload --port 8000
# 注意：文件是 02_read，所以是 02_read:app，不是 main:app

from fastapi import FastAPI

app = FastAPI(title="用户读接口")

# 内存数据：服务一重启就清空（后面会换成数据库）
users = [
    {"id": 1, "name": "王五", "age": 18},
    {"id": 2, "name": "张三", "age": 20},
    {"id": 3, "name": "李四", "age": 19},
]


# TODO 1：GET /users，返回整个 users 列表
# 签名提示：
# @app.get("/users")
# def list_users():
#     return ...
@app.get("/users")
def list_users():
    return users

# TODO 2：GET /users/{user_id}，按 id 查一个
# 找不到时返回 {"detail": "用户不存在"}
# 签名提示：
# @app.get("/users/{user_id}")
# def get_user(user_id: int):
#     for u in users:
#         if u["id"] == user_id:
#             return u
#     return ...
@app.get("/users/{user_id}")
def get_user(user_id: int):
    for u in users:
        if u["id"] == user_id:
            return u
    return {"detail": "用户不存在"}
    