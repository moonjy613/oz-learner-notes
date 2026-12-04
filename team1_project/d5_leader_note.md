# Day05 팀장 과제 일지 — MySQL 기반 회원 CRUD API

| 항목 | 기록 |
| --- | --- |
| 수행일 | 2026년 12월 4일 (KST) |
| 팀·역할 | AI 헬스케어 부트캠프 1조 · 팀장 Ji Yoon Moon |
| 시작점 | Day04의 User ORM·Alembic·Docker MySQL, 시작 `main` `47661fb` |
| 최종 상태 | 과제 종료(CLOSED) · 회원 API 5개 · PR #17~#28 모두 병합으로 보고됨 |
| 최종 코드 | `main` `c0626741b095932157ea7a89cca571cc1fd2080f` |
| 검증 | 병합 후 격리 자동화 25/25 PASS · 이전 실제 MySQL 50개 검증 항목 PASS · 최종 읽기 전용 대조 완료 |
| 산출물 | 공식 통합 API 명세서 v1.0 Final · 별도 보관용 팀장 일지 |

## 1. 과제 목표와 출발점

오전에는 SQLAlchemy를 이용한 게시물 조회와 세션 관리 개념을 학습했다. 팀 과제에서는 Day04의 DB 모델과 마이그레이션을 재사용하여 회원 생성, 목록·상세 조회, 부분 수정, 탈퇴를 하나의 API로 제공했다. 목록 검색과 부서 필터, 비밀번호 해싱, 중복 식별자 처리, 탈퇴 이후의 동작까지 HTTP 계약으로 정의하고 검증했다.

기존 `/practice_api`는 동기 함수와 메모리 목록을 사용하는 실습 API였다. 신규 `/api/v1/users`는 비동기 세션과 MySQL에 연결하고 DB가 ID를 생성한다. 기존 Practice 경로의 대표 정상·오류 동작을 회귀 검증했다. 기존 ORM, Alembic 마이그레이션 및 Practice API 소스는 최종 변경 범위에 포함되지 않았다.

팀 작업의 완료 기준은 개별 기능 구현, 기존 기능 보존, 팀원 커밋 추적, 격리 자동화와 실제 DB 검증, 통합 명세 확정, 최종 병합 후 확인이었다. 가이드 초안에는 계층별 분담안도 있었지만 실제 분담은 API 기능 단위로 진행됐다.

## 2. 작업 경과와 Git·PR 이력

### 환경 준비와 분담

- 출발점 `47661fb`에 맞춰 `day05`를 통합 브랜치로 사용했다. #17에서 공통 모듈과 개발 구조를 준비하고 각 기능을 개인 브랜치에서 개발했다.
- 기존 로컬 환경은 Docker MySQL 8.0.46, `localhost:3306/ai_health`, Alembic `2e8404b01b74`였다. 셸 기본 Python은 3.12.10이었고 프로젝트의 `.venv`는 3.14.6으로 프로젝트 요구사항 `>=3.13`을 충족했다. uv는 0.13.10이었다.
- 가이드의 사전 점검 버전은 FastAPI 0.135.3, Pydantic 2.12.5, SQLAlchemy 2.0.49, Alembic 1.18.4, asyncmy 0.2.11이었다. DB 설정은 로컬 `.env`를 사용했다.

| 담당 | 실제 기여 | 최종 main에 보존된 원본 커밋 |
| --- | --- | --- |
| `wltnkwon` | 회원 생성, 중복·해싱 흐름과 생성 명세 | `b57eb02` |
| 신애 (`yeon080`) | 회원 목록·상세, 검색·필터 구현 및 명세 | `654a40d`, `20519e4` |
| 지혜 (`officialkimmy92`) | 회원 탈퇴와 Soft Delete | `637b596`, `dc359eb` |
| Ji Yoon Moon | 회원 수정, 팀 통합 결정 및 최종 병합 | `df2b309` |

### PR별 변경과 병합점

번호는 PR 식별자 순서다. 진행 중에는 #24로 쓰기 API를 갖춘 뒤 #25 공통 오류 처리, #26 GET 통합, #27 정책·명세 확정, #28 최종 병합 순으로 기준점을 이동했다.

| PR | 변경 또는 역할 | 확인된 병합점 |
| --- | --- | --- |
| [#17](https://github.com/moonjy613/Oz_codingSchool/pull/17) | Day05 DB 기반 API 개발 구조 | `832e2eb` |
| [#18](https://github.com/moonjy613/Oz_codingSchool/pull/18) | 목록·상세 명세 작업 | `0fcc96d` |
| [#19](https://github.com/moonjy613/Oz_codingSchool/pull/19) | PATCH 스키마·Repository·Service·라우트 | `0a4d09c` |
| [#20](https://github.com/moonjy613/Oz_codingSchool/pull/20) | DELETE 구현, Soft Delete 전환 | `c248a8b` |
| [#21](https://github.com/moonjy613/Oz_codingSchool/pull/21) | 회원 생성 선행 작업과 명세 | `8b91d70` |
| [#22](https://github.com/moonjy613/Oz_codingSchool/pull/22) | 회원 목록 명세 | `8e0f8d0` |
| [#23](https://github.com/moonjy613/Oz_codingSchool/pull/23) | 목록·상세 원본 구현. #26을 통해 포함 | `ee3f6e6` |
| [#24](https://github.com/moonjy613/Oz_codingSchool/pull/24) | 생성 API 통합 | `423b11e` |
| [#25](https://github.com/moonjy613/Oz_codingSchool/pull/25) | `d5-common-integration`의 공통 422·500과 격리 테스트 | `75be93c` |
| [#26](https://github.com/moonjy613/Oz_codingSchool/pull/26) | `d5-user-get-integration`의 충돌 해결·GET 통합 | `a98173f` |
| [#27](https://github.com/moonjy613/Oz_codingSchool/pull/27) | `d5-final-validation`의 정책 수정·테스트·공식 명세 | `f958bf4` |
| [#28](https://github.com/moonjy613/Oz_codingSchool/pull/28) | `day05` → `main` 최종 병합 | `c062674` |

### GET 충돌과 인수 결정

PR #23은 리뷰 당시 `CONFLICTING / DIRTY`, `CHANGES_REQUESTED`였다. 원격 `day05`의 실제 HEAD `75be93c`, PR 헤드 `20519e4`, 공통 조상 `0a4d09c`를 기준으로 임시 저장소에서 `git merge-tree`로 재현했다. 공통 코드에서 갈라진 뒤 양쪽이 같은 import 영역과 파일 끝에 기능을 추가했다.

| 충돌 파일 | 해결 |
| --- | --- |
| `app/apis/users.py` | 단일 회원 라우터에 POST·PATCH·DELETE를 유지하고 GET 2개와 `Query`·`Department` import를 결합했다. 상세 404 문구를 한국어로 맞췄다. |
| `app/services/users.py` | 기존 쓰기 함수와 트랜잭션을 유지하고 목록 조건 전달과 상세 활성 여부 판단을 추가했다. |
| `app/repositories/users.py` | 쓰기용 조회·저장 함수와 검색·필터 쿼리를 합쳤다. `get_user_by_id` 정의를 하나로 유지하고 활성 여부 판단은 호출하는 Service에 맡겼다. |

팀장은 별도 브랜치에서 기존 구현을 인수해 통합하기로 결정했다. 병합 커밋 `ee3f6e6`에 `75be93c`와 `20519e4`를 부모로 남겼다. 기존 함수 13개를 Python AST로 대조했고, 단일 라우터와 OpenAPI 5개 작업, MySQL GET 15개 항목 및 쓰기 회귀 12개 항목을 확인했다. #26 병합 2초 뒤 GitHub에 #23도 MERGED로 기록됐다. Codex는 원본 헤드가 #26을 통해 포함된 결과로 해석했다.

### 최종 병합

#27 병합 후 `app/apis/users.py`의 후행 공백 한 곳을 제거했다. Python AST 동일성과 전체 `git diff --check`를 확인한 뒤 `58424f3`을 푸시했다. #28 생성 직전 `day05`는 `main`보다 40커밋 앞서 있었고 뒤처진 커밋은 없었다. 팀장이 GitHub의 **Create a merge commit**으로 22:07:25 KST에 병합했다. 최종 커밋의 부모는 이전 `main` `47661fbfc8426fd28b06e624703cb6b27354c8f4`와 `day05` `58424f311c0d204efa132d2232cd1d927f06fedb`다.

Codex는 `git switch main`, `git pull --ff-only origin main`으로 로컬을 동기화했다. 당시 로컬·추적 참조·실제 원격 `main`이 일치했고 최종 `day05`와 파일 내용도 같았다. 시작점 대비 **41커밋, 21파일, 2,772줄 추가·2줄 삭제**로 집계됐다. 41에는 최종 merge commit이 포함된다. `.env`와 미추적 `.DS_Store` 두 개는 변경분에 포함되지 않았다.

## 3. API 구조와 책임

```mermaid
flowchart LR
    C[클라이언트] --> A[FastAPI Router]
    A --- P[Pydantic 스키마]
    A --> S[Service]
    S --> R[Repository]
    R --> O[SQLAlchemy AsyncSession과 User ORM]
    O --> D[(MySQL users)]
    M[Alembic 리비전] --> D
```

| 구성 | 책임 |
| --- | --- |
| `app/main.py`, `app/apis/users.py` | 회원 라우터를 프런트엔드 GET catch-all 앞에 등록하고, 상태 코드·세션 주입·업무 오류의 HTTP 변환을 담당한다. |
| `app/schemas/users.py` | POST/PATCH의 입력 검증과 공개 응답 직렬화를 정의한다. |
| `app/services/users.py` | 활성 상태, 중복, 해싱, 쓰기 commit·rollback 등 업무 규칙을 처리한다. |
| `app/repositories/users.py` | SQLAlchemy로 검색·조회·추가·수정·비활성화한다. 목록에서 활성 조건을 적용하며 공통 ID 조회는 행 상태와 관계없이 수행한다. |
| `app/models/users.py`, `app/core/db/databases.py` | 기존 User ORM과 `async_get_db`를 재사용한다. 요청 단위 `AsyncSession`을 전달하고 컨텍스트 종료 시 세션을 닫는다. |
| `app/core/security.py`, `app/core/exception_handlers.py`, `app/core/exceptions.py` | 비밀번호 해싱, 공통 오류 응답, 업무 예외를 맡는다. |

| 메서드·경로 | 정상 계약 | 대표 실패 |
| --- | --- | --- |
| `POST /api/v1/users` | `201`, 신규 회원. Service가 `PENDING`을 부여하고 활성 기본값 적용 | 중복 `409`, 입력 `422` |
| `GET /api/v1/users` | `200`, 활성 목록. 결과가 없으면 `[]` | 잘못된 필터 `422` |
| `GET /api/v1/users/{user_id}` | `200`, 활성 회원 한 명 | 미존재·비활성 `404`, 잘못된 ID `422` |
| `PATCH /api/v1/users/{user_id}` | `200`, 전달된 허용 필드만 반영한 회원 | 미존재·비활성 `404`, 중복 `409`, 입력 `422` |
| `DELETE /api/v1/users/{user_id}` | `204`, 본문 0바이트, DB 행 유지 | 미존재·재삭제 `404`, 잘못된 ID `422` |

POST 필수 필드는 `email`, `name`, `password`, `phone_number`, `gender`, `department`다. PATCH는 이 중 부서를 제외한 다섯 필드를 허용한다. 빈 객체와 명시적 `null`은 `422`다. `gender`는 `M/F`, 부서는 `MEDICAL/DEV/RESEARCH`다. 목록의 `keyword`는 이름 또는 이메일 부분 일치이며, 부서를 함께 주면 `활성 AND (이름 OR 이메일) AND 부서`로 결합한다. 응답은 `id`, `email`, `name`, `phone_number`, `gender`, `department`, `role`, `is_active`, `created_at`, `updated_at`을 반환한다. 비밀번호는 요청 전용이고 해시는 DB 전용이다.

## 4. 확정 정책과 해결한 문제

| 확정 정책 | 발견·결정과 검증 |
| --- | --- |
| 1. 비밀번호 검증 통일 | 초기 PATCH는 길이만 검사해 공백만 있는 값을 허용했다. POST·PATCH 모두 8~128자 및 공백만 입력 금지를 적용했다. 저장·변경 시 Argon2id로 해싱한다. |
| 2. 전화번호 검증 통일 | 초기 PATCH는 길이만 검사했다. 기존 POST 규칙인 최대 20자 및 `^[0-9-]+$`를 공유했다. |
| 3. 비활성 회원 차단 | 실제 검증에서 PATCH 수정이 가능했던 비활성 회원은 최종 PATCH에서 쓰기 전에 `404`로 차단한다. 상세도 `404`, 목록에서는 제외한다. |
| 4. Soft Delete 및 식별자 유지 | 행은 보존하고 `is_active=false`로 변경한다. 재삭제는 `404`. 탈퇴 회원의 이메일·전화번호는 행과 UNIQUE 제약에 남으므로 각각 또는 둘 다 재사용하면 `409`다. |
| 5. 업무 오류 메시지 한국어 통일 | PATCH의 404·409도 기존 회원 API의 한국어 문구에 맞췄다. MySQL 중복 오류 1062의 PATCH 매핑은 `409`다. |

`Password`와 `PhoneNumber`를 Pydantic v2 `Annotated`로 한 번 정의했다. 길이·형식은 `Field`, 비밀번호 공백 검사는 `AfterValidator`가 맡는다. POST의 필수값 여부와 PATCH의 생략 여부는 각 모델이 정한다. PATCH의 `exclude_unset=True`는 생략된 필드의 기존 값을 보존한다. 이름만 수정한 테스트로 기존 전화번호와 해시가 그대로 남는 것을 확인했다. 레거시 값을 읽을 때는 저장값을 직렬화한다.

#25에서 공통 422 처리기는 각 오류에 `type`, `loc`, `msg`만 반환하도록 바꿨다. 원본 요청 본문·입력값·검증 컨텍스트를 제거하고 임의의 추가 키 이름을 가린다. 500 ASGI 미들웨어는 응답 시작 전 미처리 HTTP 예외에 `{"detail":"서버 내부 오류가 발생했습니다."}`를 반환한다. 기존 업무 404·409는 FastAPI의 HTTP 예외 처리 경로를 유지한다. 격리 테스트는 안전한 오류 본문·로그, 응답 시작 후 중복 응답 방지, 취소 전파와 비HTTP scope 통과도 검증했다.

### 트러블슈팅 기록

| 관찰 | 확인과 조치 |
| --- | --- |
| GET 담당 환경에서 `ai_health.users` 미존재로 500 | #23의 보고에 남은 환경 증상이다. 팀장 환경에서는 대상 DB, `users` 존재, Alembic 리비전을 확인하고 통합 후보에서 실제 GET을 검증했다. 담당 환경의 세부 원인과 복구 여부는 기록으로 확정할 수 없다. |
| PR 메타데이터와 원격 기준점이 달랐음 | #23의 메타데이터 base SHA는 `c248a8b`였고, 실제 원격은 `75be93c`였다. 충돌 재현에는 원격에서 확인한 기준점을 사용했다. |
| 자동화가 통과해도 POST/PATCH 정책 차이가 남았음 | 실제 쓰기와 SELECT 대조에서 발견한 차이를 정책으로 확정하고 경계값 및 쓰기 미호출 테스트를 추가했다. |
| 시스템 Python 버전이 프로젝트 요구사항보다 낮음 | 프로젝트 `.venv`의 Python을 사용했다. `uv lock --check --offline`은 57개 패키지를 해석했고, 기존 환경의 `pwdlib[argon2]` 설치 및 메모리 Argon2id 해싱·검증을 확인했다. |
| 최종 diff에서 후행 공백 발견 | 별도 스타일 커밋으로 한 줄을 정리하고 AST·diff·테스트로 동작 보존을 확인했다. |

## 5. 검증 기록과 테스트 데이터

| 단계 | 확인한 범위 | 결과 |
| --- | --- | --- |
| 쓰기 통합 기준 `75be93c` | 실행 중 FastAPI + 실제 MySQL, POST·PATCH·DELETE | 33 PASS, 미등록 GET 2건 BLOCKED. 실행 `cf40b24998`, ID 3·4 생성 |
| GET 통합 후보 `ee3f6e6` | 격리 테스트, 실제 MySQL GET 및 쓰기 회귀 | 격리 15 PASS·GET 15 PASS·쓰기 회귀 12 PASS. 실행 `852fea1649`, ID 5 생성 후 Soft Delete |
| 최종 정책 후보 | 격리 테스트, 실제 MySQL에서 전 API와 정책 검증 | 격리 25 PASS·실제 MySQL 50 PASS·실제 장애 유도 1 NOT TESTED. 실행 `98234efc85`, ID 6·7 생성 |
| #28 병합 후 `main` | 로컬 자동화 재실행 및 서버·DB 읽기 전용 확인 | 25 PASS·0 FAIL. 실행 중 OpenAPI와 로컬 앱 일치, ID 3~7 SELECT·GET 일치 |

앞 단계의 33개와 27개는 다른 코드 기준점의 실험 기록이다. 최종 50개 항목의 세부 검증은 POST 정상 등록 및 초기 상태, Argon2id 해시 확인, 중복, 검색·필터 조합, 빈 결과, PATCH 생략·수정 시각·실패 전후 행 비교, DELETE의 행 보존·빈 본문·재삭제와 탈퇴 식별자 재사용 세 경우, Practice 회귀를 포함했다. ID 6은 Soft Delete 후 보존, ID 7은 활성 상태로 보존했다. 이전 ID 3~5는 최종 정책 검증에서 수정하지 않았다.

### 자동화 테스트 25개

- `tests/test_exception_handlers.py` 15개. 안전한 422·500, 404·409, 정상 CRUD 응답 계약, Practice·헬스체크, ASGI 동작을 확인했다.
- `tests/test_user_validation.py` 4개. 비밀번호·전화번호의 POST/PATCH 동등성, 생략·명시적 null·빈 객체를 확인했다.
- `tests/test_user_policies.py` 6개. 비활성·미존재에서 쓰기 미호출, 레거시 값 보존, 한국어 오류, 탈퇴 식별자 재사용, 1062 매핑, 응답 필드를 확인했다.

격리 테스트는 mock과 FastAPI dependency override를 사용하며 실제 DB 연결을 차단했다. 실제 MySQL 50은 일회성 스크립트가 센 개별 검증 항목이고, 자동화 25는 테스트 메서드 수다. 두 수치는 각자 제시하며 코드 커버리지는 산출하지 않았다. 실제 장애를 유도한 500은 미실시했고, 고정 500 JSON은 모의 DB 예외에서 검증했다.

### 병합 후 읽기 전용 결과

`/healthcheck`는 `200`과 `{"status":"ok"}`를 반환했다. 실제 MySQL은 `healthy`, `users` 존재, Alembic `current`와 `heads` 모두 `2e8404b01b74`였다. Practice 목록은 `200`, 잘못된 ID는 공통 형식 `422`였다. 이 단계에서 서버와 DB를 재시작하거나 쓰기 요청을 다시 보내지 않았다.

| 회원 ID | SELECT 상태 | 상세 GET | 목록 |
| --- | --- | --- | --- |
| 3 | 비활성 | 404 | 제외 |
| 4 | 활성 | 200 | 포함 |
| 5 | 비활성 | 404 | 제외 |
| 6 | 비활성 | 404 | 제외 |
| 7 | 활성 | 200 | 포함 |

## 6. 재현과 인수인계

### 당시 실행이 보고된 명령과 방법

보고에 남은 표기다. 명령 이름만 남은 경우 전체 옵션을 복원하지 않았다.

| 명령 또는 방법 | 당시 용도 |
| --- | --- |
| `git status`, `git rev-parse`, `git ls-remote`, `gh pr view 23` | 작업 트리, 로컬·실제 원격 기준과 PR 확인 |
| 임시 저장소의 `git merge-tree --write-tree --messages` | #23 충돌 위치 재현 |
| `git switch -c d5-user-get-integration day05` → `git fetch --no-tags origin refs/pull/23/head` → `git merge --no-ff --no-commit FETCH_HEAD` | 당시 작업 브랜치에서 PR 원본 커밋을 포함한 통합 |
| `git diff --check`, `git add`, `git commit`, `git merge-base --is-ancestor` | 변경·공백 검사, 충돌 해결 기록, 최종 조상 관계 확인 |
| `git switch -c d5-final-validation`, `git push origin day05` | 최종 정책 브랜치 생성, 이후 공백 정리 커밋의 통합 브랜치 푸시 |
| `git switch main`, `git pull --ff-only origin main` | #28 이후 로컬 동기화 |
| `uv lock --check --offline`, `.venv/bin/python -B -m unittest discover -s tests -v` | 의존성 잠금과 격리 테스트 검사 |
| `docker ps`, `alembic current`, `alembic heads`, `app.openapi()` | 컨테이너·리비전·라우트 계약 확인 |
| `.venv/bin/python -B -`에 전달한 Python 스크립트 | `httpx`로 실행 중 서버 호출, SQLAlchemy로 실제 MySQL SELECT, Argon2 검증. 정확한 스크립트 전체는 이 노트에 수록하지 않았다. |

### 실제 종료 기록과 보존 환경 재시작

종료 전 진행 중인 테스트나 FastAPI 활성 연결이 확인되지 않았고 MySQL 연결 두 개는 유휴 상태였다. FastAPI 프로세스 그룹에 `SIGINT`를 보내 정상 종료했고 8000번 포트의 리스너가 없음을 확인했다. `docker compose stop mysql`로 `team1-mysql-1`만 중지했고 종료 코드는 0이었다. `/var/lib/mysql`에 연결되는 `team1_mysql_volume`, DB·Alembic 상태, `.venv`, 팀 브랜치를 보존했다. 접근한 셸에는 활성 가상환경이 없었다.

다음 블록은 **종료 보고의 재시작 안내**다. 종료 이후 실제로 다시 실행한 결과를 나타내지 않는다. 기존 컨테이너와 `.venv`가 남아 있고 Docker Desktop이 실행 중인 환경을 전제로 한다.

```bash
cd ~/Documents/OzWeb/team1
source .venv/bin/activate
docker compose start mysql
docker compose ps mysql
```

MySQL이 `healthy`가 되면 진행한다. Day05 스냅샷의 `current`와 `heads` 기대값은 둘 다 `2e8404b01b74`다.

```bash
python -B -m alembic current
python -B -m alembic heads
uv run --no-sync fastapi dev app/main.py
```

[Swagger UI](http://127.0.0.1:8000/docs)를 열어 회원 작업 다섯 개를 본다. 별도 터미널에서 프로젝트 루트로 이동한 뒤 `.venv/bin/python -B -m unittest discover -s tests -v`를 실행하면 격리 자동화를 재현할 수 있다. 새 환경의 의존성 준비와 컨테이너 생성은 Day05 가이드의 `uv sync --locked`, `docker compose up -d mysql` 예시를 따르고 Git 리비전, DB 접속 대상과 마이그레이션 상태를 확인한다.

### 복습용 읽기 전용 예시

이 블록은 **복습용으로 구성한 명령 예시**다. 당시 사용한 HTTP·SQL 스크립트의 전사본과 실행 결과는 위 검증 기록을 참조한다.

```bash
git status --short --branch
git rev-parse HEAD
git show -s --format='%h %P %s' c062674
git diff --check 47661fb c062674
git diff --stat 47661fb c062674
git merge-base --is-ancestor 20519e4 c062674
curl -i http://127.0.0.1:8000/healthcheck
curl -i 'http://127.0.0.1:8000/api/v1/users?keyword=sample&department=DEV'
curl -i http://127.0.0.1:8000/api/v1/users/4
```

`git merge-base --is-ancestor`의 성공 종료 코드는 지정 커밋이 최종 커밋의 조상임을 뜻한다. 나머지 원본 커밋에도 같은 확인을 적용할 수 있다. 읽기 전용 DB 연결의 SQL 예시는 다음과 같다. ID 3~7의 당시 기록은 보존된 로컬 개발 DB에 해당하며 다른 DB에는 같은 ID가 없거나 의미가 다를 수 있다.

```sql
SELECT DATABASE();
SHOW TABLES LIKE 'users';
SELECT id, is_active, created_at, updated_at
FROM users
WHERE id BETWEEN 3 AND 7
ORDER BY id;
```

### 실제 쓰기 검증을 다시 설계할 때

아래는 **새 실행을 위한 체크 순서**다. 현재 저장소의 자동화 명령이 수행하는 범위는 격리 테스트까지다.

1. 격리된 개발 DB에서 대상 스키마, `users` 존재, Alembic 리비전, API 헬스체크와 OpenAPI를 확인한다.
2. Swagger에서 고유 이메일·전화번호를 가진 가상 회원 두 명을 생성한다. 예시 입력은 이름 `Day05 Sample`, 이메일 `day05-<고유값>@example.com`, 임시 테스트 비밀번호, 20자 이내의 숫자·하이픈 전화번호, `F`, `DEV`다. 반환 ID로 SELECT해 행과 초기 상태를 대조하고 전체 비밀번호·해시를 출력하지 않은 채 검증 결과만 남긴다.
3. 받은 ID로 상세 조회를 하고 이름·이메일 부분 검색, 부서 및 조합 필터, 빈 목록을 검사한다. 응답의 공개 필드를 확인한다.
4. PATCH로 이름만 바꿔 생략 필드가 유지되는지 확인한다. 별도로 비밀번호 교체를 확인한 뒤 공백 비밀번호·잘못된 전화번호·명시적 null·중복 요청을 보내고 응답과 DB 행의 전후 상태를 대조한다.
5. 한 회원을 DELETE하고 본문 0바이트, 행 보존, 비활성화, 상세·수정·재삭제 404, 목록 제외를 확인한다. 같은 이메일만·전화번호만·둘 다 재사용한 POST의 409와 신규 행 미생성을 대조한다. 실행 식별자와 최종 데이터 상태를 기록한다.

## 7. 산출물과 포트폴리오 근거

공식 통합 명세서는 v1.0 Final로 요청·응답, 오류 계약, 정책 5개, 테스트 및 제한사항, 담당자 이력을 정리했다. 두 Mermaid 블록과 상대 링크를 검토했고, 요청·응답 예제는 Pydantic과 OpenAPI 계약에 대조했다. 기존 개별 명세 5개는 당시 구현·시험 기록을 보존하면서 통합본을 안내한다. [최종 커밋 기준 공식 통합 명세서](https://github.com/moonjy613/Oz_codingSchool/blob/c0626741b095932157ea7a89cca571cc1fd2080f/docs/api_specs/d5_user_api_spec.md)

변경 파일 21개는 앱 8개, 명세 6개, 가이드 2개, 테스트 3개, 의존성 2개다. 명세는 통합본 외에 `docs/D5_user_list.md`, `docs/D5_user_detail.md`, `docs/api_specs/user_create.md`, `user_update.md`, `user_delete.md`를 보존했다. 가이드는 `docs/team_guide/D4_db_migration_prep.md`와 `D5_api_development_guide.md`, 의존성 파일은 `pyproject.toml`과 `uv.lock`이다. [Day05 전체 변경 비교](https://github.com/moonjy613/Oz_codingSchool/compare/47661fb...c062674)

| 포트폴리오에서 설명할 작업 | 활용할 증거 |
| --- | --- |
| 담당한 기능과 팀장 역할 | PATCH 원본 커밋 `df2b309` 및 #19, GET 인수 결정과 #26, 최종 통합 #28 |
| 기존 기여와 기능을 보존한 통합 | `ee3f6e6`의 두 부모, 팀원 원본 커밋의 조상 관계, #26의 GET·쓰기 회귀 결과 |
| 테스트 관찰을 정책으로 전환 | #27의 공통 타입과 비활성 PATCH 차단, 10개 추가 테스트, 실제 MySQL 검증 보고, 명세 v1.0 |
| 최종 기준점과 인수인계 | #28 병합 커밋, 병합 후 OpenAPI·로컬 자동화·읽기 전용 대조, 종료·재기동 기록 |

> AI 헬스케어 부트캠프 1조 팀장으로 FastAPI·MySQL 회원 관리 API의 수정 기능을 구현하고, 팀원 작업을 5개 API로 통합했다. GET 병합 충돌을 별도 브랜치에서 해결해 원본 커밋을 보존했고, 실제 DB 검증에서 발견한 POST/PATCH 규칙 차이를 공통 스키마로 정리했다. 최종 병합 후 로컬 격리 테스트 25개를 재실행하고 API와 DB 상태를 읽기 전용으로 대조했으며, 공식 통합 명세 v1.0과 개발 환경 인수인계 기록을 남겼다.

### 결과에 붙일 범위와 한계

- 교육용 로컬 개발 환경의 실습이다. 운영 배포, 운영 안정성 평가, 정식 GxP 시스템 밸리데이션은 범위 밖이다. PV의 변경관리·QC·추적성과 연결해 설명할 수 있다.
- GitHub CI 결과는 보고되지 않았다. 실제 장애를 일으킨 500 검증은 미실시이며, 500 계약의 근거는 모의 예외 테스트다.
- 실제 MySQL 50개 항목은 당시 일회성 실행 기록이다. 저장소에서 반복 실행 가능한 실제 DB 통합 테스트, 격리 DB의 데이터 수명 주기, CI 연동이 후속 과제로 남았다.
- 인증·인가, 페이지네이션·정렬 옵션, 계정 재활성화, 레거시 값 소급 정정은 범위 밖이다. 전화번호 제약은 팀이 합의한 형식 검증 범위에 한정된다.
- 수치와 환경 상태는 당시 보고와 로컬 Git·명세의 읽기 전용 대조에 근거한다. 일지 작성 시점에 테스트·DB·서버를 다시 실행하지 않았다. GitHub 원격 상태와 병합 시각은 당시 Codex 보고를 인용했다.

### 근거 기록

- [팀과제 사전 준비 확인](chatgpt-conversation://6b1239a1-4f54-83e8-833a-74fce6fedfb2) — 최종 판단, 병합 후 보고, 환경 종료와 재시작 안내.
- [통합 검증 및 CRUD 테스트](codex://threads/01a240e8-4c6e-7301-a887-89670f1e7b11) — 단계별 Codex 보고, GET 충돌 분석과 인수, 실제 DB·격리 검증 및 종료 기록.
- [최종 코드 스냅샷](https://github.com/moonjy613/Oz_codingSchool/tree/c0626741b095932157ea7a89cca571cc1fd2080f) · [Day05 개발 가이드](https://github.com/moonjy613/Oz_codingSchool/blob/c0626741b095932157ea7a89cca571cc1fd2080f/docs/team_guide/D5_api_development_guide.md).
