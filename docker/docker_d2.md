# docker d2
### d1: docker hub에서 Python: 3.10-slim을 다운받아서 -> 도커 이미지 다운 받고 --> 도커 이미지 실행 --> 도커 컨테이너 실행, 중지, 재시작, 종료 (삭제) 상태 모두 실행해봄
---
## 도커파일 작성: 이미지를 만들기 위한 문서 (FastAPI코드, queue (대기), 추론서버 등 정의 할 수 있음 )
## 이미지 빌드: 도커 이미지 직접 만들기

---

# Docker 2일차 — Dockerfile 작성 및 이미지 빌드

## 1. 학습 목표

- Dockerfile의 개념과 역할 이해
- Dockerfile을 작성하여 직접 실행 환경 구성
- Docker 이미지 빌드 및 컨테이너 실행

## 2. 실습 준비 및 실행 환경의 문제

VS Code에서 다음 두 파일을 생성하였다.

- `Dockerfile`: Docker 이미지를 만들기 위한 설계도
- `main.py`: 컨테이너 내부에서 실행할 Python 프로그램

### main.py

```python
from fastapi import FastAPI

app = FastAPI(title="도커 컨테이너 서버")
```

현재 로컬 실행 환경에서는 FastAPI를 사용할 수 없는 상태이다.

- VS Code의 fastapi 노란색 밑줄: 현재 선택된 Python 환경에서 라이브러리를 찾지 못함
- `fastapi dev` 실행 시 `zsh: command not found: fastapi` 발생

로컬 환경에 FastAPI를 직접 설치하는 대신, Docker를 이용하여 독립적인 실행 환경을 구성하고자 한다.

## 3. Dockerfile의 개념

Dockerfile은 Docker 이미지를 빌드하기 위한 설계도이다.
프로그램 실행에 필요한 운영 환경, 라이브러리, 소스 코드 등을 정의한다.

모든 환경을 처음부터 구성할 필요 없이, 기존 이미지(Base Image)를 기반으로 필요한 요소를 추가할 수 있다.

### 실행 환경 구성 구조

```text
main.py        ← 소스 코드 추가
FastAPI        ← 라이브러리 설치
──────────────────────────
pip            ┐
Python 3.14    ├ Base Image
Linux          ┘
```

Linux부터 직접 구성하는 대신, Python과 pip가 이미 포함된 Python 이미지를 활용한다.

## 4. Dockerfile 작성

```dockerfile
FROM python:3.14-slim
WORKDIR /app
COPY main.py main.py
RUN pip install "fastapi[standard]"
```

### 명령어별 설명

| 명령어 | 역할 | 설명 |
|---|---|---|
| FROM | 기반 이미지 지정 | Python 3.14가 설치된 경량 Linux 이미지 사용 |
| WORKDIR | 작업 디렉토리 지정 | 이미지 내부의 `/app`을 기본 작업 위치로 지정 (없으면 생성) |
| COPY | 파일 복사 | 로컬의 `main.py`를 이미지 내부의 `/app/main.py`로 복사 |
| RUN | 명령어 실행 | 이미지 빌드 과정에서 FastAPI 및 관련 패키지 설치 |

### COPY 명령어의 동작

```text
내 컴퓨터 (Host)          Docker Image
docker/                   /app/
├── Dockerfile            └── main.py
└── main.py  ── COPY ──→
```

`WORKDIR /app`을 지정했으므로 다음 두 명령어는 동일한 결과를 만든다.

```dockerfile
COPY main.py main.py
COPY main.py /app/main.py
```

## 5. 핵심 개념 및 주의사항

- Base Image: 새로운 이미지를 만들기 위한 기반 이미지
- slim: 불필요한 패키지를 줄인 경량 이미지
- WORKDIR: 로컬이 아닌 이미지 내부의 작업 위치 지정
- COPY: 파일을 연결하는 것이 아니라 복사하는 방식이므로 로컬 파일을 수정해도 기존 이미지에 자동 반영되지 않음
- RUN: Dockerfile 작성 시점이 아닌 이미지 빌드 시점에 실행
- Docker 이미지 내부에 설치된 라이브러리는 로컬 Python 환경에 영향을 주지 않음

Docker를 활용하면 소스 코드뿐만 아니라 프로그램 실행에 필요한 환경까지 함께 구성할 수 있다.

## 6. 현재 실습 진행 상태

- [x] Dockerfile 및 main.py 생성
- [x] 로컬 실행 환경의 문제 확인
- [x] Base Image 지정 (FROM)
- [x] 작업 디렉토리 지정 (WORKDIR)
- [x] 소스 코드 복사 설정 (COPY)
- [x] 라이브러리 설치 명령 작성 (RUN)
- [ ] Docker 이미지 빌드
- [ ] 컨테이너 생성 및 실행

현재는 Dockerfile을 작성하는 단계이며, 실제 이미지 빌드 및 라이브러리 설치는 아직 진행하지 않았다.

