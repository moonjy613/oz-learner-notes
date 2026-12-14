# 우리가 실행시키고싶은 프로그램의 소스코드 (원천코드)
from fastapi import FastAPI
from sqlalchemy import text

from docker.api.connection import SessionFactory

app = FastAPI(title="도커 컨테이너 서버")

@app.get(
    "/users",
    summary="전체 사용자 조회 API"
)
def get_users_handler():
    with SessionFactory() as session:
        stmt = text("SELECT * FROM user;")
        rows = result = session.execute(stmt).fetchall()
        users = [row._asdict() for row in rows]
    return {"users": users}