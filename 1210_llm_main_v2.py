# 1210 오전
# llm/main.py
# Depends추가됨

from contextlib import asynccontextmanager

from fastapi import FastAPI, Body, Request, Depends
from fastapi.responses import StreamingResponse
from llama_cpp import Llama

@asynccontextmanager
async def lifespan(app):
    app.state.llm = Llama(
        model_path="./models/Llama-3.2-1B-Instruct-Q4_K_M.gguf",
        n_context=4096, 
        n_threads=2,    
        verbose=False,  
        chat_format="llama-3", 
    )
    yield

app = FastAPI(
    title="LLM 추론 API",
    lifespan=lifespan  
    )

SYSTEM_PROMPT = (
    "You are a concise assistant."
    "Always reply in the same language as the user's input."
    "Do not change the language."
    "Do not mix languages."
)
context = [
    {"role": "system", "content": SYSTEM_PROMPT},
    ]

def get_llm(request: Request):
    return request.app.state.llm

# api 정의
@app.post(
    "/chats",
    summary="LLM 채팅 API"
)
def create_chat_handler(     
    user_prompt: str = Body(embed=True),
    llm = Depends(get_llm),
):
    context.append(
            {"role": "user", "content": user_prompt}
    )

    def token_generator(): 
        response = llm.create_chat_completion(
            messages=context,
                max_tokens=256, 
                temperature=0.7,
                stream=True,   
            )
        assistant_prompt = ""
        for chunck in response:
            token = chunck["choices"][0]["delta"].get("content")
            if token:
                assistant_prompt += token
                yield token

        context.append(
            {"role": "assisstant", "content": assistant_prompt}
        )

    return StreamingResponse(
        token_generator(),    
        media_type="text/event-stream", 
    )
