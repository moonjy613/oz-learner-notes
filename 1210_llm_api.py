# 1210 오전 2교시
# llm/api.py
# .env에 실제 openai_api_key를 설정해두고, .gitignore에 .env를 입력하여 .env에 정리해둔 key값이 깃헙에 노출되지 않게 제어할 수 있음
# config.py에서는 .env에서 정의한 openai_api_key를 구조적으로 정의하여 사용하는것임 (config.py 참고)

from fastapi import FastAPI, Body
from openai import OpenAI

from config import settings

# [클라이언트] FastAPI서버 -> [서버] OpenAI 서버
client = OpenAI(api_key=settings.openai_api_key)     #여기에 key를 그대로 추가를 해버리면 실수로 깃헙에 올릴수도 있는 위험이 있음. 고로 key는 별도 파일에 넣어서 사용함 (.env)

app = FastAPI(title="OpenAI API 호출 서버")

@app.post(
    "/chat-gpt",
    summary="ChatGPT API",
)
def call_chat_gpt(
    user_prompt: str = Body(embed=True),
):
    response = client.response.create(
        model="gpt-4.1-mini",       # 강의 목적에 맞춰 성능은 별로 안좋아도 되는 모델로 선택
        input=[
            {"role": "system", "content": ""},
            {"role": "user", "content": user_prompt},
        ],
        # temperature도 설정해줄 수 있지만 기본값 자체를 사용하면 별도 설정하지 않아도됨
    )
    return {
        "answer": response.output_text
    }
