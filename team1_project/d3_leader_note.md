# Day 3. FastAPI 프로젝트 구조 이해 및 GitHub 팀 협업

- 날짜: 2026.12.02
- 학습 주제: FastAPI 프로젝트 구조, 계층형 아키텍처, API 구현 및 실행 흐름, GitHub Flow
- 팀 (팀명): 1조 (일조라도안보이면)
- 역할: 팀장 / API 구현 흐름 학습 및 문서 통합
- 팀원: 권지수님, 김지혜님, 전신애님
- 프로젝트: FastAPI 프로젝트 템플릿의 구조를 이해하고 학습 내용을 문서화하여 PR을 통해 main 브랜치에 병합하기

---

## 1. 주요 학습 개념

### 1.1. 계층형 아키텍처 (Layered Architecture)

프로젝트를 각 구성 요소의 역할과 책임에 따라
여러 계층으로 분리하여 관리하는 설계 방식이다.

| 디렉터리 | 주요 역할 |
|---|---|
| app/core/ | 공통 환경 설정 및 DB 연결 관리 |
| app/models/ | SQLAlchemy를 활용한 DB 테이블 구조 정의 |
| app/repositories/ | 데이터베이스 접근 및 CRUD 처리 |
| app/schemas/ | Pydantic을 활용한 요청 및 응답 데이터 구조 정의 |
| app/services/ | 비즈니스 로직 및 업무 규칙 구현 |
| app/apis/ | API Endpoint 및 요청·응답 처리 |

**계층을 분리하는 이유**

- 각 구성 요소의 역할과 책임 명확화
- 코드 가독성 및 유지보수성 향상
- 기능별 독립적인 개발 및 테스트
- 팀원 간 역할 분담 및 협업 용이
- 프로젝트 확장 시 기존 코드에 미치는 영향 최소화

### 1.2. API 구현 흐름 vs. API 실행 흐름

| 구분 | API 구현 흐름 | API 실행 흐름 |
|---|---|---|
| 영문 | Implementation Flow | Request Lifecycle |
| 주체 | Developer | Client의 요청으로 시작 |
| 시점 | 개발 단계 | 서비스 운영 단계 |
| 목적 | API 설계 및 구축 | 요청 처리 및 결과 반환 |
| 주요 활동 | 구조 설계, 코드 작성, 테스트 | Routing, Validation, 데이터 처리, Response |

API 구현 흐름은 서비스를 제공하기 위한 시스템을
만드는 과정이며, API 실행 흐름은 이미 구축된
시스템에서 실제 요청을 처리하는 과정이다.

---

## 2. 과제 3번: 프로젝트 템플릿 뜯어보기

### 2.1. 과제 목적

- FastAPI 프로젝트의 전체 디렉터리 구조 이해
- 각 디렉터리 및 주요 파일의 역할 파악
- 데이터베이스 연결 및 관리 방식 이해
- SQLAlchemy와 Alembic의 역할 이해
- API 구현 흐름 및 구성 요소 간 관계 파악
- GitHub Flow를 활용한 팀 학습 및 문서 관리

### 2.2. 과제 요구사항 및 역할 분담

| 번호 | 학습 영역 | 담당자 |
|---|---|---|
| 1 | 각 디렉터리의 역할 및 작성할 파일의 내용 | 팀원 1 |
| 2 | 주요 설정 파일의 역할 | 팀원 1 |
| 3 | 데이터베이스 연결 설정 | 팀원 2 |
| 4 | SQLAlchemy 모델 작성 및 Alembic Migration | 팀원 3 |
| 5 | API 구현 흐름 | 본인 |

**본인 담당 업무**

- API 구현 흐름 학습 및 정리
- API 구현 흐름과 실행 흐름의 차이 설명
- Silent Restaurant 학습 예시 작성
- Mermaid를 활용한 API 실행 흐름 시각화
- 팀장으로서 팀원별 학습 내용 통합 및 PR 관리

담당 브랜치: `docs/D3-revised`

최종 산출물: `docs/D3_프로젝트_뜯어보기.md`

### 2.3. 과제 완료 조건

- 작성된 Markdown 파일이 원격 저장소의 main 브랜치에서 확인 가능해야 함
- 작성된 파일은 반드시 PR 과정을 거쳐 main 브랜치에 병합해야 함

---

## 3. 개인 담당 영역 및 로컬 환경에서의 작업 과정

### Step 1. 프로젝트 구조 파악

제공된 FastAPI 프로젝트 템플릿의 디렉터리 구조를
확인하고 각 구성 요소 간의 관계를 학습하였다.

```text
app/
├── core/
│   ├── config.py
│   └── db/
│       ├── databases.py
│       └── models.py
├── models/
├── repositories/
├── schemas/
├── services/
├── apis/
└── main.py
```

### Step 2. API 구현 흐름 학습

API 기능을 구현하기 위해 필요한 구성 요소와
각 단계에서 수행해야 하는 작업을 정리하였다.

| 단계 | 구성 요소 | 주요 작업 |
|---|---|---|
| 1 | API Design | 기능, Endpoint, HTTP Method 설계 |
| 2 | Core | 환경 설정 및 DB 연결 준비 |
| 3 | Models | DB 테이블 구조 정의 |
| 4 | Alembic | DB 구조 생성 및 변경 사항 반영 |
| 5 | Schemas | 요청 및 응답 데이터 구조 정의 |
| 6 | Repositories | DB 접근 및 CRUD 로직 구현 |
| 7 | Services | 비즈니스 로직 구현 |
| 8 | APIs | Endpoint 및 요청·응답 처리 구현 |
| 9 | main.py | 애플리케이션 생성 및 Router 등록 |
| 10 | Testing | Swagger UI 등을 활용한 API 테스트 |

위 순서는 계층형 아키텍처를 이해하기 위한
구현 순서의 예시이며, 실제 개발 순서는 달라질 수 있다.

### Step 3. The Silent Restaurant 예시 작성

API 구현 및 실행 흐름을 직관적으로 이해하기 위해
'침묵의 레스토랑'이라는 비유를 활용하였다.

손님, 종업원, 요리사, 창고 관리자 모두 말을 하지 않으며,
사전에 정의된 양식과 업무 규칙에 따라 소통하는 음식점이다.

| 구성 요소 | 레스토랑 비유 |
|---|---|
| Client | 손님 |
| API Documentation | 메뉴판 및 서비스 이용 안내서 |
| Core | 전기, 수도 등 공통 기반 시설 |
| Models | 재고 및 주문 기록 구조 |
| Alembic | 창고 구조 변경 및 변경 이력 관리 |
| Schemas | 주문서 및 결과 안내서 양식 |
| Repositories | 창고 관리자 |
| Services | 요리사 및 조리 규칙 |
| APIs | 종업원 및 주문 접수 창구 |
| Database | 식재료 창고 |
| main.py | 레스토랑 운영 체계 및 접수 창구 등록 |
| Testing | 정식 개업 전 시범 운영 |

**API 구현 흐름**

성공적으로 운영 중인 레스토랑의 사장이 새로운 분점을
개업하기 위해 시설, 주문서, 조리법, 업무 매뉴얼 및
운영 규칙을 설계하고 구축하는 과정에 비유하였다.

**API 실행 흐름**

개업 이후 손님이 주문서를 제출하고,
각 담당자가 사전에 정의된 규칙에 따라 주문을
처리하여 결과를 제공하는 과정에 비유하였다.

```mermaid
flowchart TD
    A["Client (손님)"] --> B["Routing"]
    B --> C{"Request Validation (주문서 검증)"}
    C -->|실패| E["422 오류 응답"]
    C -->|성공| D["API Handler (종업원)"]
    D --> F["Service (요리사)"]
    F <-->|데이터 처리| G["Repository (창고 관리자)"]
    G <-->|조회 및 저장| H["Database (창고)"]
    F --> I["API Response"]
    I --> A
    E --> A
```

### Step 4. 팀원별 학습 내용 통합

각 팀원이 학습한 내용을 공유하고
하나의 Markdown 파일로 통합하였다.

```text
docs/D3_프로젝트_뜯어보기.md
```

문서에는 다음 내용을 포함하였다.

- 각 디렉터리 및 주요 파일의 역할
- 데이터베이스 연결 설정
- SQLAlchemy 및 Alembic 활용 방법
- API 구현 흐름
- Silent Restaurant 이해 예시
- Mermaid를 활용한 API 실행 흐름도

### Step 5. 최초 문서 Commit 및 Push

최초 작성한 Markdown 파일을 main 브랜치에서
직접 commit하고 원격 저장소에 push하였다.

```bash
git status
git add docs/D3_프로젝트_뜯어보기.md
git commit -m "Created docs/D3_프로젝트_뜯어보기.md"
git push origin main
```

문서는 정상적으로 원격 저장소에 반영되었으나,
PR을 거치지 않고 main에 직접 push한 문제가 있었다.

### Step 6. 문서 수정용 브랜치 생성

Silent Restaurant 예시 및 흐름도를 추가하기 위해
별도의 작업 브랜치를 생성하였다.

```bash
git switch -c docs/D3-revised
```

현재 브랜치 및 변경 사항 확인:

```bash
git branch
git status
```

### Step 7. 수정 내용 Staging 및 Commit

```bash
git add docs/D3_프로젝트_뜯어보기.md
git commit -m "Updated with Silent Restaurant example"
```

### Step 8. 작업 브랜치 Push

처음에는 작업 브랜치에서 다음 명령어를 실행하였다.

```bash
git push origin main
```

그러나 main 브랜치를 push 대상으로 지정하였기 때문에
작업 브랜치의 수정 내용이 원격 저장소에 반영되지 않았다.

이후 올바른 작업 브랜치를 지정하여 push하였다.

```bash
git push -u origin docs/D3-revised
```

**-u 옵션의 역할**

- 로컬 브랜치와 원격 브랜치 간 추적 관계 설정
- 이후 동일한 브랜치에서 git push 또는 git pull 사용 가능

---

## 4. 원격 저장소(GitHub)에서의 작업 과정

### Step 1. Pull Request 생성

원격 저장소에 push한 작업 브랜치를 대상으로
Pull Request를 생성하였다.

| 항목 | 내용 |
|---|---|
| Base branch | main |
| Compare branch | docs/D3-revised |
| 변경 대상 | docs/D3_프로젝트_뜯어보기.md |
| 변경 내용 | Silent Restaurant 예시 및 API 실행 흐름도 추가 |

### Step 2. Review 및 Approve

팀원이 PR의 Files changed에서 변경 사항을 검토하고
Approve를 통해 수정 내용을 승인하였다.

| 리뷰 유형 | 의미 |
|---|---|
| Comment | 일반적인 의견 작성 |
| Approve | 변경 사항 승인 |
| Request changes | 수정 요청 |

PR 작성자는 자신의 PR을 직접 승인할 수 없으므로
다른 팀원의 리뷰 및 승인을 받아야 한다.

### Step 3. Merge Pull Request

팀원의 Approve 이후 다음 절차를 진행하였다.

1. PR 승인 상태 확인
2. Merge pull request 선택
3. Confirm merge
4. 원격 main 브랜치에 수정 내용 병합 완료

### Step 4. 로컬 저장소 최종 동기화

원격 main 브랜치에 병합된 내용을
로컬 환경에 반영하기 위한 명령어이다.

```bash
git switch main
git pull origin main
git status
```

※ 로컬 main 동기화 완료 여부는 별도 확인이 필요하다.

### GitHub 협업 전체 흐름

```mermaid
flowchart TD
    A["Local main"] --> B["작업 브랜치 생성"]
    B --> C["파일 작성 및 수정"]
    C --> D["Staging"]
    D --> E["Commit"]
    E --> F["작업 브랜치 Push"]
    F --> G["Pull Request"]
    G --> H["팀원 Review"]
    H --> I["Approve"]
    I --> J["Merge to main"]
    J --> K["Local main 동기화"]
```

---

## 5. 실수 및 문제 해결 회고

### 5.1. 원래 진행해야 하는 방법

GitHub Flow에 따라 최초 문서 작성부터
별도의 작업 브랜치에서 진행해야 한다.

1. 최신 main 브랜치 가져오기
2. 작업 브랜치 생성
3. 문서 작성 및 수정
4. Staging 및 Commit
5. 작업 브랜치 Push
6. Pull Request 생성
7. 팀원 Review 및 Approve
8. main 브랜치에 Merge
9. 로컬 main 브랜치 동기화

### 5.2. 실제 발생한 실수

**실수 ① 최초 문서를 main에 직접 Push**

작업 브랜치를 생성하기 전에 최초 Markdown 파일을
main 브랜치에서 직접 commit하고 push하였다.

**문제점**

- 최초 문서에 대한 PR 및 Review 과정 생략
- 팀원 승인 전 main 브랜치에 변경 사항 반영
- 과제에서 요구하는 PR 기반 병합 절차 미준수

**실수 ② Push 대상 브랜치 잘못 지정**

docs/D3-revised 브랜치에서 수정 내용을 commit한 후
다음 명령어를 실행하였다.

```bash
git push origin main
```

터미널 출력 결과:

```text
Everything up-to-date
```

현재 작업 브랜치와 push 대상 브랜치는
서로 다를 수 있다는 점을 인지하지 못하였다.

| 구분 | 브랜치 |
|---|---|
| 현재 작업 브랜치 | docs/D3-revised |
| 실제 Push 대상 | main |
| 올바른 Push 대상 | docs/D3-revised |

### 5.3. 실수 해결 방법

올바른 작업 브랜치를 지정하여 원격 저장소에 push하였다.

```bash
git push -u origin docs/D3-revised
```

이후 다음 작업을 수행하였다.

1. 원격 작업 브랜치 Push
2. Pull Request 생성
3. 팀원의 변경 사항 Review
4. 팀원의 Approve
5. Merge Pull Request
6. 원격 main 브랜치 병합 완료

수정된 최종 문서는 정상적인 PR 및 승인 절차를
거쳐 main 브랜치에 병합하였다.

다만 최초 문서를 main에 직접 push한 이력은
그대로 남아 있으며, 최초 문서 전체가 PR을 통해
병합된 것은 아니다.

### 5.4. 동일한 실수를 방지하기 위한 방법

- 작업 시작 전 최신 main 브랜치를 가져온다.
- 파일 작성 및 수정 전에 작업 브랜치를 생성한다.
- git branch 또는 git status로 현재 브랜치를 확인한다.
- Push 명령어 실행 전 대상 브랜치를 확인한다.
- main에 직접 push하지 않고 PR을 활용한다.
- 팀원의 Review 및 Approve 이후 Merge한다.
- Merge 완료 후 로컬 main을 동기화한다.

**올바른 작업 브랜치 생성 및 Push 방법**

```bash
git switch main
git pull origin main

# 새로운 작업 브랜치 생성
git switch -c docs/stage3

# 파일 작성 및 수정 후
git status
git add docs/D3_프로젝트_뜯어보기.md
git commit -m "docs: Add Stage 3 documentation"

# 작업 브랜치 Push
git push -u origin docs/stage3
```

이후 GitHub에서 PR 생성, Review, Approve 및
Merge 절차를 진행한다.

---

## 6. 최종 작업 결과

- [x] 프로젝트 템플릿 구조 파악
- [x] 팀원별 학습 영역 분담
- [x] 계층형 아키텍처 및 구성 요소별 역할 학습
- [x] API 구현 흐름 학습 및 정리
- [x] API 구현 흐름과 실행 흐름의 차이 이해
- [x] Silent Restaurant 예시 작성
- [x] Mermaid를 활용한 API 실행 흐름 시각화
- [x] 팀원별 학습 내용 공유 및 문서 통합
- [x] 문서 수정용 브랜치 생성
- [x] 수정 내용 Staging 및 Commit
- [x] 원격 작업 브랜치 Push
- [x] Pull Request 생성
- [x] 팀원 Review 및 Approve
- [x] 원격 main 브랜치 Merge
- [ ] 로컬 main 브랜치 최종 동기화 확인

---

## 7. 오늘의 학습 및 느낀 점

이번 과제를 통해 FastAPI 프로젝트가 단순히
API 함수를 작성하는 것이 아니라, 각 구성 요소의
역할과 책임을 분리하여 하나의 시스템을 구축하는
과정이라는 점을 이해하였다.

특히 다음과 같은 내용을 학습하였다.

- FastAPI 프로젝트 디렉터리 구조
- 계층형 아키텍처 (Layered Architecture)
- 관심사의 분리 (Separation of Concerns)
- API 구현 흐름 (Implementation Flow)
- API 실행 흐름 (Request Lifecycle)
- Models와 Schemas의 역할 차이
- Repositories와 Services의 역할 차이
- Markdown 및 Mermaid를 활용한 문서화
- GitHub Flow 및 브랜치 관리
- Pull Request, Review, Approve 및 Merge

Silent Restaurant이라는 비유를 직접 구상하면서
각 구성 요소의 역할뿐만 아니라 구성 요소들이
서로 어떻게 연결되는지 이해할 수 있었다.

또한 API 구현은 음식점에서 실제로 주문을 처리하는
행위가 아니라, 음식점이 일관된 서비스를 제공할 수
있도록 시설과 업무 규칙을 사전에 구축하는 과정이라는
점을 구분하여 이해하였다.

GitHub 협업 과정에서는 현재 작업 중인 브랜치와
Push 대상 브랜치가 반드시 동일하지 않다는 점을
직접 경험하였다.

향후 팀 프로젝트에서는 작업 시작 전 브랜치를
생성하고, 모든 변경 사항이 PR 및 팀원 승인 절차를
거쳐 main에 반영될 수 있도록 주의할 예정이다.

---

## 8. 참고 자료

- [강사님 FastAPI 학습 자료](https://ai.qu3vipon.com/ko/fastapi/01-overview/)
- [FastAPI 기본 구조 설계: 디렉터리 구성과 라우팅 전략](https://brotherdan.tistory.com/40)
- [Structuring a FastAPI Project: Best Practices](https://dev.to/mohammad222pr/structuring-a-fastapi-project-best-practices-53l6)
