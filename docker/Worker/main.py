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
    
    # Redis의 작업 대기열에서 추론할 작업을 꺼냄.
    # 문제1: task = redis_client.rpop("task_queue") -->  taskque가 비어있는 경우 (요청이 없는 타이밍), rpop을 하면 nil이나오고 이후 코드가 동작하지 않음
    # task_queue는 api/main.py에서 최초 LPUSH 실행 시 해당 Key가 존재하지 않으면 Redis 내부에 자동으로 생성됨.
    # 별도의 변수 선언이나 대기열 생성 과정이 필요하지 않음.
    
    #문제1의 해결이 될 수 없는 예시:
    # if task is None: continue
        # 작업 큐가 비어 있으면 이후 코드를 실행하지 않고
        # 반복문의 처음으로 돌아가 다시 작업을 확인함.
        # 단, 대기 없이 반복하므로 불필요한 자원 소모가 발생할 수 있음.
    
    # 문제1의 해결책: brpop: blocking right pop
    _, task = redis_client.brpop("task_queue")

        # BRPOP은 (큐 이름, 작업 데이터)를 튜플로 반환함.
        # 튜플 언패킹(Unpacking)을 통해 큐 이름은 사용하지 않으므로 _에 할당하고,
        # 실제 추론에 필요한 작업 데이터만 task에 할당함.
        # 작업 큐가 비어 있으면 새로운 작업이 들어올 때까지 대기하여
        # 불필요한 반복 요청(Busy Polling)과 자원 소모를 방지함.

    task_dict = json.loads(task)

    task_id = task_dict["task_id"]
    user_prompt = task_dict["prompt"]


    # [3] 추론
    response = llm.create_chat_completion(
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},   # 이번 실습에서는 모델의 행동 지침(System Prompt)과 사용자 질문(User Prompt)을 함께 전달하여 추론함.
            {"role": "user", "content": user_prompt},
        ],
        max_tokens=256,
        temperature=0.7,
    )

    answer = response["choices"][0]["message"].get("content")

    # [4] 결과를 publish
    redis_client.publish(task_id, answer)

# [2] ~ [4] 반복 (그 다음 작업을 이어서 해야함)
# 반복이니까 반복문으로 구현: [2]~[4]위에  while True: 를 추가하여 모든 코드를 들여쓰기함


# 이후 외부 터미널로 빌드를 다시 해줘야함
# 1. docker desktop 켜기
# 2. 외부 터미널에 다음을 실행: docker compose up -d --build
# 3. build 완료되면 docker desktop에 container에 docker가 켜짐
# 4. swagger 서버로 확인: http://127.0.0.1:9000 (chrome으로 접속) 하여 try it out > python 이 뭐야? > execute 
# 5. result가 200으로 나와야함

