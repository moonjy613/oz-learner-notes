from redis import asyncio as aredis

import json
import uuid

from fastapi import FastAPI, Body
from fastapi.responses import StreamingResponse 

redis_client = aredis.from_url(
    "redis://redis:6379",
    decode_responses=True,
)

app = FastAPI(title="도커 컨테이너 서버")

@app.post(
    "/llama",
    summary="Llama 호출 API"
)
async def llama_chat_handler(
    user_prompt: str = Body(embed=True),
):

    # [0] 채널 구독 (subscribe)
    task_id = str(uuid.uuid4())

    # [1] 대기열에 작업을 enqueue
    task = {
        "task_id": task_id,     # 작업을 구분하는 식별자
        "prompt": user_prompt,
    }
    # task를 JSON으로 변환해서, 대기열에 enqueue
    await redis_client.lpush("task_queue", json.dumps(task))

    async def event_generator():
        pubsub = redis_client.pubsub()
        await pubsub.subscribe(task_id)
    
        # [2] 채널에서 결과를 기다림 (listen)
        async for message in pubsub.listen(): #listen해놓고 message가 계속 나오게 한다
            # 시스템적인 메시지까지 오기도함 그걸 무시하게끔 if 조건문도 추가함. 원하는 타입이 아니면, 다음메시지로 넘어가기
            if message["type"] != "message":
                continue
    
            token = message["data"]

            # 추론 완료 신호를 수신하면 반복문 종료
            if token == "[DONE]":
                break
            yield token
    
        await pubsub.unsubscribe(task_id) ## 결과 수신 완료 후 채널 구독을 해제하여 불필요한 메시지 전달 및 자원 낭비를 방지함.
        await pubsub.close()  # 연결 자체도 종료해줘야함
        


    # [3] 클라이언트에 응답

    return StreamingResponse(
        event_generator(),
        media_type="text/event-stream",
        )
