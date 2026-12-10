# 1210 오전 2교시
# llm/api.py
# .env에 실제 openai_api_key를 설정해두고, .gitignore에 .env를 입력하여 .env에 정리해둔 key값이 깃헙에 노출되지 않게 제어할 수 있음
# config.py에서는 .env에서 정의한 openai_api_key를 구조적으로 정의하여 사용하는것임 (config.py 참고)

from fastapi import FastAPI, Body
from openai import OpenAI
from pydantic import BaseModel, Field

from config import settings

# [클라이언트] FastAPI서버 -> [서버] OpenAI 서버
client = OpenAI(api_key=settings.openai_api_key)     #여기에 key를 그대로 추가를 해버리면 실수로 깃헙에 올릴수도 있는 위험이 있음. 고로 key는 별도 파일에 넣어서 사용함 (.env)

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
def call_chat_gpt(
    user_prompt: str = Body(embed=True),
):
    response = client.response.parse(   #create->parse로 변경됨 (parse: 저 클래스의 포맷으로 답변을 만들어내라는 뜻)
        model="gpt-4.1-mini",       # 강의 목적에 맞춰 성능은 별로 안좋아도 되는 모델로 선택
        input=[
            {"role": "system", "content": ""},
            {"role": "user", "content": user_prompt},
        ],
        # temperature도 설정해줄 수 있지만 기본값 자체를 사용하면 별도 설정하지 않아도됨
        text_format=OpenAIResponse
    )
    # output = response.output_parsed
    # # 답변 신뢰도가 50% 이하라면,
    # if output.confidence < 0.5:
    #     # 다시 새로운 답변을.. (핵심은 답변 컨트롤을 하기 쉬워진다는것)
    return {
        "output": response.output_parsed
    }
