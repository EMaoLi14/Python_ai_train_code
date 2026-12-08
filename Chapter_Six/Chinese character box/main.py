from datetime import datetime
from typing import Any

from pydantic import BaseModel
from fastapi import FastAPI
import os
import json

from starlette.responses import FileResponse
from fastapi.staticfiles import StaticFiles

#创建FastAPI实例
app = FastAPI(title="汉字迷盒",description="一个用FastAPI开发的汉字迷盒游戏,练习用FastAPI开发Web应用",version="0.1.0")


#挂载静态文件的存放目录
#"/static"-->访问路径  StaticFiles(directory="static")--->静态文件存放目录,name="static"--->fastapi内部名)
app.mount("/static",StaticFiles(directory="static"),name="static")

#创建会话存放的目录 sessions
if not os.path.exists("sessions"):
    os.makedirs("sessions")

#生成会话标识
def generate_session_id():
    return datetime.now().strftime("%Y-%m-%d_%H-%M-%S")


#数据模型
class ApiResponse(BaseModel):
    code: int
    message: str
    data: Any  # 任意类型的数据




#定义一个根路径操作函数  ----->访问http://localhost:8000/
@app.get("/")
def root():
    print("访问项目首页")
    return FileResponse("static/index.html")


#新建会话
@app.post("/api/games")
def create_sessions() -> ApiResponse:
    print("创建会话")
    #1.生成会话标识(名字)
    session_id :str = generate_session_id()


    #2.组装会话信息,保存到文件中
    session_data = {
        "current_session": session_id,
        "message": []
    }
    with open(f"sessions/{session_id}.json","w",encoding="utf-8") as f:
        json.dump(session_data,f,ensure_ascii=False,indent=4)

    #返回数据
    return ApiResponse(code=200,message="会话创建成功",data=session_id)


















if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app,host="0.0.0.0",port= 8000 )
