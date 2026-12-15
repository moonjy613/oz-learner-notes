FROM python:3.14-slim
WORKDIR /app
COPY main.py main.py
COPY connection.py connection.py 
RUN pip install "fastapi[standard]" sqlalchemy pymysql cryptography redis
CMD ["fastapi", "run", "--reload"]