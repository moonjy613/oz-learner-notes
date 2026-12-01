
# Day 2. FastAPI 개발 및 GitHub 팀 협업

- 날짜: 2026.12.01
- 학습 주제: Git Branch 전략, FastAPI, Pull Request, Merge Conflict
- 팀 (팀명): 1조 (일조라도안보이면)
- 역할: 팀장 / 개별 회원 조회 및 삭제 API 구현
- 팀원: 권지수님, 김지혜님, 전신애님
- 프로젝트: FastAPI를 활용하여 과제 요구사항에 따른 API를 모두 작성하고 git branch 병합 하기

---

## 1. Git Flow vs. GitHub Flow

| 구분 | Git Flow | GitHub Flow |
|---|---|---|
| 주요 브랜치 | main, develop | main |
| 기능 개발 | feature 브랜치 | feature 브랜치 |
| 병합 방식 | 일반적으로 develop을 거쳐 main에 병합 | PR을 통해 main에 직접 병합 |
| 특징 | 체계적인 릴리즈 관리 | 단순하고 빠른 협업 |
| 적합한 환경 | 정기적인 버전 배포 | 지속적인 개발 및 배포 |

이번 팀 과제에서는 GitHub Flow 방식을 활용하였다.

---

## 2. 과제 2번: API 개발 및 팀 협업

### 2.1. 과제 목적

- FastAPI를 활용한 REST API 구현
- 기능별 브랜치를 생성하여 독립적으로 개발
- Pull Request를 통한 팀원 간 코드 리뷰
- Merge Conflict 해결
- 각 팀원의 코드를 main 브랜치에 통합
- 통합된 API의 실행 및 정상 등록 확인

### 2.2. API 요구사항 및 역할 분담

| API | Method | Endpoint |
|---|---|---|
| 전체 회원 조회 | GET | /practice_api/users |
| 개별 회원 조회 | GET | /practice_api/users/{user_id} |
| 신규 회원 추가 | POST | /practice_api/users |
| 회원 정보 수정 | PATCH | /practice_api/users/{user_id} |
| 개별 회원 삭제 | DELETE | /practice_api/users/{user_id} |

**본인 담당 업무**

- 개별 회원 상세 조회 API
- 개별 회원 삭제 API
- 팀장으로서 PR 리뷰 및 코드 통합 관리

담당 브랜치: `feat/user-detail-delete`

---

## 3. 로컬 환경에서의 작업 과정

### Step 1. 원격 저장소 동기화

VS Code 터미널에서 원격 저장소의 최신 코드를 가져온다.

```bash
git switch main
git pull origin main
```

팀장으로서 팀원들이 공통으로 사용할
`app/apis/practice_apis.py` 파일과 초기 회원 데이터
(user_list)를 main 브랜치에 생성하고 push하였다.

```bash
git add app/apis/practice_apis.py
git commit -m "apis/practice_apis.py"
git push origin main
```

### Step 2. 기능별 브랜치 생성

```bash
git switch -c feat/user-detail-delete
```

현재 브랜치 확인:

```bash
git branch
```

처음에는 브랜치명에 `.py`를 포함하여 생성하였으나,
브랜치와 Python 파일은 서로 다른 개념이므로
브랜치명을 변경하였다.

```bash
git branch -m feat/user-detail-delete
```

### Step 3. Python 가상환경 구성

프로젝트에 pyproject.toml과 uv.lock이 존재하므로
uv를 활용하여 가상환경 및 의존성 패키지를 구성하였다.

```bash
uv --version
uv sync
```

**uv sync의 역할**

- 프로젝트 전용 .venv 생성
- 필요한 패키지 설치
- 프로젝트 의존성 및 패키지 버전 동기화

기존 Conda 환경을 비활성화하고
프로젝트 전용 가상환경을 활성화하였다.

```bash
conda deactivate
source .venv/bin/activate
```

가상환경 및 FastAPI 설치 확인:

```bash
which python
echo $VIRTUAL_ENV
fastapi --version
```

### Step 4. FastAPI 개발 서버 실행 및 종료

```bash
fastapi dev app/main.py
```

Swagger UI 접속 주소:

http://127.0.0.1:8000/docs

서버 실행 확인 후 Ctrl + C를 사용하여 서버를 종료한다.

| 명령어 | 역할 |
|---|---|
| source .venv/bin/activate | Python 가상환경 활성화 |
| fastapi dev app/main.py | FastAPI 개발 서버 실행 |
| Ctrl + C | 실행 중인 서버 종료 |
| deactivate | Python 가상환경 비활성화 |

서버 종료와 가상환경 비활성화는 서로 다른 작업이다.
API 개발을 계속할 경우 가상환경은 유지해도 된다.

### Step 5. API 코드 작성

`app/apis/practice_apis.py`에서 API를 구현하였다.

#### 공통 Router 설정

```python
from fastapi import APIRouter, HTTPException

router = APIRouter(
    prefix="/practice_api",
    tags=["Practice API"]
)
```

- APIRouter: 관련 API를 하나의 그룹으로 관리
- HTTPException: HTTP 오류 응답 처리
- prefix: API의 공통 URL 경로 지정
- tags: Swagger UI에서 API 그룹 지정

#### API ① 전체 회원 목록 조회 (GET)

- user_list에 저장된 전체 회원 정보 반환
- response_model을 활용하여 password 제외

#### API ② 개별 회원 상세 조회 (GET) — 담당 기능

```python
@router.get("/users/{user_id}", response_model=UserResponse)
def get_user(user_id: int):

    for user in user_list:
        if user["id"] == user_id:
            return user

    raise HTTPException(
        status_code=404,
        detail="해당 회원을 찾을 수 없습니다."
    )
```

- Path Parameter로 회원 ID 입력
- for문을 활용하여 회원 목록 탐색
- ID가 일치하는 회원 정보 반환
- 존재하지 않는 회원은 404 Not Found 반환

#### API ③ 신규 회원 추가 (POST)

- Request Body로 신규 회원 정보 입력
- Pydantic과 정규표현식을 활용한 입력값 검증
- 이메일 중복 검사
- 회원 ID 자동 증가
- user_list.append()를 활용하여 회원 추가
- 정상 생성 시 201 Created 반환

#### API ④ 회원 정보 수정 (PATCH)

- Path Parameter로 수정할 회원 지정
- Request Body로 age, email, password 입력
- 입력된 항목만 수정
- user.update()를 활용하여 기존 정보 변경
- 수정할 항목이 없으면 400 Bad Request 반환

#### API ⑤ 개별 회원 삭제 (DELETE) — 담당 기능

```python
@router.delete("/users/{user_id}")
def delete_user(user_id: int):

    for user in user_list:
        if user["id"] == user_id:
            user_list.remove(user)

            return {
                "message": "회원이 삭제되었습니다.",
                "user_id": user_id
            }

    raise HTTPException(
        status_code=404,
        detail="해당 회원을 찾을 수 없습니다."
    )
```

- Path Parameter로 삭제할 회원 지정
- for문으로 해당 회원 검색
- user_list.remove()를 활용하여 회원 삭제
- 존재하지 않는 회원은 404 Not Found 반환

### Step 6. main.py에 Router 등록

practice_apis.py에서 작성한 API를 실제 FastAPI
애플리케이션에서 사용할 수 있도록 등록하였다.

```python
from app.apis import practice_apis

app = FastAPI()

app.include_router(practice_apis.router)
```

기존 app = FastAPI()를 유지하고,
include_router()는 catch-all 경로보다 앞에 등록한다.

#### practice_apis.py와 main.py의 관계

| 파일 | 역할 |
|---|---|
| practice_apis.py | API 기능, 회원 데이터, 검증 로직 정의 |
| main.py | FastAPI 애플리케이션 생성, Router 등록 및 전체 설정 |

**파일을 분리하는 이유**

- API 기능과 애플리케이션 설정 분리
- 코드 가독성 및 유지보수성 향상
- 기능별 모듈 관리
- 팀원 간 역할 분담 및 협업
- 프로젝트 확장 시 새로운 Router 추가 용이

전체 동작 구조:

    Client (Swagger UI)
            ↓
         main.py
            ↓
    practice_apis.py
            ↓
         user_list
            ↓
       HTTP Response

### Step 7. 서버 실행 및 Swagger UI 확인

```bash
fastapi dev app/main.py
```

Swagger UI에서 담당 API가 정상적으로 등록되었는지
확인하였다.

### Step 8. 작업 내용 Commit 및 Push

```bash
git status
git add app/apis/practice_apis.py app/main.py
git commit -m "feat: 회원 상세 조회 및 삭제 API 구현"
git push -u origin feat/user-detail-delete
```

---

## 4. 원격 저장소(GitHub)에서의 작업 과정

### Step 1. Pull Request 생성

- Base branch: main
- Compare branch: 각자의 feature 브랜치
- PR 제목 및 구현 내용 작성
- 팀원을 Reviewer로 지정

### Step 2. Code Review

팀원들의 PR에서 Files changed를 확인하고
변경사항을 검토하였다.

| 리뷰 유형 | 의미 |
|---|---|
| Comment | 일반적인 의견 작성 |
| Approve | 변경사항 승인 |
| Request changes | 수정 요청 |

PR 작성자는 자신의 PR을 승인할 수 없으므로
다른 팀원의 리뷰를 받는다.

### Step 3. Merge Conflict 발생

여러 팀원이 동일한 practice_apis.py 파일의
동일하거나 인접한 코드 영역을 수정하면서
Merge Conflict가 발생하였다.

충돌 표시의 의미:

```text
<<<<<<< feature-branch
기능 브랜치의 코드
=======
main 브랜치의 코드
>>>>>>> main
```

### Step 4. Merge Conflict 해결

1. Resolve conflicts 선택
2. 양쪽 브랜치의 코드 비교
3. 필요한 코드 유지 및 중복 제거
4. 충돌 표시 제거
5. Mark as resolved
6. Commit merge

Commit merge는 충돌을 해결한 내용을
feature 브랜치에 반영하는 작업이며,
아직 main에 최종 병합한 것은 아니다.

### Step 5. Merge Pull Request

1. 충돌 해결 및 코드 리뷰 확인
2. Merge pull request 선택
3. Confirm merge
4. main 브랜치에 통합 코드 반영 확인

### Step 6. 로컬 저장소 최종 동기화

```bash
git switch main
git pull origin main
fastapi dev app/main.py
```

Swagger UI에서 5개 API가 모두 정상적으로
등록되었음을 확인하였다.

### Step 7. 남은 Pull Request 정리

전체 통합 코드가 main에 반영되었으나,
아직 병합되지 않은 PR 2개가 남아 있었다.

- feat/user-update
- feat/user-detail-delete

남은 PR의 변경사항을 리뷰하고,
이미 main에 해당 기능이 반영되어 있음을 확인하였다.

중복 병합 및 추가적인 Merge Conflict를 방지하기 위해
별도의 Merge 없이 Close pull request로 종료하였다.

종료 사유를 PR에 기록하는 것이 권장된다.

**Merge와 Close의 차이**

| 구분 | Merge PR | Close PR |
|---|---|---|
| main에 코드 반영 | O | X |
| PR 종료 | O | O |
| 기존 PR 및 리뷰 기록 유지 | O | O |

PR을 Close하더라도 기존 PR 및 리뷰 기록은 유지된다.

---

## 5. 실수 및 문제 해결 회고

### 5.1. 원래 진행해야 하는 방법

각 팀원이 개발한 기능을 개별 PR을 통해
순차적으로 main에 병합해야 한다.

1. 기능별 브랜치에서 독립적으로 개발
2. PR 생성 및 코드 리뷰
3. 첫 번째 PR을 main에 Merge
4. 나머지 기능 브랜치에 최신 main 반영
5. Merge Conflict 발생 시 해당 PR 범위 내에서 해결
6. 기능 테스트 및 코드 리뷰
7. 해당 PR을 main에 Merge
8. 모든 기능에 대해 반복

### 5.2. 실제 발생한 실수

신규 회원 추가 API(feat/create-user)의 PR에서
Merge Conflict를 해결하는 과정 중,
해당 PR의 기능만 통합하지 않고 5개 API가 모두
포함된 전체 통합 코드로 교체하였다.

**문제점**

- 하나의 PR에 다른 팀원의 기능까지 포함됨
- PR의 원래 작업 범위(Scope)를 벗어남
- 다른 팀원의 PR과 변경사항이 중복됨
- 기능별 변경 이력 및 기여도 추적이 어려워짐

### 5.3. 실수 해결 방법

이미 전체 API 코드가 포함된 PR을 활용하여
main 브랜치에 최종 병합하였다.

이후 다음 작업을 수행하였다.

1. GitHub main 브랜치에서 통합 코드 확인
2. git pull origin main으로 로컬 저장소 동기화
3. FastAPI 서버 실행
4. Swagger UI에서 전체 5개 API 등록 확인
5. 전체 회원 조회 API의 HTTP 200 응답 확인
6. 남아 있는 PR 2개의 변경사항 리뷰
7. 해당 기능이 이미 main에 반영되었음을 확인
8. 중복 병합 방지를 위해 남은 PR 2개 Close

결과적으로 전체 API 코드를 유지하면서
남아 있던 Pull Request를 모두 정리하였다.

다만 각 기능의 원본 커밋이 모두 개별적으로
main에 병합된 것은 아니다.

### 5.4. 동일한 실수를 방지하기 위한 방법

- 하나의 PR에는 하나의 기능 또는 목적만 포함한다.
- PR 병합 전 Files changed를 반드시 확인한다.
- 다른 PR이 병합되면 최신 main을 기능 브랜치에 반영한다.
- 충돌 해결 시 해당 PR의 작업 범위를 유지한다.
- 공통 Router, 데이터, 스키마는 개발 전에 합의한다.
- 팀원들이 동일한 코드 영역을 수정하지 않도록 한다.
- Merge 전후에 API 기능 테스트를 진행한다.

**기능 브랜치에 최신 main을 반영하는 방법**

```bash
git switch main
git pull origin main
git switch feat/user-detail-delete
git merge main
```

충돌이 발생하면 해당 기능에 필요한 변경사항을
유지하면서 해결한 후 commit 및 push한다.

---

## 6. 최종 작업 결과

- [x] 공통 API 파일 생성 및 공유
- [x] 기능별 브랜치 생성
- [x] Python 가상환경 및 의존성 구성
- [x] FastAPI 개발 서버 실행
- [x] 개별 회원 조회 및 삭제 API 구현
- [x] main.py에 Router 등록
- [x] Pull Request 생성 및 코드 리뷰
- [x] Merge Conflict 해결
- [x] main 브랜치에 전체 통합 코드 반영
- [x] 로컬 main 브랜치 동기화
- [x] Swagger UI에서 5개 API 등록 확인
- [x] 전체 회원 조회 HTTP 200 확인
- [x] 남은 PR 2개 리뷰
- [x] 남은 PR 2개 Close
- [x] Pull Request 정리 완료
- [ ] 전체 API 기능 및 예외 처리 최종 테스트

---

## 7. 오늘의 학습 및 느낀 점

이번 과제를 통해 단순한 API 구현뿐만 아니라
여러 개발자가 하나의 프로젝트에서 협업하는
전체적인 개발 과정을 경험하였다.

특히 다음과 같은 내용을 실습하였다.

- GitHub Flow
- 기능별 브랜치 관리
- Python 가상환경 및 의존성 관리
- FastAPI 및 REST API 구현
- Router를 활용한 모듈화
- Pull Request 및 Code Review
- Merge Conflict 해결
- 코드 통합 및 로컬 환경 동기화
- 중복된 Pull Request 정리

이번 실습을 통해 코드가 정상적으로 실행되는 것만큼이나
변경 이력과 작업 범위를 명확하게 관리하는 것이
팀 협업에서 중요하다는 점을 배웠다.

또한 모든 PR을 반드시 Merge해야 하는 것은 아니며,
이미 반영된 기능의 PR은 리뷰 후 Close하여
중복 병합을 방지할 수 있다는 점을 학습하였다.

향후 팀 프로젝트에서는 기능별 PR의 범위를 유지하고,
충돌 해결 과정에서 다른 기능의 코드가 불필요하게
포함되지 않도록 주의할 예정이다.
