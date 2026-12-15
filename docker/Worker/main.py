import redis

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

# [2] 작업큐에서 dequeue (여기서도 redis를 사용함)


# [3] 추론
# [4] 결과를 publish
# [2] ~ [4] 반복