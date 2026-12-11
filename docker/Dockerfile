FROM python:3.14-slim
WORKDIR /app
COPY main.py main.py
RUN pip install "fastapi[standard]" sqlalchemy
CMD ["fastapi", "run", "--reload"]