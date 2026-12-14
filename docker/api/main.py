from fastapi import FastAPI

app = FastAPI(title="도커 컨테이너 서버")

@app.post(
    "/llama",
    summary="Llama 호출 API"
)
def llama_chat_handler(
    user_prompt: st = Body(embed=True)
):
    return
