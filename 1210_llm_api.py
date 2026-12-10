# 1210 오전 2교시
# llm/api.py
# .env에 실제 openai_api_key를 설정해두고, .gitignore에 .env를 입력하여 .env에 정리해둔 key값이 깃헙에 노출되지 않게 제어할 수 있음
# config.py에서는 .env에서 정의한 openai_api_key를 구조적으로 정의하여 사용하는것임 (config.py 참고)

from fastapi import FastAPI, Body
from openai import AsyncOpenAI  #비동기식으로 변경
from pydantic import BaseModel, Field

from config import settings

# [클라이언트] FastAPI서버 -> [서버] OpenAI 서버
client = AsyncOpenAI(api_key=settings.openai_api_key)    

app = FastAPI(title="OpenAI API 호출 서버")

# 원하는 API 응답 데이터의 형식
class OpenAIResponse(BaseModel):
    result: str = Field(description="최종 답변")
    keywords: list[str] = Field(description="답변에 대한 주요 키워드 3개")
    confidence: float = Field(description="답변에 대한 신뢰도(0~1 사이")


@app.post(
    "/chat-gpt",
    summary="ChatGPT API",
)
async def call_chat_gpt(
    user_prompt: str = Body(embed=True),
):
    response = await client.response.parse(   
        model="gpt-4.1-mini",      
        input=[
            {"role": "system", "content": ""},
            {"role": "user", "content": user_prompt},
        ],
        text_format=OpenAIResponse
    )
    return {
        "output": response.output_parsed
    }

