FROM python:3.14
WORKDIR /app
COPY . .
RUN pip install llama-cpp-python redis
CMD ["python", "-u", "main.py"]