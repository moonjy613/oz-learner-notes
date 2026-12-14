import redis

from fastapi import FastAPI, Body

redis_client = redis.from_url(
    "redis://redis:6379",
)

app = FastAPI(title="도커 컨테이너 서버")

@app.post(
    "/llama",
    summary="Llama 호출 API"
)
def llama_chat_handler(
    user_prompt: str = Body(embed=True)
):

    # [0] 채널 구독 (subscribe)
    # [1] 대기열에 작업을 enqueue
    # [2] 채널에서 결과를 기다림 (listen)
    # [3] 클라이언트에 응답

    return
