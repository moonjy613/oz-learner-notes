# 1209 LLM 서빙 수업
# ~/llm/main.py

from contextlib import asynccontextmanager

from fastapi import FastAPI, Body, Request
from fastapi.responses import StreamingResponse
from llama_cpp import Llama

@asynccontextmanager
async def lifespan(app):
    # app.state = 서버 내에서 값이나 데이터를 공유하는 저장소
    app.state.llm = Llama(
        model_path="./models/Llama-3.2-1B-Instruct-Q4_K_M.gguf",
        n_context=4096, # 적당한 사이즈를 찾아야한다고 함
        n_threads=2,    # 추론에 몇개의 스레드를 사용할지 (cpu안에서 계산을 진행하는 유닛같은거: 늘릴수록 속도가 빨라짐)
        verbose=False,  # 진행할때마다 출력하는 log같은것? false로 안하면 자동 true 됨
        chat_format="llama-3", # 버젼마다 명령을 내리는 형식이 달라서 3버젼을 쓴다고 설정한것
    )
    yield

app = FastAPI(
    title="LLM 추론 API",
    lifespan=lifespan   # 서버 시작 및 종료 시 실행할 작업을 관리
    )

SYSTEM_PROMPT = (
    "You are a concise assistant."
    "Always reply in the same language as the user's input."
    "Do not change the language."
    "Do not mix languages."
)

# api 정의
@app.post(
    "/chats",
    summary="LLM 채팅 API"
)
def create_chat_handler(
    request: Request,       # api가 호출/실행될때 (클라이언트가 규칙에 맞는 요청을 보냈을때)
    user_prompt: str = Body(embed=True),
):
    llm = request.app.state.llm
    # response = llm.create_chat_completion(
    #     messages=[
    #             {"role": "system", "content": SYSTEM_PROMPT},
    #             {"role": "user", "content": user_prompt},
    #         ],
    #         max_tokens=256, #최대 몇개 토큰까지 허용할지 (적당한 문장 사이즈를 지정하는것)
    #         temperature=0.7, # 온도; 0.7정도면 어느정도 유연한 편
    # )
    # LLM 응답에서 실제 답변 문자열을 추출하여 반환
    # return {
    #     "answer": response["choices"][0]["message"]["content"]
    # }

    def token_generator():  # 객체를 만들어서 넘겨줌
        # yield
        response = llm.create_chat_completion(
            messages=[
                    {"role": "system", "content": SYSTEM_PROMPT},
                    {"role": "user", "content": user_prompt},
                ],
                max_tokens=256, #최대 몇개 토큰까지 허용할지 (적당한 문장 사이즈를 지정하는것)
                temperature=0.7, # 온도; 0.7정도면 어느정도 유연한 편
                stream=True,    # 토큰으로 나눠서 준다는 설정값
            )
        for chunck in response:
            token = chunck["choices"][0]["delta"].get("content")
            if token:
                yield token

    return StreamingResponse(
        token_generator(),    # 제너레이터 객체, stopiteration을 만날때까지 하나씩 실행됨
        media_type="text/event-stream", # HTTP 응답 헤더의 Content-Type을 지정하는 파라미터
    )
