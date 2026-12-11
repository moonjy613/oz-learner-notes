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

---
## 7. Dockerfile 작성 완료 — CMD 추가

```dockerfile
FROM python:3.14-slim
WORKDIR /app
COPY main.py main.py
RUN pip install "fastapi[standard]"
CMD ["fastapi", "dev"]
```

`CMD`는 컨테이너가 시작될 때 기본적으로 실행할 명령어를 지정한다.
이번 실습에서는 컨테이너 내부에서 `fastapi dev`를 실행하도록 설정하였다.

### RUN vs. CMD

| 구분 | RUN | CMD |
|---|---|---|
| 실행 시점 | 이미지 빌드 시 | 컨테이너 시작 시 |
| 목적 | 실행 환경 구성 | 프로그램 실행 |
| 실습 내용 | FastAPI 설치 | FastAPI 서버 실행 |
| 관련 명령어 | docker build | docker run |

- RUN: 프로그램을 실행할 수 있도록 준비
- CMD: 준비된 환경에서 프로그램 실행

## 8. Docker 이미지 빌드

### 8-1. 작업 디렉토리 확인

외부 터미널에서 다음 명령어를 실행하였다.

```bash
pwd
code .
ls
```

| 명령어 | 설명 |
|---|---|
| pwd | 현재 작업 디렉토리 경로 확인 |
| code . | 현재 디렉토리를 VS Code로 열기 |
| ls | 현재 디렉토리 내 파일 확인 |

Dockerfile과 main.py가 동일한 디렉토리에 있는 것을 확인하였다.

### 8-2. 이미지 빌드 명령어 실행

```bash
docker build -t myapp .
```

| 구성 요소 | 설명 |
|---|---|
| docker build | Dockerfile을 기반으로 이미지 생성 |
| -t | 이미지 이름 및 태그 지정 옵션 (--tag) |
| myapp | 생성할 이미지 이름 |
| . | 현재 디렉토리를 빌드 컨텍스트로 지정 |

빌드 컨텍스트(Build Context)란 Docker가 이미지를 빌드할 때
참조할 수 있는 파일들의 범위를 의미한다.

### 8-3. 이미지 이름과 태그(Tag)

Docker 이미지는 `이미지이름:태그` 형태로 구분할 수 있다.

| 이미지 | 이름 | 태그 |
|---|---|---|
| python:3.14-slim | python | 3.14-slim |
| python:3.10 | python | 3.10 |
| myapp:1.0 | myapp | 1.0 |
| myapp | myapp | latest |

태그를 별도로 지정하지 않으면 기본적으로 `latest`가 사용된다.
단, latest가 반드시 실제 최신 버전을 의미하는 것은 아니다.

다음 두 명령어는 동일한 의미이다.

```bash
docker build -t myapp .
docker build -t myapp:latest .
```

## 9. 이미지 빌드 과정 및 결과 확인

### 9-1. 빌드 실행 과정

로컬에 `python:3.14-slim` 기반 이미지가 없으므로
Docker Hub에서 필요한 이미지 레이어를 먼저 다운로드하였다.

이후 Dockerfile에 작성된 명령어에 따라 이미지가 구성되었다.

| 단계 | 실행 내용 | 결과 | 소요 시간 |
|---|---|---|---|
| 1/4 | FROM python:3.14-slim | 기반 이미지 다운로드 및 압축 해제 | 6.4초 |
| 2/4 | WORKDIR /app | 작업 디렉토리 생성 및 지정 | 0.3초 |
| 3/4 | COPY main.py main.py | 소스 코드 복사 | 0.0초 |
| 4/4 | RUN pip install "fastapi[standard]" | FastAPI 및 관련 패키지 설치 | 10.6초 |
| Export | exporting to image | 최종 이미지 생성 및 저장 | 4.0초 |

CMD는 빌드 시 실행되는 명령어가 아니므로 별도의 실행 단계로 표시되지 않는다.
컨테이너 시작 시 사용할 기본 실행 명령으로 이미지에 저장된다.

### 9-2. 이미지 레이어와 캐시(Cache)

Docker 이미지는 여러 레이어(Layer)로 구성된다.

- Layer: 이미지를 구성하는 파일 시스템 변경 사항의 단위
- SHA256: 이미지 또는 레이어 등을 식별하고 무결성을 확인하는 데 사용되는 해시값
- Cache: 기존에 다운로드하거나 빌드한 결과를 재사용하는 방식

동일한 환경을 다시 빌드할 경우, 변경되지 않은 레이어를
재사용하여 빌드 시간을 줄일 수 있다.

### 9-3. 빌드 완료 확인

터미널에서 다음 로그를 확인하였다.

```text
exporting to image
naming to docker.io/library/myapp:latest
unpacking to docker.io/library/myapp:latest
```

오류 없이 빌드가 종료되었으며, `myapp:latest`라는 이름의
Docker 이미지가 로컬에 정상적으로 생성되었다.

위 로그는 Docker Hub에 이미지를 업로드했다는 의미는 아니다.

### 9-4. 최종 이미지 구성

```text
Docker Image (myapp:latest)
┌───────────────────────────────┐
│ CMD: fastapi dev              │  기본 실행 명령
├───────────────────────────────┤
│ FastAPI 및 관련 패키지         │  RUN
├───────────────────────────────┤
│ /app/main.py                  │  COPY
├───────────────────────────────┤
│ /app                          │  WORKDIR
├───────────────────────────────┤
│ pip                           │
│ Python 3.14                   │  FROM
│ Linux                         │
└───────────────────────────────┘
```

※ 위 구조는 이미지 구성 요소를 개념적으로 표현한 것이다.

## 10. 현재 실습 진행 상태

- [x] Dockerfile 및 main.py 생성
- [x] 로컬 실행 환경의 문제 확인
- [x] Base Image 지정 (FROM)
- [x] 작업 디렉토리 지정 (WORKDIR)
- [x] 소스 코드 복사 설정 (COPY)
- [x] 라이브러리 설치 명령 작성 (RUN)
- [x] 기본 실행 명령 지정 (CMD)
- [x] Base Image 다운로드
- [x] Docker 이미지 빌드
- [ ] 생성된 이미지 목록 확인
- [ ] 컨테이너 생성 및 실행
- [ ] FastAPI 서버 접속 및 테스트

현재 Docker 이미지 빌드까지 정상적으로 완료하였다.

로컬 Python 환경에 FastAPI를 직접 설치하지 않고도
FastAPI를 실행할 수 있는 별도의 환경을 이미지로 구성하였다.

단, 아직 컨테이너를 실행하지 않았으므로 FastAPI 서버가
실제로 실행되고 있는 상태는 아니다.

---
## 11. 생성된 Docker 이미지 확인

```bash
docker images
```

로컬에 저장된 이미지 목록을 확인하는 명령어이다.

- 이미지 이름 및 태그: `myapp:latest`
- Image ID: `6060853f4c14`
- Disk Usage: 약 438 MB

Docker Desktop의 Images → Local 메뉴에서도 동일한 이미지를 확인할 수 있다.

태그는 빌드 시 직접 지정하거나, 기존 이미지에 추가할 수 있다.

```bash
docker build -t myapp:1.0 .
docker tag myapp:latest myapp:1.0
```

## 12. Docker Image vs. Docker Container

이미지는 실행 환경과 프로그램을 담고 있는 정적인 상태이며,
실제로 프로그램을 실행하려면 컨테이너를 생성하고 실행해야 한다.

| 구분 | Image | Container |
|---|---|---|
| 역할 | 실행 환경 및 프로그램 저장 | 이미지 기반의 실행 인스턴스 |
| 상태 | 정적 상태 | 실행 또는 종료 상태 |
| 생성 | docker build | docker run |
| 목록 확인 | docker images | docker ps -a |

하나의 이미지로 여러 개의 독립적인 컨테이너를 생성할 수 있다.

```text
Dockerfile → build → Image → run → Container
   설계도           실행 환경        실행 인스턴스
```

## 13. Docker 컨테이너 생성 및 실행

외부 터미널에서 다음 명령어를 실행하였다.

```bash
docker run myapp
```

myapp:latest 이미지를 기반으로 컨테이너가 생성되고,
Dockerfile에 정의한 CMD가 실행된다.

```dockerfile
CMD ["fastapi", "dev"]
```

### 실행 결과

```text
Starting FastAPI in development mode
Uvicorn running on http://127.0.0.1:8000
Application startup complete.
```

로컬 Python 환경에 FastAPI를 직접 설치하지 않았음에도
Docker 컨테이너 내부에서 FastAPI 서버가 정상적으로 실행되었다.

## 14. 컨테이너 실행 상태 확인

Docker Desktop의 Containers 메뉴에서 실행 상태를 확인하였다.

| 항목 | 확인 결과 |
|---|---|
| Container Name | trusting_galois |
| Container ID | 7d3d4ffb9889 |
| Image | myapp |
| Status | Running |
| Port(s) | 연결되지 않음 |

컨테이너 이름을 별도로 지정하지 않으면 Docker가 자동으로 부여한다.

### 관련 명령어 (참고)

```bash
docker ps                         # 실행 중인 컨테이너 확인
docker ps -a                      # 전체 컨테이너 확인
docker run --name myserver myapp  # 컨테이너 이름 직접 지정
```

## 15. FastAPI 서버 접속 테스트 및 문제 확인

Chrome 브라우저에서 다음 주소로 접속을 시도하였다.

```text
http://127.0.0.1:8000/docs
```

### 결과

- 터미널: FastAPI 서버 정상 실행
- Docker Desktop: 컨테이너 정상 실행
- Chrome: ERR_CONNECTION_REFUSED (접속 실패)

### 원인 (개념 설명)

Docker 컨테이너는 호스트(내 컴퓨터)와 독립적인 네트워크 환경을 가진다.

- 컨테이너의 127.0.0.1: 컨테이너 자신의 localhost
- 내 컴퓨터의 127.0.0.1: 내 컴퓨터 자신의 localhost

현재 FastAPI는 컨테이너 내부의 localhost에 바인딩되어 있으며,
호스트와 컨테이너 사이의 포트 연결도 설정되지 않은 상태이다.

```text
내 컴퓨터 (Host)
┌─────────────────────────────────────┐
│ Chrome                              │
│ 127.0.0.1:8000                      │
│        │                            │
│        X 연결 실패                   │
│        │                            │
│  ┌───────────────────────────────┐  │
│  │ Docker Container              │  │
│  │ FastAPI: 127.0.0.1:8000        │  │
│  │ 서버 정상 실행 중              │  │
│  └───────────────────────────────┘  │
└─────────────────────────────────────┘
```

이를 해결하려면 호스트 바인딩(Host Binding)과
포트 매핑(Port Mapping)에 대한 이해가 필요하다.

## 16. 1교시 학습 결과

- [x] Dockerfile 작성
- [x] Base Image 다운로드
- [x] Docker 이미지 빌드
- [x] CLI 및 GUI에서 이미지 확인
- [x] 컨테이너 생성 및 실행
- [x] FastAPI 서버 실행 확인
- [x] 브라우저 접속 시도 및 연결 문제 확인
- [ ] 호스트와 컨테이너 간 네트워크 연결 설정
- [ ] Swagger UI 정상 접속

### 핵심 takeaway

Docker를 이용하면 로컬 환경에 필요한 라이브러리를 직접 설치하지 않고도
독립적인 실행 환경을 구성하여 프로그램을 실행할 수 있다.

단, 컨테이너 내부에서 서버가 실행되는 것과 호스트에서 해당 서버에
접속할 수 있는 것은 별개의 문제이다.

※ 1교시는 접속 실패를 확인한 단계에서 종료하였다.
네트워크 연결 문제에 대한 해결 실습은 아직 진행하지 않았다.