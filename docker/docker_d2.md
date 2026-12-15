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

---
## 오전 2교시
---
## Docker 네트워크와 포트 매핑

### 1. 컨테이너와 호스트의 네트워크 분리

Docker 컨테이너와 내 컴퓨터(Host)는 독립적인 네트워크 환경을 가진다.

- Host의 `127.0.0.1`은 내 컴퓨터 자신을 의미한다.
- Container의 `127.0.0.1`은 컨테이너 자신을 의미한다.
- 따라서 컨테이너 내부에서 FastAPI가 실행되더라도 Host에서 바로 접근할 수 없다.

외부에서 접속하려면 다음 두 가지 설정이 필요하다.

1. 컨테이너 내부 서버가 외부 연결을 받을 수 있도록 설정
2. Host와 Container의 포트를 연결(Port Mapping)

### 2. Dockerfile 수정

기존:

```dockerfile
CMD ["fastapi", "dev"]
```

변경:

```dockerfile
CMD ["fastapi", "run", "--reload"]
```

- `fastapi dev`: 기본적으로 `127.0.0.1`에 바인딩
- `fastapi run`: 기본적으로 `0.0.0.0`에 바인딩하여 외부 연결 허용
- `--reload`: 소스 코드 변경 감지 및 서버 자동 재시작

### 3. 이미지 재빌드 및 포트 매핑

Dockerfile을 수정해도 기존 이미지에는 자동으로 반영되지 않으므로 재빌드가 필요하다.

```bash
docker build -t myapp .
docker run -p 9000:8000 myapp
```

- `-p`: Port Mapping 옵션
- `9000`: Host의 포트
- `8000`: Container의 포트

접속 흐름:

```text
Chrome
  ↓
Host (127.0.0.1:9000)
  ↓ Port Mapping
Container (8000)
  ↓
FastAPI
```

Chrome에서 `http://127.0.0.1:9000/docs` 접속 성공.

> 재빌드 시 변경되지 않은 부분은 기존 빌드 캐시(CACHED)를 활용하므로 빌드 시간을 단축할 수 있다.

---

## Docker Compose

### 1. Docker Compose가 필요한 이유

실제 웹 서비스는 하나의 프로그램으로만 구성되지 않는다.

| 구성 요소 | 역할 |
|---|---|
| FastAPI | API 서버 |
| MySQL / PostgreSQL | 데이터베이스 |
| Redis | 캐싱, 큐, 메시지 처리 등 |
| Nginx | Reverse Proxy |
| AI 추론 서버 | AI 모델 서빙 |

여러 프로젝트를 동시에 개발하거나 하나의 프로젝트에서 여러 컨테이너를 사용하면 개별적인 환경 설정, 네트워크 연결, 실행 및 종료 관리가 복잡해진다.

Docker Compose는 여러 컨테이너를 하나의 프로젝트 단위로 구성하고 관리하는 도구이다.

주요 장점:
- 여러 컨테이너 일괄 실행 및 종료
- 컨테이너 실행 환경을 코드로 정의
- 실행 순서 및 의존 관계 관리
- 기본 네트워크 자동 구성
- 프로젝트별 독립적인 환경 관리

### 2. docker-compose.yml 생성

프로젝트 디렉터리에 `docker-compose.yml` 파일을 생성한다.

```text
docker/
├── Dockerfile
├── main.py
└── docker-compose.yml
```

YAML은 들여쓰기를 통해 데이터의 계층 및 포함 관계를 표현한다.

```yaml
parent:
  child:
    grand-child:
```

### 3. Service 정의

```yaml
services:
  api:
    image: myapp
```

| 항목 | 설명 |
|---|---|
| `services` | 프로젝트에서 관리할 서비스 정의 영역 |
| `api` | 개발자가 지정한 서비스 이름 |
| `image` | 해당 서비스에서 사용할 이미지 |

Service는 컨테이너의 실행 조건과 역할을 정의하는 논리적 관리 단위이다.

Container는 해당 정의를 기반으로 실제 생성 및 실행되는 인스턴스이다.

```text
Service: api
 ├── Container: api-1
 ├── Container: api-2
 └── Container: api-3
```

기본적으로 서비스당 하나의 컨테이너가 생성되지만, 필요에 따라 여러 개로 확장할 수 있다.

### 4. image 대신 build 사용

```yaml
services:
  api:
    build: .
```

- `image: myapp`: 기존 이미지 사용
- `build: .`: 현재 디렉터리를 빌드 대상으로 지정하여 Dockerfile 기반으로 이미지 빌드

단, `build`를 설정했다고 해서 매번 자동으로 재빌드되는 것은 아니다.

변경 사항을 반영하기 위해 재빌드하려면 다음 명령어를 사용한다.

```bash
docker compose up --build
```

### 5. 포트 매핑 설정

최종 docker-compose.yml:

```yaml
services:
  api:
    build: .
    ports:
      - "9000:8000"
```

- `ports`: Host와 Container 간 포트 매핑 설정
- `9000:8000`: Host의 9000번 포트를 Container의 8000번 포트에 연결
- `-`: YAML에서 리스트 항목을 나타내는 기호

### 6. 기존 컨테이너 정리

기존 `docker run`으로 실행한 컨테이너를 Docker Desktop에서 중지하고 삭제하였다.

동일한 Host 포트를 사용하는 컨테이너가 동시에 실행되면 포트 충돌이 발생할 수 있다.

포트 충돌 방지만을 위해서는 중지로 충분하지만, 이번 실습에서는 기존 컨테이너를 삭제하여 정리하였다.

컨테이너 종료 후 Chrome에서 접속이 불가능해진 것을 확인하였다.

### 7. Docker Compose 실행

YAML 파일이 위치한 디렉터리에서 실행한다.

```bash
docker compose up
```

실행 결과:

```text
Image docker-api          Built
Network docker_default    Created
Container docker-api-1    Created
```

Compose가 이미지 빌드, 네트워크 구성, 컨테이너 생성 및 실행을 처리한다.

Chrome에서 `http://127.0.0.1:9000/docs` 재접속 성공.

### 8. Docker Desktop에서 프로젝트 확인

Docker Compose를 사용하면 여러 컨테이너가 하나의 프로젝트 그룹으로 표시된다.

```text
docker (프로젝트)
 └── api-1 (컨테이너)
```

자동 생성된 이름:

| 항목 | 이름 |
|---|---|
| 프로젝트 | docker |
| 서비스 | api |
| 이미지 | docker-api:latest |
| 컨테이너 | docker-api-1 |
| 네트워크 | docker_default |

기본적으로 프로젝트 이름은 폴더명을 사용한다.

컨테이너 이름은 프로젝트명, 서비스명, 컨테이너 번호를 조합하여 생성된다.

향후 다른 서비스를 추가하면 다음과 같이 관리할 수 있다.

```text
docker/
├── api-1
├── db-1
├── redis-1
└── inference-1
```

### 9. Detached Mode (백그라운드 실행)

`docker compose up` 실행 중 터미널에서 `d` 키를 눌러 Detach하였다.

Detach는 컨테이너를 종료하지 않고 터미널과의 연결만 분리하는 것이다.

처음부터 백그라운드로 실행하려면:

```bash
docker compose up -d
```

| 구분 | 설명 |
|---|---|
| Attach | 터미널에 실행 로그가 계속 출력됨 |
| Detach | 컨테이너는 실행 상태를 유지하며 터미널 사용 가능 |
| Stop | 컨테이너 실행 자체를 중지 |

### 10. Docker Compose 종료

```bash
docker compose down
```

실행 결과:

```text
Container docker-api-1    Removed
Network docker_default    Removed
```

Compose로 생성한 컨테이너를 중지 및 삭제하고 기본 네트워크를 제거한다.

이미지와 소스 코드, Dockerfile, docker-compose.yml은 그대로 유지된다.

---

## 오전 수업 핵심 명령어 정리

| 명령어 | 설명 |
|---|---|
| `docker build -t myapp .` | 이미지 빌드 |
| `docker images` | 이미지 목록 확인 |
| `docker run myapp` | 컨테이너 생성 및 실행 |
| `docker run -p 9000:8000 myapp` | 포트 매핑 및 실행 |
| `docker compose up` | Compose 프로젝트 실행 |
| `docker compose up --build` | 이미지 재빌드 및 실행 |
| `docker compose up -d` | 백그라운드 실행 |
| `docker compose ps` | 컨테이너 상태 확인 |
| `docker compose logs -f` | 실시간 로그 확인 |
| `docker compose stop` | 컨테이너 중지 |
| `docker compose down` | 컨테이너 및 기본 네트워크 제거 |

## 핵심 개념 비교

| 개념 | 역할 |
|---|---|
| main.py | 무엇을 실행할 것인가? |
| Dockerfile | 어떤 실행 환경을 만들 것인가? |
| Docker Image | 설계도를 기반으로 만들어진 정적 실행 패키지 |
| Docker Container | 이미지를 기반으로 생성된 실행 인스턴스 |
| Docker Compose | 여러 컨테이너를 어떻게 구성하고 관리할 것인가? |

Docker는 애플리케이션과 실행 환경을 패키지화하고,
Docker Compose는 여러 컨테이너를 프로젝트 단위로 구성하고 관리한다.

> 2026.12.11 Docker 2일차 오전 수업 완료

---
# 오후 수업 — Session 1. Docker Compose와 MySQL 연동

## 1. 실습 목표

- MySQL을 별도의 Docker 컨테이너로 실행
- Docker Compose를 통해 FastAPI와 MySQL을 함께 관리
- MySQL에 접속하여 테이블 생성 및 데이터 추가
- 서로 다른 컨테이너 간 네트워크 통신 이해
- FastAPI에서 MySQL 데이터를 조회하는 API 구현

## 2. MySQL 서비스 추가

기존 `docker-compose.yml`에 `db` 서비스를 추가하였다.

```yaml
services:
  api:
    build: .
    ports:
      - "9000:8000"

  db:
    image: mysql:8.0
    environment:
      MYSQL_ROOT_PASSWORD: password
      MYSQL_DATABASE: fastapi
```

| 항목 | 설명 |
|---|---|
| `db` | MySQL 서비스의 이름 |
| `image: mysql:8.0` | Docker Hub의 공식 MySQL 이미지 사용 |
| `environment` | 컨테이너에 전달할 환경변수 |
| `MYSQL_ROOT_PASSWORD` | MySQL root 계정의 비밀번호 |
| `MYSQL_DATABASE` | 최초 초기화 시 생성할 데이터베이스 이름 |

공식 이미지에서 지원하는 환경변수는 Docker Hub 공식 문서에서 확인할 수 있다.

- https://hub.docker.com/_/mysql

※ 실습용 비밀번호이며, 실제 서비스에서는 비밀번호를 코드에 직접 작성하지 않는 것이 좋다.

## 3. 여러 컨테이너 동시 실행

```bash
docker compose up -d
```

- `-d`: Detached mode (백그라운드 실행)
- FastAPI와 MySQL 컨테이너를 한 번에 실행
- Compose가 기본 네트워크를 자동으로 생성

실행 결과:

```text
Network docker_default    Created
Container docker-db-1     Started
Container docker-api-1    Started
```

이미 로컬에 `mysql:8.0` 이미지가 존재했기 때문에 강사님과 달리 이미지 다운로드(Pull) 과정은 나타나지 않았다.

Docker Desktop에서도 두 컨테이너가 동일한 프로젝트에 묶여 실행되는 것을 확인하였다.

## 4. MySQL 컨테이너 내부 접속

```bash
docker exec -it docker-db-1 bash
```

| 명령어 | 의미 |
|---|---|
| `exec` | 실행 중인 컨테이너 내부에서 명령어 실행 |
| `-i` | Interactive: 표준 입력 유지 |
| `-t` | TTY: 가상 터미널 할당 |
| `docker-db-1` | 접속할 컨테이너 이름 |
| `bash` | 컨테이너 내부에서 실행할 셸 |

컨테이너 내부에서 MySQL에 로그인한다.

```bash
mysql -u root -p
```

비밀번호 입력 후 `mysql>` 프롬프트가 나타나면 접속 성공이다.

### 접속 구조

```text
내 컴퓨터 터미널
    └── Docker 컨테이너 (docker-db-1)
            └── Bash
                  └── MySQL Client
                        └── MySQL Server
```

## 5. 데이터베이스 및 테이블 생성

### 데이터베이스 확인 및 선택

```sql
SHOW DATABASES;
USE fastapi;
SHOW TABLES;
```

`fastapi` 데이터베이스는 Compose 파일의 `MYSQL_DATABASE` 설정을 통해 자동 생성되었다.

주의: `SHOW DATABASE;`가 아닌 `SHOW DATABASES;`를 사용해야 한다.

### 테이블 생성

```sql
CREATE TABLE user (
    id INT PRIMARY KEY AUTO_INCREMENT,
    name VARCHAR(50),
    age INT
);
```

### 데이터 추가

```sql
INSERT INTO user (name, age)
VALUES ('alex', 20), ('bob', 30), ('chris', 40);
```

### 데이터 조회

```sql
SELECT * FROM user;
```

조회 결과:

| id | name | age |
|---|---|---|
| 1 | alex | 20 |
| 2 | bob | 30 |
| 3 | chris | 40 |

MySQL과 컨테이너의 Bash에서 나오기 위해 `Ctrl+D`를 각각 한 번씩, 총 두 번 실행하였다.

컨테이너 자체가 종료되는 것은 아니다.

## 6. FastAPI와 MySQL 컨테이너 간 통신

Docker Compose는 동일한 프로젝트 내의 서비스들이 기본 네트워크를 통해 서로 통신할 수 있도록 구성한다.

따라서 FastAPI에서 MySQL에 접속할 때 IP 주소 대신 서비스 이름인 `db`를 사용할 수 있다.

```text
내 컴퓨터 (Host)
    │
    │ localhost:9000
    ▼
┌──────────────────────────────────────┐
│ Docker Compose (docker_default)      │
│                                      │
│  FastAPI 컨테이너    MySQL 컨테이너   │
│  ┌────────────┐     ┌────────────┐   │
│  │ api        │     │ db         │   │
│  │ Port: 8000 │ ──▶ │ Port: 3306 │   │
│  └────────────┘     └────────────┘   │
│                                      │
└──────────────────────────────────────┘
```

- Host → FastAPI: `localhost:9000`
- FastAPI → MySQL: `db:3306`
- MySQL은 외부에 포트를 공개하지 않아도 내부 통신이 가능하다.

## 7. connection.py 작성

데이터베이스 연결 및 세션 관리를 위한 파일을 추가하였다.

```python
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

DATABASE_URL = "mysql+pymysql://root:password@db:3306/fastapi"

engine = create_engine(DATABASE_URL)

SessionFactory = sessionmaker(
    bind=engine,
    autoflush=False,
    autocommit=False,
    expire_on_commit=False,
)
```

### DATABASE_URL 구성

| 구성 요소 | 의미 |
|---|---|
| `mysql` | 데이터베이스 종류 |
| `pymysql` | Python에서 MySQL에 접속하기 위한 드라이버 |
| `root` | 사용자 계정 |
| `password` | 비밀번호 |
| `db` | Docker Compose 서비스 이름 |
| `3306` | MySQL 기본 포트 |
| `fastapi` | 데이터베이스 이름 |

### 주요 개념

- `engine`: 데이터베이스 연결을 관리하는 객체
- `sessionmaker`: 세션을 생성하는 팩토리
- `SessionFactory()`: 실제 DB 작업에 사용할 세션 생성

### 세션을 사용하는 세 가지 방법

1. 직접 생성하고 `session.close()`로 종료
2. Context Manager (`with`)를 사용하여 자동 종료
3. FastAPI의 의존성 주입 (`Depends`) 활용

이번 실습에서는 Context Manager 방식을 사용하였다.

## 8. main.py 수정 — 전체 사용자 조회 API

```python
from fastapi import FastAPI
from sqlalchemy import text

from connection import SessionFactory

app = FastAPI(title="도커 컨테이너 서버")


@app.get(
    "/users",
    summary="전체 사용자 조회 API"
)
def get_users_handler():
    with SessionFactory() as session:
        stmt = text("SELECT * FROM user;")
        rows = session.execute(stmt).fetchall()
        users = [row._asdict() for row in rows]

    return {"users": users}
```

### API 실행 흐름

```text
GET /users 요청
      ↓
FastAPI 핸들러 실행
      ↓
SessionFactory()로 세션 생성
      ↓
MySQL 컨테이너에 SQL 쿼리 전달
      ↓
fetchall()로 전체 조회 결과 가져오기
      ↓
_asdict()로 각 행을 딕셔너리로 변환
      ↓
JSON 응답 반환
```

이번 실습에서는 ORM 모델을 별도로 정의하지 않고 SQLAlchemy의 `text()`를 통해 SQL 쿼리를 직접 실행하였다.

## 9. Dockerfile 수정

MySQL 연동에 필요한 라이브러리를 추가하였다.

```dockerfile
FROM python:3.14-slim

WORKDIR /app

COPY main.py main.py
COPY connection.py connection.py

RUN pip install "fastapi[standard]" sqlalchemy pymysql cryptography

CMD ["fastapi", "run", "--reload"]
```

| 라이브러리 | 역할 |
|---|---|
| `fastapi[standard]` | FastAPI 서버 실행 |
| `sqlalchemy` | 데이터베이스 연결 및 SQL 실행 |
| `pymysql` | MySQL 접속 드라이버 |
| `cryptography` | 일부 MySQL 인증 방식 지원 |

새로 생성한 `connection.py` 역시 이미지 내부에 복사되어야 한다.

## 10. Docker Compose 재실행 및 재빌드

일반 실행:

```bash
docker compose up -d
```

이미지 재빌드 후 실행:

```bash
docker compose up -d --build
```

`build: .`이 Compose 파일에 정의되어 있더라도 매번 자동으로 재빌드되는 것은 아니다.

Dockerfile, 소스 코드, 설치 라이브러리 등이 변경되었다면 `--build` 옵션을 사용하여 변경사항을 이미지에 반영할 수 있다.

변경되지 않은 빌드 단계는 캐시를 재사용할 수 있다.

## 11. 현재 프로젝트 파일 구조

```text
Documents/OzWeb/docker/
├── Dockerfile
├── docker-compose.yml
├── main.py
└── connection.py
```

| 파일 | 역할 |
|---|---|
| `Dockerfile` | FastAPI 이미지의 실행 환경 정의 |
| `docker-compose.yml` | 여러 서비스의 실행 및 네트워크 구성 |
| `main.py` | FastAPI 애플리케이션 및 API 정의 |
| `connection.py` | MySQL 연결 및 세션 관리 |

## 12. 핵심 학습 내용

- Docker Compose를 이용하면 서로 다른 컨테이너를 하나의 프로젝트로 관리할 수 있다.
- 공식 이미지를 사용하면 MySQL을 직접 설치하지 않아도 된다.
- 동일한 Compose 네트워크에서는 서비스 이름으로 통신할 수 있다.
- 컨테이너 실행과 이미지 재빌드는 서로 다른 작업이다.
- 호스트에 라이브러리를 설치하는 것과 컨테이너 내부에 설치하는 것은 별개이다.

## 13. 실습 진행 상태

- [x] MySQL 서비스 정의
- [x] FastAPI 및 MySQL 컨테이너 동시 실행
- [x] MySQL 컨테이너 내부 접속
- [x] 데이터베이스 확인
- [x] 테이블 생성 및 데이터 추가
- [x] SQL 데이터 조회
- [x] connection.py 작성
- [x] 전체 사용자 조회 API 작성
- [x] Dockerfile 라이브러리 추가
- [x] Docker Compose 재실행
- [ ] 변경사항을 반영한 이미지 재빌드 확인
- [ ] Swagger를 통한 GET /users 테스트
- [ ] FastAPI와 MySQL 간 실제 데이터 통신 검증

---
## 오후 수업 2교시 — Docker Volume 및 시스템 아키텍처

### 1. FastAPI와 MySQL 컨테이너 연동 완료

- Dockerfile에 `connection.py` 복사 명령어 및 필요한 라이브러리 설치 명령어 추가
- `docker compose up -d --build`를 통해 이미지 재빌드 및 컨테이너 실행
- FastAPI 컨테이너에서 MySQL 컨테이너의 데이터를 조회
- `http://127.0.0.1:9000/users`에서 사용자 3명의 JSON 응답 확인

### 2. Docker 오류 확인 및 해결

Docker Desktop의 Logs 탭 또는 외부 터미널을 통해 오류 원인을 확인할 수 있다.

```bash
docker compose logs --tail=50 api
```

| 발생한 오류 | 원인 및 해결 |
|---|---|
| ERR_CONNECTION_REFUSED | API 서버 실행 실패, 컨테이너 상태 및 로그 확인 |
| ImportError | sessionmaker 오타 수정 후 재빌드 |
| Table doesn't exist | DB 테이블이 존재하지 않음 |
| services.volumes must be a mapping | YAML 들여쓰기 오류 수정 |
| Bash syntax error | Bash 환경에서 SQL을 실행함. MySQL 접속 후 실행 |
| No database selected | USE fastapi; 실행 후 쿼리 작성 |
| Broken pipe | MySQL 연결이 끊어진 상태에서 쿼리 실행 |

### 3. Docker Volume — 데이터 영속성 (Data Persistence)

컨테이너는 삭제 및 재생성될 수 있는 독립적인 실행 환경이다.
따라서 컨테이너를 재생성할 때 기존 데이터를 유지할 수 있도록 별도의 저장 공간을 연결해야 한다.

- `docker compose down` 이후 기존 DB 데이터를 조회하지 못하는 문제 확인
- Volume을 사용하여 컨테이너의 생명주기와 데이터의 생명주기를 분리
- 컨테이너가 삭제되어도 Volume에 저장된 데이터는 유지

#### Named Volume

Docker가 관리하는 외부 저장 공간을 MySQL의 데이터 저장 경로에 연결한다.

```yaml
services:
  db:
    volumes:
      - local_db:/var/lib/mysql

volumes:
  local_db:
```

- `local_db`: Docker가 관리하는 Volume 이름
- `/var/lib/mysql`: MySQL 컨테이너 내부의 데이터 저장 경로
- `docker compose down` 이후에도 Named Volume은 유지됨
- 단, `docker compose down -v` 실행 시 해당 Volume도 삭제될 수 있으므로 주의

### 4. Docker Volume의 응용 — 소스코드 실시간 반영

기존 Dockerfile의 COPY 방식은 빌드 시점의 소스코드를 이미지에 복사하는 방식이다.

따라서 로컬에서 main.py를 수정하더라도 기존 컨테이너에는 자동으로 반영되지 않는다.

이를 해결하기 위해 Bind Mount를 활용한다.

```yaml
services:
  api:
    volumes:
      - .:/app
```

- `.`: 로컬 프로젝트 폴더
- `/app`: API 컨테이너 내부 작업 디렉터리
- 로컬 소스코드와 컨테이너 내부 파일을 연결
- FastAPI의 `--reload` 옵션과 함께 사용하면 코드 변경 사항이 자동 반영됨

#### Volume 활용 방식 비교

| 구분 | Named Volume | Bind Mount |
|---|---|---|
| 실습 설정 | local_db:/var/lib/mysql | .:/app |
| 주요 목적 | DB 데이터 영구 보존 | 소스코드 실시간 반영 |
| 저장 공간 | Docker 관리 영역 | 로컬 프로젝트 폴더 |
| 적용 대상 | MySQL 컨테이너 | FastAPI 컨테이너 |

### 5. 최종 Docker Compose 구성

```yaml
services:
  api:
    build: .
    ports:
      - "9000:8000"
    volumes:
      - .:/app

  db:
    image: mysql:8.0
    environment:
      MYSQL_ROOT_PASSWORD: password
      MYSQL_DATABASE: fastapi
    volumes:
      - local_db:/var/lib/mysql

volumes:
  local_db:
```

설정 변경 후 외부 터미널에서 실행:

```bash
docker compose up -d
```

### 6. 다시 돌아보는 Docker 학습 목적 — LLM 추론 동시성 문제

LLM 추론 과정에서는 KV cache, attention buffer, context 등의 내부 상태가 사용된다.

하나의 모델 인스턴스를 여러 요청이 안전한 동시성 제어 없이 동시에 사용하면 다음과 같은 문제가 발생할 수 있다.

- Thread-safety 문제
- Race condition (경쟁 상태)
- 서로 다른 요청의 문맥 혼합
- 잘못된 응답 생성

#### 해결 방향: Queue와 Worker를 활용한 역할 분리

```mermaid
flowchart LR
    A[FastAPI] -->|Enqueue| B[Queue]
    B -->|Dequeue| C[Inference Worker]
    C --> D[LLM Inference]
```

- FastAPI: 사용자 요청 수신 및 작업 전달
- Queue: 처리할 작업을 저장하고 대기시키는 공간
- Enqueue: Queue에 작업을 추가하는 과정
- Dequeue: Queue에서 작업을 꺼내는 과정
- Inference Worker: 전달받은 작업의 모델 추론 수행

Worker가 작업을 하나씩 처리하도록 구성하면 동일한 모델 인스턴스에 대한 동시 접근 문제를 방지할 수 있다.

### 7. 시스템 아키텍처 (System Architecture)

시스템을 구성하는 여러 요소의 역할, 연결 관계 및 데이터 흐름을 설계하는 것.

Docker를 활용하면 API, DB, Queue, Inference Worker 등을 독립적인 실행 환경으로 구성하고 서로 연결할 수 있다.

오늘은 FastAPI와 MySQL을 분리하고 연결하는 실습을 진행했으며,
이를 통해 향후 LLM 추론 시스템을 구성하기 위한 기초를 학습하였다.

※ Queue와 Inference Worker는 오늘 개념적으로 학습했으며,
실제 구현까지 진행한 것은 아니다.

### 오늘의 핵심 정리

- Dockerfile: 프로그램을 어떤 환경에서 실행할 것인가?
- Docker Compose: 여러 컨테이너를 어떻게 구성하고 관리할 것인가?
- Docker Network: 서로 다른 컨테이너가 어떻게 통신할 것인가?
- Named Volume: 컨테이너가 삭제되어도 데이터를 어떻게 유지할 것인가?
- Bind Mount: 로컬 파일의 변경 사항을 어떻게 반영할 것인가?
- System Architecture: 시스템의 구성 요소를 어떻게 분리하고 연결할 것인가?

결국 Docker 자체를 배우는 것이 최종 목적이 아니라,
안정적인 AI 추론 서비스를 구축하기 위한 시스템 구성 방법을 배우는 과정이다.