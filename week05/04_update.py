# W5 第四课：改（CRUD 的 U）—— PUT 整体更新 + PATCH 局部更新
# 启动（在 week05 目录下）：
#   ..\.venv\Scripts\python.exe -m uvicorn 04_update:app --reload --port 8000

from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="修改用户")

users = [
    {"id": 1, "name": "王五", "age": 18},
    {"id": 2, "name": "张三", "age": 20},
    {"id": 3, "name": "李四", "age": 19},
]


# 已有的两个读接口（你自己写过，这里重复一遍保证能查到）
@app.get("/users")
def list_users():
    return users


@app.get("/users/{user_id}")
def get_user(user_id: int):
    for u in users:
        if u["id"] == user_id:
            return u
    return {"detail": "用户不存在"}


# PUT 用的模型：两个字段都必须给（整体替换）
class UserUpdate(BaseModel):
    name: str
    age: int


# TODO 1：PUT /users/{user_id}，整体更新
# 需求：按 id 找到用户，把 name 和 age 都换成请求体给的新值，返回改后的用户
# 找不到时返回 {"detail": "用户不存在"}
# 提示：
# @app.put("/users/{user_id}")
# def update_user(user_id: int, user: UserUpdate):
#     for u in users:
#         if u["id"] == user_id:
#             u["name"] = user.name
#             u["age"] = user.age
#             return u
#     return {"detail": "用户不存在"}
@app.put("/users/{user_id}")
def update_user(user_id: int, user: UserUpdate):
    for u in users:
        if u["id"] == user_id:
            u["name"] = user.name
            u["age"] = user.age
            return u
    return {"detail": "用户不存在"}

# TODO 2：定义 PATCH 用的模型（字段都可以不给）
# 提示：字段类型后面加 | None，表示"可以没有"，再给默认值 None
# class UserPatch(BaseModel):
#     name: str | None = None
#     age: int | None = None
class UserPatch(BaseModel):
    name: str | None = None
    age: int | None = None

@app.patch("/users/{user_id}")
def patch_user(user_id: int,user: UserPatch):
    for u in users:
        if u["id"] == user_id:
            if user.name is not None:
                u["name"] = user.name
            if user.age is not None:
                u["age"] = user.age
            return u
    return {"detail": "用户不存在"}