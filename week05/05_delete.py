# W5 第五课：删（CRUD 的 D）—— DELETE 删除用户
# 启动（在 week05 目录下）：
#   ..\.venv\Scripts\python.exe -m uvicorn 05_delete:app --reload --port 8002

from fastapi import FastAPI, HTTPException

app = FastAPI(title="删除用户")

users = [
    {"id": 1, "name": "王五", "age": 18},
    {"id": 2, "name": "张三", "age": 20},
    {"id": 3, "name": "李四", "age": 19},
]


@app.get("/users")
def list_users():
    return users


# TODO 1：DELETE /users/{user_id}
# 需求：按 id 找到用户并删除，返回被删掉的那个人
# 找不到时抛 404 错误
# 提示：
# @app.delete("/users/{user_id}")
# def delete_user(user_id: int):
#     for u in users:
#         if u["id"] == user_id:
#             users.remove(u)
#             return u
#     raise HTTPException(status_code=404, detail="用户不存在")
@app.delete("/users/{user_id}")
def delete_user(user_id: int):
    for u in users:
        if u["id"] == user_id:
            users.remove(u)
            return u
    raise HTTPException(status_code=404, detail="用户不存在")