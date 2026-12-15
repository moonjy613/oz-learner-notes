import redis
import json

from llama_cpp import Llama


redis_client = redis.from_url(
    "redis://redis:6379", 
    decode_responses=True,
    socket_timeout=None,
)

# [1] 모델 띄우기 (기본준비)
llm = Llama(
    model_path="./models/Llama-3.2-1B-Instruct-Q4_K_M.gguf",
    n_ctx=4096,
    n_threads=2,
    verbose=False,
    chat_format="llama-3",
)

SYSTEM_PROMPT = (
    "You are a concise assistant. "
    "Always reply in the same language as the user's input. "
    "Do not change the language. "
    "Do not mix languages."
)

while True: 
    # [2] 작업 큐에서 dequeue
    
    _, task = redis_client.brpop("task_queue")

    task_dict = json.loads(task)

    task_id = task_dict["task_id"]
    user_prompt = task_dict["prompt"]


    # [3] 추론
    response = llm.create_chat_completion(
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},  
            {"role": "user", "content": user_prompt},
        ],
        max_tokens=256,
        temperature=0.7,
        stream=True,
    )
    for chunk in response:
        token = chunk["choices"][0]["delta"].get("content")
        if token:
            # [4] 결과를 publish
            redis_client.publish(task_id, token)

    redis_client.publish(task_id, "[DONE]")

