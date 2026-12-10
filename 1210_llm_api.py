# 1210 오전 2교시
# llm/api.py

from fastapi import FastAPI
from openai import OpenAI

# [클라이언트] FastAPI서버 -> [서버] OpenAI 서버
client = OpenAI()

app = FastAPI(title="OpenAI API 호출 서버")

