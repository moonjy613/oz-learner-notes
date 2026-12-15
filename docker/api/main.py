import redis
import json
import uuid

from fastapi import FastAPI, Body

redis_client = redis.from_url(
    "redis://redis:6379",
    decode_responses=True,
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
    task_id = str(uuid.uuid4())

    # [1] 대기열에 작업을 enqueue
    task = {
        "task_id": task_id,     # 작업을 구분하는 식별자
        "prompt": user_prompt,
    }
    # task를 JSON으로 변환해서, 대기열에 enqueue
    redis_client.lpush("task_queue", json.dumps(task))
    # [2] 채널에서 결과를 기다림 (listen)
    pubsub = redis_client.pubsub()
    pubsub.subscribe(task_id)
    # [3] 클라이언트에 응답

    return
