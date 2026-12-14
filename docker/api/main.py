from fastapi import FastAPI

app = FastAPI(title="도커 컨테이너 서버")

@app.post(
    "/llama",
    summary="Llama 호출 API"
)
def llama_chat_handler(
    user_prompt: st = Body(embed=True)
):

    # [1] 대기열에 작업을 enqueue
    # [2] 채널에서 결과를 기다림
    # [3] 클라이언트에 응답

    return
