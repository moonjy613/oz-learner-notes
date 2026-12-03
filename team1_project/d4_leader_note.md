# Day 4. MySQL 데이터베이스 통합 및 Alembic Migration

- 날짜: 2026.12.03
- 학습 주제: MySQL, Docker Compose, SQLAlchemy ORM, Alembic, ERD, GitHub Flow
- 팀 (팀명): 1조 (일조라도안보이면)
- 역할: 팀장 / 모델 통합, 마이그레이션 적용 및 검증, 결과 문서 통합
- 프로젝트: `moonjy613/Oz_codingSchool` (첨부 터미널의 로컬 폴더명 `team1`)

이 문서는 Day 4 과제 일지와 실습 절차를 함께 정리하였다. **작업 기록**은 이전 대화, 첨부 화면, 이번에 제공된 상세 기록을 근거로 한다. **실습** 명령과 예상 출력은 재현용이다. 저장소 원문을 직접 열 수 없어 실제 컬럼·키 정의, 설정값, 파일별 변경 내용은 본문에서 확인 명령과 함께 표시하였다.

---

## 1. 주요 학습 개념

| 개념 | 의미 및 이번 과제에서의 역할 |
|---|---|
| RDBMS / MySQL | 관계형 데이터베이스 관리 시스템은 행과 열로 이루어진 테이블을 관리하고 SQL 및 제약 조건을 제공한다. 이번 과제에서는 MySQL을 사용하였다. |
| Docker / Image / Container / Volume | Docker는 컨테이너 실행 환경이다. 이미지는 MySQL 실행에 필요한 파일과 설정을 담고, 컨테이너는 이미지에서 시작한 실행 인스턴스이며, 볼륨은 컨테이너 수명과 별도로 데이터를 저장한다. |
| Docker Compose | YAML에서 서비스, 환경 변수, 포트, 저장소 연결을 선언하고 프로젝트 단위로 실행한다. |
| ORM / SQLAlchemy | Python 클래스와 관계형 테이블을 매핑한다. SQLAlchemy는 모델 선언, 연결, 쿼리 및 트랜잭션 처리를 지원한다. |
| Base / Metadata | 공용 Base는 선언적 모델의 기반이다. 모델 모듈을 불러오면 테이블 정의가 메타데이터에 등록되며 Alembic은 이 정의를 DB와 비교한다. |
| Engine / Session | Engine은 드라이버와 연결 풀을 통해 DB에 접속한다. Session은 ORM 객체 변경과 트랜잭션을 관리한다. |
| Primary Key / Foreign Key | PK는 행을 유일하게 식별한다. FK는 참조 대상이 존재하도록 강제한다. SQLAlchemy의 `relationship()`은 객체 탐색을 돕고 실제 FK는 스키마 제약으로 확인한다. |
| Alembic / Database Migration | 스키마 변경을 리비전 파일로 기록하고 대상 DB에 순서대로 적용한다. |
| Schema / ERD | 스키마는 DB에 적용된 구조다. DBeaver의 실제 DB ERD는 그 구조에서 테이블과 관계를 조회해 보여준다. |

```mermaid
flowchart LR
    C["Docker Compose"] --> M["MySQL 컨테이너"]
    M --> V["데이터 볼륨"]
    O["SQLAlchemy ORM 모델"] --> B["공용 Base.metadata"]
    O --> S["Session과 Engine"]
    S --> M
    B --> A["Alembic 스키마 비교"]
    M --> A
    A --> R["리비전 파일 검토"]
    R --> U["upgrade head"]
    U --> M
    M --> D["DBeaver ERD"]
```

## 2. 과제 목적 및 역할 분담

- 제공된 ERD를 기준으로 `users`, `patients`, `medical_records`, `xray_images`, `ai_analysis_results`를 구현한다.
- 팀원은 맡은 모델을 별도 브랜치에서 작성하고 `day04`에 PR을 올린다. 개인별 모델 배정과 브랜치명은 자료에서 확인되지 않았다.
- 팀장은 모델 및 DB 연결을 통합하고 초기 리비전을 작성하여 MySQL에 적용한다. 결과를 SQL, Alembic, DBeaver로 확인하고 보고서와 ERD를 정리한다.
- 작성한 모델과 마이그레이션 파일은 PR을 거쳐 `main` 또는 `develop`에 병합되어야 한다. Day 4의 최종 목적지는 `main`이었다.

---

## 3. GitHub 협업 환경 준비

### Step 1. 최신 코드와 작업 브랜치 준비

**목적 및 위치** — 저장소 루트에서 최신 `main`을 받고 `day04`를 준비한다. 이후 팀원별 모델 브랜치로 이동한다.

```bash
# 저장소가 아직 없는 경우
git clone https://github.com/moonjy613/Oz_codingSchool.git
cd Oz_codingSchool

git status --short
git switch main
git pull --ff-only origin main
git fetch origin
git branch -a
```

`status`로 작업 중인 파일을 확인하고, `pull --ff-only`로 불필요한 병합 커밋 없이 원격 변경만 반영한다. `origin/day04`가 있으면 로컬에 이미 있는지 확인한 뒤 아래 둘 중 하나로 전환한다.

```bash
# 로컬 day04가 있는 경우
git switch day04
git pull --ff-only origin day04

# 로컬 day04가 없고 원격에 있는 경우
git switch --track origin/day04
```

과제를 처음 시작하고 원격에도 없다면 팀장이 최신 `main`에서 한 번만 다음 명령을 실행한다.

```bash
git switch -c day04
git push -u origin day04
```

팀원별 작업 브랜치는 최신 `day04`에서 생성한다. 다음 이름은 실습 예시다.

```bash
git switch -c d4-model-example
git branch --show-current
```

**파일 및 확인** — 이 단계에서 파일 수정은 없다. 마지막 명령은 현재 작업 브랜치명을 표시한다. 브랜치 전환이나 pull이 로컬 변경으로 막히면 `git status`에서 대상 파일을 확인하고 작업 내용을 별도 커밋이나 stash로 보관한 뒤 재시도한다.

### Step 2. 모델 작성, PR 검토 및 병합

**목적 및 위치** — 팀원별 브랜치의 `app/models/`에서 담당 모델을 작성한다. 공용 Base, ERD의 PK/FK와 데이터 타입을 따르고 참조 대상 모델과 테이블명을 팀에서 맞춘다.

```bash
git status --short
git diff -- app/models
git add -- app/models/MODEL_FILE.py
git diff --cached --stat
git commit -m "feat: add day04 ORM model"
git push -u origin HEAD
```

`MODEL_FILE.py`를 실제 파일명으로 바꾼다. `git add`는 지정 파일만 스테이징하고 `--cached`는 다음 커밋에 포함될 변경을 보여준다. `push -u origin HEAD`는 현재 브랜치를 같은 이름으로 올리고 추적 관계를 설정한다.

**예상 결과 및 확인** — GitHub에서 PR의 base를 `day04`, compare를 팀원 작업 브랜치로 선택한다. **Files changed**에서 모델, 컬럼 타입, FK 및 무관한 변경 여부를 확인한다. 리뷰어가 **Approve**하고 필요한 검사가 통과하면 **Merge pull request → Confirm merge**를 진행한다. PR에 **Merged**가 표시되면 팀장은 다음과 같이 통합 코드를 내려받는다.

```bash
git switch day04
git pull --ff-only origin day04
git status --short
git log -5 --oneline
```

**오류 시** — PR에 무관한 커밋이 보이면 base/compare와 브랜치 시작점을 먼저 확인한다. 충돌이 있으면 작업 브랜치에 최신 `origin/day04`를 병합하고 충돌 파일을 수정해 다시 push한 뒤 리뷰를 갱신한다.

---

## 4. Docker 및 MySQL 환경 구축

### Step 3. Docker Desktop 설치 및 실행

**목적 및 위치** — Mac 터미널 또는 Windows PowerShell에서 MySQL 컨테이너의 실행 환경을 준비한다. 저장소와 브랜치에 의존하지 않으며 수정할 프로젝트 파일은 없다.

**Mac Apple Silicon**

1. Apple 메뉴 → **이 Mac에 관하여**에서 M 시리즈 칩을 확인한다.
2. Docker 공식 페이지의 **Mac with Apple silicon** 설치 파일을 받는다. Intel Mac은 Intel용 설치 파일을 선택한다.
3. `Docker.dmg`를 열어 Docker 앱을 **Applications**로 이동한다. Docker 앱을 실행하고 초기 설정을 마친 뒤 엔진이 시작될 때까지 기다린다. [Docker Desktop Mac 설치](https://docs.docker.com/desktop/setup/install/mac-install/)

**Windows / WSL 2**

1. Windows **설정 → 시스템 → 정보**에서 시스템 유형을 확인한다. 작업 관리자 → **성능 → CPU**에서 가상화가 활성화되어 있는지 확인한다. 꺼져 있다면 장치 안내에 따라 UEFI에서 활성화한다.
2. PowerShell에서 `wsl --status`, `wsl --version`으로 설치 여부를 확인한다. 설치되지 않았다면 관리자 PowerShell에서 `wsl --install`을 실행하고 재부팅 안내를 따른다. 이후 `wsl --update`를 실행한다.
3. 시스템 유형에 맞는 Docker Desktop을 설치하고 **Settings → General**에서 WSL 2 엔진을 사용한다. Linux 컨테이너 모드에서 실행한다. WSL 배포판 안에서 Docker를 사용할 경우 **Resources → WSL Integration**에서 해당 배포판을 켠다. [Docker Desktop Windows 설치](https://docs.docker.com/desktop/setup/install/windows-install/)

```bash
docker version
docker compose version
```

**예상 결과 및 확인** — 첫 명령은 Client와 Server 버전을 표시하고 두 번째 명령은 Compose 버전을 표시한다. Client만 나오거나 연결 오류가 발생하면 Desktop 시작 상태, Windows에서는 WSL 2와 가상화도 확인한다.

직접 설치 방식은 MySQL을 OS 서비스로 설치하고 별도의 설정·데이터 디렉터리를 관리한다. 컨테이너 방식에서는 Compose가 지정한 이미지 안에서 MySQL 서버를 실행한다. 따라서 이번 실습에서는 Docker Desktop만 있으면 되며, MySQL 콘솔도 컨테이너 안의 클라이언트로 실행할 수 있다.

### Step 4. Compose 파일과 환경 변수 설정

**목적 및 위치** — 저장소 루트의 `day04`에서 프로젝트 설정을 확인한다. 후반 통합 작업이나 팀원 재현 시 현재 작업 브랜치에서 같은 설정을 사용한다.

| 구성 | 확인할 내용 |
|---|---|
| `services.mysql`, `image` | MySQL 서비스 이름, 실제 이미지와 태그 |
| `environment`, `env_file` | 초기 DB, 사용자, 암호 변수가 어떤 이름으로 전달되는지 확인 |
| `ports` | 호스트 포트와 컨테이너 포트의 연결. `호스트:컨테이너`에서 왼쪽은 호스트 포트 |
| `volumes` | MySQL 데이터 디렉터리가 어떤 볼륨이나 호스트 경로에 연결되는지 확인 |
| `healthcheck` | 정의된 경우 초기화 및 실행 상태를 판단하는 기준 |
| `.env.example` / `.env` | 예제 파일은 키를 안내하고, 로컬 파일은 실제 개발용 값을 담는다. Compose 설정에서 어떤 값이 컨테이너로 전달되는지도 확인한다. |

```bash
# Mac / WSL
[ -f .env ] || cp .env.example .env
```

```powershell
# Windows PowerShell
if (-not (Test-Path .env)) { Copy-Item .env.example .env }
```

`.env`에 팀 프로젝트의 키와 자신의 로컬 값을 입력한다. MySQL 초기화용 DB·계정 설정과 앱·Alembic 설정이 같은 로컬 DB를 가리키게 한다. 호스트에서 실행하는 앱과 DB Viewer는 `127.0.0.1`과 호스트에 공개된 포트를 사용한다. 같은 Compose 네트워크에서 실행되는 앱은 서비스명 `mysql`과 컨테이너 포트를 사용한다.

```bash
git check-ignore .env
git status --short
docker compose config --quiet
docker compose config --services
```

**예상 결과 및 확인** — `check-ignore`는 `.env`를 표시하고, `config --quiet`는 성공 시 출력 없이 종료하며, 서비스 목록에는 `mysql`이 나온다. `.env`가 무시되지 않으면 스테이징 전에 `.gitignore` 규칙을 확인한다. 이미 추적 중이면 저장소에서 제거하는 변경과 노출된 값 교체가 필요한지 확인한다. 포트나 필수 변수 오류는 Compose와 `.env.example`의 키를 대조한다. 암호와 연결 URL을 문서·로그 캡처에 포함하지 않는다.

### Step 5. MySQL 실행 후 콘솔 접속

**목적 및 위치** — 같은 저장소 루트에서 개발 DB를 시작한다. 이 단계에서 수정하는 프로젝트 파일은 없으며, 포트 충돌을 해결할 때만 로컬 설정을 조정한다.

```bash
docker compose pull mysql
docker compose up -d mysql
docker compose ps mysql
docker compose port mysql 3306
docker compose logs --tail=80 mysql
```

`pull`은 지정한 이미지를 내려받고, `up -d`는 백그라운드에서 서비스를 만든 뒤 실행한다. `ps`는 실행 상태, `port`는 호스트에 공개된 주소, `logs`는 MySQL 초기화·오류를 보여준다. 컨테이너 내부 포트가 프로젝트에서 다르게 설정되어 있으면 `3306`을 실제 값으로 바꾼다.

```bash
docker compose exec mysql mysql -u DB_USER -p -D DB_NAME
```

`DB_USER`와 `DB_NAME`을 로컬 설정값으로 바꾼다. `-p`에 비밀번호를 붙이지 않고 프롬프트에서 입력한다. `-D`는 로그인 시 DB를 선택한다.

```sql
SELECT DATABASE();
SHOW TABLES;
EXIT;
```

**예상 결과 및 확인** — 컨테이너는 `Up`, 헬스체크가 있으면 `healthy`가 된다. `SELECT DATABASE();`는 선택한 DB를 반환하고 새 빈 DB에서는 `SHOW TABLES;`가 빈 결과를 반환할 수 있다. 기존 볼륨을 이용하면 기존 테이블이 표시될 수 있다.

**오류 시** — `docker compose ps -a mysql`과 로그를 먼저 확인한다. `Access denied`이면 계정과 권한을 점검한다. 초기화 변수는 이미 초기화된 볼륨의 계정이나 DB를 자동으로 바꾸지 않는다. 포트 충돌 시 `docker ps`, Mac의 `lsof -nP -iTCP:3306 -sTCP:LISTEN` 또는 PowerShell의 `Get-NetTCPConnection -LocalPort 3306 -ErrorAction SilentlyContinue`로 점유를 확인한다. 호스트 포트를 바꾸면 앱·Alembic·Viewer도 같은 값으로 맞춘다.

---

## 5. SQLAlchemy ORM 모델 통합

### Step 6. 통합 브랜치에서 모델과 DB 연결 검토

**목적 및 위치** — 저장소 루트의 `d4-db-integration`에서 5개 모델을 하나의 스키마와 Alembic 메타데이터로 묶는다. 기존 작업을 열 때는 새 브랜치를 만들기 전에 원격 브랜치 존재 여부부터 확인한다.

```bash
git switch day04
git pull --ff-only origin day04
# 새로 통합 작업을 시작하는 경우
git switch -c d4-db-integration
git branch --show-current
git status --short
git ls-files app/core/db app/models
```

| 테이블 | 과제에서 표현하는 데이터 | 주요 컬럼과 PK/FK 확인 기준 |
|---|---|---|
| `users` | 서비스 사용자 | 계정 식별 및 계정 속성에 해당하는 컬럼을 확인한다. PK 전체와 이 테이블을 참조하는 FK를 조회한다. |
| `patients` | 환자 | 환자 식별 및 환자 정보에 해당하는 컬럼을 확인한다. PK와 사용자 등 다른 테이블에 대한 참조 유무를 조회한다. |
| `medical_records` | 진료 기록 | 기록 식별, 진료 내용, 환자·담당 사용자와 관련된 컬럼이 실제로 정의되었는지 확인한다. PK와 FK 대상 및 NULL 허용 여부를 조회한다. |
| `xray_images` | X-ray 영상과 관련 정보 | 영상 식별 및 이미지 위치나 메타데이터가 어떤 컬럼으로 관리되는지 확인한다. PK와 환자·진료 기록과의 연결이 실제 어떤 FK로 구현되었는지 조회한다. |
| `ai_analysis_results` | AI 분석 결과 | 결과 식별 및 분석 내용에 해당하는 컬럼을 확인한다. PK, 영상 등과의 실제 FK, FK 컬럼의 UNIQUE 유무를 확인한다. |

위 표의 도메인 설명은 테이블의 역할을 나타낸다. 조회 항목은 **검증할 후보**이며 실제 컬럼명, FK 방향과 카디널리티는 Step 9의 `SHOW CREATE TABLE` 및 제약 정보로 확정한다. FK가 있어도 해당 FK에 UNIQUE 제약이 있는지에 따라 관계가 달라질 수 있다.

**통합 과정에서 수정한 파일** — 다음 네 파일은 사용자 기록에 명시되어 있다. 오른쪽은 파일별 점검 목적과 해당 점검이 빠졌을 때 발생할 수 있는 문제다. 실제 수정 행과 수정 사유는 커밋 diff 확인이 필요하다.

| 파일 | 통합 점검 목적과 누락 시 증상 |
|---|---|
| `app/core/db/databases.py` | 앱의 Engine 및 세션 설정에서 드라이버, 호스트, DB 선택을 확인한다. 설정이 어긋나면 앱 접속 실패나 다른 스키마 연결이 발생할 수 있다. |
| `app/models/__init__.py` | 모델 모듈이 어떤 경로로 로드되는지 확인한다. 모델이 로드되지 않으면 공용 메타데이터에 해당 테이블이 누락될 수 있다. |
| `app/models/medical_records.py` | ERD와 진료 기록 모델의 테이블명, 컬럼, FK, ORM 관계 선언을 대조한다. 대상명이나 타입이 어긋나면 메타데이터 해석 또는 FK 생성이 실패할 수 있다. |
| `app/models/xray_images.py` | 영상 모델의 테이블명, 컬럼, FK, ORM 관계 선언을 대조한다. 참조 대상이 로드되지 않거나 대상명이 어긋나면 FK 생성 또는 ORM 관계 초기화가 실패할 수 있다. |

```bash
git diff -- app/core/db/databases.py app/models/__init__.py app/models/medical_records.py app/models/xray_images.py
git log -p -- app/core/db/databases.py app/models/__init__.py app/models/medical_records.py app/models/xray_images.py
```

**예상 결과 및 확인** — `diff`는 작업 중인 변경, `log -p`는 커밋된 이력을 보여준다. 5개 모델이 공유 Base에 등록되는지 확인하고 `alembic/env.py`에서 모델들을 로드한 뒤 `target_metadata = Base.metadata`에 해당하는 구성을 쓰는지 본다. FK의 대상 테이블·컬럼, 양쪽 타입과 정수 부호를 대조한다. 순환 import가 발생하면 모델 간 직접 import와 공용 등록 위치부터 확인한다.

## 6. Alembic Migration 생성 및 적용

### Step 7. Alembic 설정 확인 및 초기 리비전 생성

**목적 및 위치** — `d4-db-integration`의 저장소 루트에서 현재 DB와 모델 정의를 비교해 초기 마이그레이션을 생성한다. 이 단계는 통합 담당자가 초기 리비전을 처음 만들 때의 절차다.

`alembic.ini`에서 `script_location`과 DB URL 설정 경로를 확인한다. `alembic/env.py`는 실제 사용할 DB 연결과 `target_metadata`를 Alembic에 전달한다. 실제 암호는 로컬 환경 변수에 둔다. README의 Python 버전과 설치 방법을 먼저 확인한다. `uv.lock`을 사용하는 환경에서는 uv 설치 후 다음과 같이 준비한다.

```bash
uv sync --locked
uv run alembic --version
uv run alembic history
uv run alembic current
```

`history`는 저장소의 리비전 이력, `current`는 현재 DB에 기록된 리비전을 보여준다. 초기 상태에서 리비전이 없다면 결과가 비어 있을 수 있다. 연결과 설정 오류는 먼저 해결한다. 이미 활성화한 프로젝트 가상환경에 의존성이 설치되어 있다면 아래 명령에서 `uv run`을 빼고 실행할 수 있다.

**작업 기록** — 초기 생성 과정에서 `alembic/versions/`가 존재하지 않아 디렉터리를 만든 뒤 초기 리비전을 생성하였다.

```bash
# Mac / WSL
mkdir -p alembic/versions
```

```powershell
# Windows PowerShell
New-Item -ItemType Directory -Force alembic/versions | Out-Null
```

```bash
uv run alembic revision --autogenerate -m "create initial database tables"
```

**예상 결과 및 확인** — 위 명령은 `alembic/versions/`에 Python 파일을 작성한다. 생성 당시 리비전 ID는 `2e8404b01b74`였다. 명령과 Alembic 기본 파일명 형식을 기준으로 한 파일명은 **`2e8404b01b74_create_initial_database_tables.py`**다. 실제 파일명은 병합된 저장소에서 다음 명령으로 확인한다. 새로 생성하는 실습에서는 새 리비전 ID가 부여된다.

```bash
git ls-tree -r --name-only main -- 'alembic/versions/*2e8404b01b74*'
git status --short -- alembic/versions
```

**파일 검토 및 오류 대응** — 생성된 파일의 `revision`, `down_revision`, `upgrade()`, `downgrade()`를 확인한다. 초기 리비전의 부모는 기존 이력 유무와 대조한다. `upgrade()`에서 참조 테이블을 먼저 만들거나 두 테이블 생성 후 FK를 추가하는지 확인한다. `downgrade()`는 역방향 변경을 정의하며 실제 실행은 테이블과 데이터를 제거할 수 있다. 결과가 비어 있거나 예상 밖의 삭제가 있다면 모델 등록, 대상 DB 및 기존 리비전을 확인하고 생성 파일을 검토한 뒤 다음 단계로 진행한다. [Alembic 자동 생성 문서](https://alembic.sqlalchemy.org/en/latest/autogenerate.html)

### Step 8. 리비전을 실제 MySQL에 적용

**목적 및 위치** — `d4-db-integration`의 저장소 루트에서 검토한 리비전을 로컬 개발 DB에 적용한다. 이 과정에서 프로젝트 파일의 추가 수정은 없으며 MySQL 스키마와 리비전 기록이 바뀐다.

```bash
uv run alembic heads
uv run alembic upgrade head
uv run alembic current
uv run alembic check
```

`revision --autogenerate`는 변경 후보 파일을 만들고, `upgrade head`는 변경 파일의 `upgrade()`를 실제 DB에서 실행한다. `heads`로 적용 대상 리비전을 확인한 뒤 `upgrade head`를 실행한다.

**예상 결과 및 확인** — Day 4 기준 `current`에 `2e8404b01b74 (head)`가 표시되면 연결된 DB의 리비전이 저장소의 최신 리비전과 일치한다. `No new upgrade operations detected.`는 Alembic의 자동 비교 범위에서 추가 변경이 감지되지 않았다는 의미다. 두 검증을 수행한 내용은 대화에 기록되어 있으며 원본 출력은 제공되지 않았다.

**오류 시** — head가 여러 개면 `history`로 분기 이력을 점검한다. MySQL DDL은 실패 지점 앞의 일부 작업이 반영될 수 있다. 적용 실패 시 재실행이나 리비전 표시만 바꾸는 `stamp`에 앞서 실제 테이블과 `current`를 대조한다.

---

## 7. 실제 데이터베이스 검증

### Step 9. 테이블, 적용 리비전 및 제약 조건 확인

**목적 및 위치** — `d4-db-integration` 루트에서 애플리케이션과 같은 DB로 접속한다. 읽기 전용 확인 단계로 수정할 파일은 없다.

```bash
docker compose exec mysql mysql -u DB_USER -p -D DB_NAME
```

```sql
SELECT DATABASE();
SHOW TABLES;
SELECT version_num FROM alembic_version;
```

**작업 기록 및 확인 기준** — 대화에는 마이그레이션 적용 후 실제 테이블 확인, Alembic `current`·`check` 검증 및 DBeaver 관계 확인이 기록되어 있다. SQL 검증에서 기대하는 결과는 Step 6의 업무용 테이블 5개와 별도 관리 테이블 `alembic_version`이다. `alembic_version`은 어떤 리비전까지 적용되었는지 기록하며 Day 4 적용 직후에는 `2e8404b01b74`가 기대된다.

**추가 검증** — 다음 SQL은 실제 컬럼명, 타입, PK와 FK 정의를 파일이나 추측 없이 확인하는 방법이다.

```sql
DESCRIBE users;
DESCRIBE patients;
DESCRIBE medical_records;
DESCRIBE xray_images;
DESCRIBE ai_analysis_results;

SHOW CREATE TABLE users;
SHOW CREATE TABLE patients;
SHOW CREATE TABLE medical_records;
SHOW CREATE TABLE xray_images;
SHOW CREATE TABLE ai_analysis_results;

SELECT TABLE_NAME, CONSTRAINT_NAME, COLUMN_NAME, ORDINAL_POSITION,
       REFERENCED_TABLE_NAME, REFERENCED_COLUMN_NAME
FROM information_schema.KEY_COLUMN_USAGE
WHERE TABLE_SCHEMA = DATABASE()
  AND TABLE_NAME IN ('users', 'patients', 'medical_records',
                     'xray_images', 'ai_analysis_results')
  AND (CONSTRAINT_NAME = 'PRIMARY' OR REFERENCED_TABLE_NAME IS NOT NULL)
ORDER BY TABLE_NAME, CONSTRAINT_NAME, ORDINAL_POSITION;
```

`DESCRIBE`는 컬럼 목록을, `SHOW CREATE TABLE`은 PK·FK·UNIQUE 및 참조 규칙을 포함한 정의를 보여준다. 마지막 쿼리에서 `PRIMARY`는 PK이고 참조 테이블·컬럼이 나온 행은 FK다. 결과가 다르면 `SELECT DATABASE();`, 호스트 포트, `current`를 대조하고 같은 DB를 보고 있는지 확인한다.

## 8. 모델 및 Migration 파일 GitHub 병합

### Step 10. 통합 브랜치를 `day04`에 병합

**목적 및 위치** — 저장소 루트의 실제 통합 브랜치 `d4-db-integration`에서 모델과 초기 리비전을 함께 리뷰할 수 있도록 올린다.

```bash
git branch --show-current
git status --short
git diff --stat
git add -- app/core/db/databases.py app/models/__init__.py app/models/medical_records.py app/models/xray_images.py
git add -- 'alembic/versions/*2e8404b01b74*'
git diff --cached --stat
git status --short
git commit -m "feat: integrate ORM models and create initial database migration"
git push -u origin d4-db-integration
```

`git diff --stat`에는 미추적 파일이 표시되지 않을 수 있으므로 `status --short`도 함께 본다. 마이그레이션 경로가 매치되지 않으면 파일명과 생성 여부를 확인한다. `env.py` 등 추가 파일을 변경했다면 diff를 검토한 뒤 과제에 필요한 파일만 명시적으로 스테이징한다.

**예상 결과 및 확인** — GitHub PR에서 base는 `day04`, compare는 `d4-db-integration`이다. Files changed에서 모델, 연결 설정, 초기 리비전과 삭제 여부를 확인한다. 필요한 리뷰와 검사 후 Merge를 진행한다. 대화와 첨부 GitHub 화면은 최종 트리에 ORM 및 초기 마이그레이션 변경이 포함된 상태를 보여준다. 통합 PR 번호·승인자와 당시 CLI 출력은 확인되지 않았다.

```bash
git switch day04
git pull --ff-only origin day04
git status --short
docker compose ps mysql
uv run alembic current
uv run alembic check
```

동기화 후 `day04`에 통합 파일이 들어 있고 DB 리비전·컨테이너 상태가 유지되는지 확인한다. 새 환경이라면 `check`에 앞서 Step 8의 `upgrade head`를 적용한다. Push가 거부되거나 PR 충돌이 있으면 원격 변경과 base 브랜치를 먼저 확인한다. 기존 통합 커밋 덮어쓰기를 피한다.

## 9. DB Viewer 연결 및 ERD 시각화

### Step 11. VS Code Database Client에서 연결 및 오류 복구

**목적 및 위치** — 통합 후 로컬 프로젝트의 `day04`에서 호스트 GUI 연결을 재현한다. Viewer 연결 설정은 로컬에만 저장하며 코드 수정은 없다.

1. VS Code **Extensions**에서 Database Client를 설치하였다.
2. MySQL 연결을 추가하고 로컬 Host, Port, Database, Username, Password를 입력하였다.
3. `Can't connect to server on 127.0.0.1:3306` 오류가 발생하였다.
4. MySQL 컨테이너를 정지하고 재실행하였다. 아래는 동일 작업의 재현 명령이다.
5. Database Client에서 다시 연결하여 성공하였다.
6. Database Client에서 ERD 기능을 확인하려고 시도하였다. 해당 도구에서 최종 ERD를 내보낸 기록은 확인되지 않았다.
7. DB Browser for SQLite는 SQLite DB 파일을 열어 관리하는 도구다. 이번 과제의 Docker MySQL 서버에 접속하려면 MySQL을 지원하는 클라이언트가 필요하다.

```bash
docker compose ps -a mysql
docker compose logs --tail=80 mysql
docker compose stop mysql
docker compose up -d mysql
docker compose ps mysql
docker compose port mysql 3306
```

**예상 결과 및 확인** — 컨테이너가 `Up`으로 돌아오고 Viewer 재연결 시 스키마가 열린다. 재실행 전에 컨테이너 상태와 포트 매핑을 확인하면 접속 오류 진단에 도움이 된다. 복구 전 로그가 없어 최초 원인은 확정되지 않았다.

### Step 12. DBeaver Community에서 ERD 확인 및 저장

**목적 및 위치** — 통합 모델이 실제 MySQL에서 어떤 테이블과 관계로 적용됐는지 확인한다. `day04`의 통합 결과를 대상으로 하며, 최종 PNG는 Step 13의 문서 브랜치에 포함한다.

1. DBeaver Community를 설치하고 **New Database Connection → MySQL**을 선택한다. 처음 요청되는 JDBC 드라이버는 다운로드한다.
2. 연결 정보를 입력하고 **Test Connection**이 성공하면 저장한다.

| 항목 | 입력 방법 |
|---|---|
| Host | 동일 컴퓨터에서 실행한 Compose라면 `127.0.0.1` |
| Port | `docker compose port mysql 3306` 출력의 호스트 포트. 오류 기록 당시 접속 요청 포트는 `3306` |
| Database | 로컬 설정에서 확인한 스키마 |
| Username / Password | 초기화된 로컬 DB의 접속 계정과 암호. 암호는 문서와 PNG에서 제외 |

3. **Database Navigator**에서 연결을 펼쳐 대상 스키마를 새로고침한다. 스키마 또는 테이블 편집기의 **Diagram** 탭을 연다.
4. 업무용 테이블 5개를 확인하고 PK, FK 및 관계선을 Step 9의 SQL과 대조한다. `alembic_version`은 리비전 관리 테이블로 구분한다.
5. **Save diagram as image**로 PNG를 저장한다. 문서 브랜치에서 최종 파일은 `docs/day04_erd.png`에 둔다. [DBeaver 다이어그램 문서](https://dbeaver.com/docs/dbeaver/ER-Diagrams/)

**예상 결과 및 오류 대응** — Test Connection이 성공하고 Diagram에서 실제 테이블이 나타난다. 접속 실패 시 Step 11의 상태와 포트를 먼저 확인하고, 권한 오류라면 MySQL 로그인 및 DB 권한을 확인한다. 테이블이 비어 있으면 대상 스키마와 적용 리비전을, 관계선이 없으면 실제 FK 및 다이어그램에 포함된 테이블을 확인한다.

## 10. 결과 보고서 작성 및 GitHub 병합

### Step 13. 보고서와 ERD를 문서 브랜치에 반영

**목적 및 위치** — 저장소 루트의 `d4-db-docs`에서 제출용 Markdown과 PNG만 커밋한다. 아래 브랜치 생성 명령은 최초 작업 시 사용한다.

```bash
git switch day04
git pull --ff-only origin day04
git switch -c d4-db-docs
```

`docs/D4_db_migration.md`에 실행 환경, 모델 및 마이그레이션 적용 결과, 확인 내용을 작성한다. ERD는 `docs/day04_erd.png`에 두고 보고서에 아래 링크를 삽입한다.

```markdown
![Day 4 MySQL ERD](./day04_erd.png)
```

VS Code에서 보고서를 열고 **Markdown: Open Preview**를 실행한다. 이미지와 상대 경로를 확인한 뒤 다음 명령을 실행한다.

```bash
git status --short
git add -- docs/D4_db_migration.md docs/day04_erd.png
git diff --cached --name-only
git commit -m "docs: add day04 database migration report and ERD"
git push -u origin d4-db-docs
```

**예상 결과 및 확인** — 스테이징 목록에는 보고서와 PNG가 포함된다. `docs/D4_db_migration_prep.md`는 로컬 준비 파일로 제외한다. 잘못 추가한 경우 `git restore --staged -- docs/D4_db_migration_prep.md`로 스테이징만 해제한다. Preview에서 이미지가 안 보이면 파일명 대소문자와 실제 저장 위치를 확인한다.

### Step 14. 문서 PR과 최종 제출 PR 병합

**목적 및 위치** — GitHub에서 문서 PR을 `day04`로, 통합 결과를 `main`으로 병합한다. 로컬에서는 저장소 루트에서 병합 결과를 동기화한다. 이 단계에서 추가로 수정하는 파일은 없다.

1. 문서 PR의 base는 `day04`, compare는 `d4-db-docs`로 지정한다. 변경 파일과 PNG를 리뷰하고 Merge한다.
2. 저장소 루트에서 다음 명령으로 `day04`를 가져온다. 첨부 터미널에서는 `342d08f` → `aa29334` fast-forward와 두 결과 파일의 반영을 확인하였다.

   ```bash
   git switch day04
   git pull origin day04
   git status
   ```

3. 최종 PR의 base는 `main`, compare는 `day04`로 지정한다. ORM, 마이그레이션, 문서, ERD와 이전 파일에 대한 변경을 확인하고 리뷰 후 병합한다.
4. GitHub 첨부 화면에서 **PR #16**, `day04 → main`, 병합 커밋 `9b6223d`를 확인하였다. [최종 PR #16](https://github.com/moonjy613/Oz_codingSchool/pull/16)
5. 로컬 `main` 동기화는 다음 명령으로 확인한다. 해당 동기화의 실제 완료 여부는 자료에 남아 있지 않다.

   ```bash
   git status --short
   git switch main
   git pull --ff-only origin main
   git status
   git log -1 --oneline
   ```

**예상 결과 및 오류 대응** — GitHub PR에는 **Merged**, 로컬 `main`에는 원격과 동기화되었다는 상태가 표시된다. pull이 막히면 내 변경과 원격 커밋의 차이를 살핀다. 보고서 이미지의 GitHub 렌더링과 제출 파일명 요건을 확인한다. 과제 안내에 인용된 이름은 `4일차_db_migration.md`, 실제 병합된 경로는 `docs/D4_db_migration.md`였다. [main 결과 보고서](https://github.com/moonjy613/Oz_codingSchool/blob/main/docs/D4_db_migration.md)

```mermaid
flowchart TD
    M["최신 main"] --> D["공용 day04"]
    D --> T["팀원별 모델 작업 브랜치"]
    T --> P["모델 PR · 리뷰 · 병합"]
    P --> D1["day04 모델 취합"]
    D1 --> I["d4-db-integration · 모델 통합과 초기 리비전"]
    I --> D2["통합 PR → day04"]
    D2 --> R["d4-db-docs · 보고서와 ERD"]
    R --> D3["문서 PR → day04"]
    D3 --> P16["최종 PR #16"]
    P16 --> F["원격 main"]
    F --> L["로컬 main 동기화"]
```

---

## 11. 팀원용 환경 재현 가이드

### Step 15. 병합된 `main`으로 로컬 DB 구축

**목적 및 위치** — 팀장 작업이 병합된 후 팀원이 자신의 프로젝트 루트의 `main`에서 동일한 리비전을 사용한다. 수정 대상은 로컬 `.env`와 DBeaver 연결 정보다.

**이미 생성된 Migration 파일을 사용한다. 팀원은 `alembic revision --autogenerate`를 다시 실행할 필요가 없다.** 새 데이터베이스에는 기존 파일을 `upgrade head`로 적용한다.

1. Docker Desktop을 설치하고 실행한다. Mac Apple Silicon은 Apple silicon용 DMG, Windows는 WSL 2와 Linux 컨테이너를 준비한다. 처음 설치한다면 Step 3의 OS별 절차를 따른다.
2. 터미널에서 저장소 루트로 이동한다. 저장소가 없으면 Step 1의 clone 명령으로 받는다. 기존 변경을 먼저 확인한 뒤 최신 코드를 받는다.

   ```bash
   git status --short
   git switch main
   git pull --ff-only origin main
   docker version
   docker compose version
   uv sync --locked
   uv run alembic --version
   ```

   `uv sync --locked`는 README에서 uv를 사용하는 경우 프로젝트의 가상환경과 고정 의존성을 준비한다. `uv`를 찾을 수 없다면 README의 설치·실행 절차부터 적용한다.

3. `.env`가 없을 때 아래에서 자신의 OS 명령을 사용한다. 팀 템플릿의 키에 실제 로컬 DB 값과 호스트 포트를 입력한다.

   ```bash
   # Mac / WSL
   [ -f .env ] || cp .env.example .env
   ```

   ```powershell
   # Windows PowerShell
   if (-not (Test-Path .env)) { Copy-Item .env.example .env }
   ```

4. 구성과 접속 정보를 확인한 다음 기존 리비전을 적용한다. 컨테이너가 초기화되기 전에는 Alembic 실행을 기다린다.

   ```bash
   git check-ignore .env
   docker compose config --quiet
   docker compose up -d mysql
   docker compose ps mysql
   docker compose port mysql 3306
   uv run alembic heads
   uv run alembic upgrade head
   uv run alembic current
   uv run alembic check
   ```

5. `docker compose exec mysql mysql -u DB_USER -p -D DB_NAME`에서 두 값을 로컬값으로 바꿔 실행한다. `SELECT DATABASE();`, `SHOW TABLES;`, `SELECT version_num FROM alembic_version;`을 실행한다. DBeaver에서 MySQL 연결을 추가하여 Host는 `127.0.0.1`, Port는 공개 포트, Database와 계정은 로컬값으로 설정한 뒤 **Test Connection → Diagram** 순서로 확인한다.

**예상 결과 및 오류 대응** — Day 4 기준 5개 업무용 테이블과 `alembic_version`, 리비전 `2e8404b01b74 (head)`를 확인한다. 최신 `main`에 후속 리비전이 추가되었다면 `current`와 현재 `heads`를 비교한다. 연결 오류는 Docker 상태, 포트, 스키마, 계정 순서로 점검한다. SQL이 실패하면 Step 5, 제약이나 리비전이 다르면 Step 8–9를 따른다.

## 12. 작업 종료 및 다음 작업 재개

### Step 16. MySQL 컨테이너를 안전하게 정지하고 다시 시작

**목적 및 위치** — 작업 중인 브랜치와 관계없이 같은 Compose 프로젝트 루트에서 종료한다. 수정할 파일은 없다. FastAPI 서버가 실행 중이면 `Ctrl+C`로 멈추고, DB Viewer에서 미완료 트랜잭션을 의도에 맞게 처리한 뒤 연결을 닫는다.

```bash
docker compose ps
docker compose stop mysql
docker compose ps -a
```

`Exited`가 표시되면 정지되었다. MySQL만 정지할 때는 서비스명을 붙이고, 프로젝트 전체를 정지할 때는 `docker compose stop`을 사용한다. 다른 컨테이너를 사용할 필요가 없다면 Docker Desktop도 종료한다.

| 명령어 | 동작 | 데이터 보존 |
|---|---|---|
| `docker compose stop` | 컨테이너 정지 | 컨테이너와 저장 데이터 유지 |
| `docker compose start` | 이전에 생성된 정지 컨테이너 재실행 | 기존 컨테이너와 저장 데이터 재사용 |
| `docker compose up -d mysql` | MySQL 시작. 필요하면 생성 또는 재생성 | 동일 영속 마운트를 사용하면 데이터 재사용. 컨테이너 내부에만 저장한 데이터는 재생성 시 사라질 수 있음 |
| `docker compose ps` | 기본적으로 실행 중인 컨테이너 조회 | 변경 없음 |
| `docker compose ps -a` | 정지된 컨테이너까지 조회 | 변경 없음 |
| `docker compose down` | 프로젝트 컨테이너 및 관련 네트워크 제거 | 기본적으로 볼륨을 제거하지 않음. 익명 볼륨은 다음 `up`에서 자동 재연결되지 않으며 컨테이너 내부에만 저장한 데이터는 제거됨 |
| `docker compose down -v` | 위 리소스와 Compose 정의의 이름 있는 볼륨 및 연결된 익명 볼륨 제거 | MySQL 데이터, 테이블 및 리비전 기록이 삭제될 수 있음. 외부 볼륨은 Compose가 제거하지 않음 |

DB 데이터를 유지하며 작업을 마칠 때는 `stop`을 사용한다. `down -v`는 로컬 데이터를 의도적으로 초기화할 때 데이터 위치와 백업을 확인한 뒤에만 사용한다. [Docker Compose down 문서](https://docs.docker.com/reference/cli/docker/compose/down/)

다음 작업 때 Docker Desktop을 실행한 뒤 아래 명령으로 상태를 확인한다.

```bash
docker compose up -d mysql
docker compose ps
uv run alembic current
uv run alembic check
```

**예상 결과 및 오류 대응** — 같은 DB라면 기존 리비전이 표시된다. 컨테이너를 찾지 못하면 프로젝트 폴더와 Compose 서비스명을 확인한다. 재시작 후 빈 DB라면 추가로 초기화하기 전에 이전 볼륨과 현재 마운트, 접속 스키마를 확인한다. 당일 실제 정지 여부는 확인되지 않았다.

## 13. 오류 및 문제 해결 회고

| 발생한 문제 | 오류 메시지 | 원인 또는 추정 원인 | 해결 과정 | 해결 여부 확인 | 방지 방법 |
|---|---|---|---|---|---|
| Alembic 초기 리비전 생성 경로 누락 | 원본 메시지 미확인 | `alembic/versions/`가 없었다는 작업 기록 | `mkdir -p alembic/versions` 후 `revision --autogenerate` 실행 | 리비전 `2e8404b01b74` 생성 기록 | 생성 전 `alembic.ini`의 스크립트 경로와 versions 디렉터리를 확인한다. |
| VS Code Database Client에서 MySQL 접속 실패 | `Can't connect to server on 127.0.0.1:3306` | 접속 시 호스트에서 해당 주소로 연결되지 않았다. 컨테이너 상태나 포트 매핑이 후보이며 원본 로그가 없어 원인은 확인되지 않았다. | MySQL 컨테이너 정지 후 재실행하고 같은 연결 재시도 | Database Client 연결 성공 기록 | 접속 전 `docker compose ps`, `port`, 로그로 준비 상태와 호스트 포트를 확인한다. |

## 14. 최종 완료 체크리스트

- [x] 모델 5개 통합 및 MySQL에서 초기 리비전 `2e8404b01b74` 생성·적용 — 작업 기록
- [x] Alembic 리비전·스키마 검증과 DBeaver ERD 확인 — 작업 기록
- [x] DB Viewer 접속 오류 후 컨테이너 재실행 및 연결 성공 — 작업 기록
- [x] 보고서와 ERD의 `day04` 반영 및 로컬 `day04` 동기화 — 터미널 첨부 화면
- [x] PR #16을 통해 원격 `main` 병합 — GitHub 첨부 화면
- [ ] 병합된 저장소에서 초기 리비전 전체 파일명, 실제 컬럼·PK/FK, 파일별 수정 diff 대조
- [ ] 로컬 `main` 동기화 및 GitHub 보고서의 ERD 렌더링 확인
- [ ] 과제 안내 파일명과 실제 병합 파일명의 차이 확인
- [ ] 작업 종료 시 MySQL 컨테이너 정지 확인

## 15. 오늘의 학습 및 느낀 점

모델을 통합할 때에는 각 테이블 정의와 함께 모델 간 FK, 같은 Base를 사용하는지, Alembic이 모델을 실제로 불러오는지를 점검해야 한다. 리비전 생성과 적용을 별도 단계로 관리하면 변경 파일을 검토한 뒤 팀원들이 같은 이력으로 각자의 DB를 구축할 수 있다.

이번 과제에서는 컨테이너 실행 여부, DB 연결, 리비전 적용 여부, 실제 FK를 각각 다른 방법으로 확인하였다. 이후 작업에서도 GitHub 병합 상태와 로컬 DB 적용 상태를 따로 확인하는 흐름을 유지하고자 한다.

### 참고 자료

- 문서 형식 — 첨부 `d3_leader_note.md`
- 작업 근거 — 「깃허브 PR 병합 과정 설명」 대화, 2026.12.03 18:57:35 및 19:01:26 첨부 화면, 사용자가 제공한 Day 4 상세 기록
- [Docker Compose 명령 참조](https://docs.docker.com/reference/cli/docker/compose/)
- [Alembic 마이그레이션 자동 생성](https://alembic.sqlalchemy.org/en/latest/autogenerate.html)
- [DBeaver ERD 확인 및 내보내기](https://dbeaver.com/docs/dbeaver/ER-Diagrams/)
