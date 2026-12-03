# Day 4. MySQL 데이터베이스 통합 및 Alembic 마이그레이션

- 날짜 — 2026.12.03
- 학습 주제 — Docker Compose, MySQL, SQLAlchemy ORM, Alembic, DBeaver ERD, GitHub PR
- 팀 — 1조 (일조라도안보이면)
- 역할 — 팀장 / ORM 모델 통합, DB 마이그레이션과 검증, 결과 문서 및 PR 정리
- 프로젝트 — `moonjy613/Oz_codingSchool` (로컬 터미널에 표시된 폴더명 `team1`)

## 1. 주요 학습 개념

| 구성 요소 | Day 4에서의 역할 |
|---|---|
| Docker Desktop / Compose | MySQL 서버를 컨테이너로 실행하고 포트, 환경 변수, 저장소를 관리 |
| SQLAlchemy ORM | 테이블, 컬럼, 제약 조건을 Python 모델과 메타데이터로 정의 |
| Alembic | 모델을 바탕으로 스키마 변경 파일을 작성하고 DB에 적용된 리비전을 기록 |
| DBeaver | 실제 MySQL의 테이블, PK, FK를 조회하고 ERD로 내보내기 |

ORM의 `relationship()`은 Python 객체 사이의 탐색을 돕는다. 실제 DB에서 참조 무결성을 적용하고 ERD에 관계를 표시하려면 FK 제약이 마이그레이션을 통해 DB에 생성되어야 한다.

## 2. 과제 4번 — DB 마이그레이션

### 2.1. 과제 목적 및 완료 조건

- 팀에서 작성한 ORM 모델 5개를 통합하고 MySQL 개발 DB에 초기 마이그레이션을 적용한다.
- 리비전, 실제 테이블과 외래 키를 확인하고 결과 보고서와 ERD를 남긴다.
- 과제 안내에 따르면 모델과 마이그레이션 파일은 PR을 통해 `main` 또는 `develop`에 병합해야 한다.
- 보고서의 실제 경로는 `docs/D4_db_migration.md`다. 대화에 인용된 안내 파일명 `4일차_db_migration.md`과 달라 제출 시 허용 여부 확인이 남았다.

### 2.2. 작업 기록과 근거

| 근거 | 확인한 내용 |
|---|---|
| 이전 대화 | MySQL을 Compose로 실행하고 ORM 모델 5개를 통합했다. 초기 마이그레이션을 작성·적용하고 `alembic current`, `alembic check`, DBeaver ERD로 검증했다고 기록되어 있다. |
| 터미널 첨부 화면 | `d4-db-docs`에서 `day04`로 전환한 뒤 원격 변경을 fast-forward로 가져왔다. `docs/D4_db_migration.md`와 `docs/day04_erd.png`가 반영됐고, `docs/D4_db_migration_prep.md`는 로컬 미추적 상태였다. |
| GitHub 첨부 화면 | 원격 `main`에서 `day04 → main` 병합 커밋 `9b6223d`와 PR #16을 확인했다. |
| 추가 확인 대상 | 로컬 `main` 동기화, GitHub 보고서의 이미지 렌더링, 파일명 요건, MySQL 실제 종료 여부는 자료에서 확인되지 않았다. |

이하 명령은 팀원의 **재현 절차**다. 저장소 원문을 직접 열 수 없어 이미지 태그, 포트, 설정 키, 모델·테이블 이름 및 리비전 ID는 체크아웃한 파일과 직접 실행한 결과에서 확인한다.

## 3. 로컬 환경에서의 작업 과정

### Step 1. Docker Desktop 설치 및 실행

**Mac**

1. Apple 메뉴 → **이 Mac에 관하여**에서 칩 또는 프로세서를 확인한다. M 시리즈는 Apple silicon, Intel 프로세서는 Intel 설치 파일을 받는다.
2. Docker 공식 안내에서 해당 `Docker.dmg`를 다운로드해 열고 Docker 앱을 **Applications**에 옮긴다.
3. 응용 프로그램에서 Docker를 실행한다. 최초 설정과 필요한 권한 안내를 마치고 엔진이 실행될 때까지 기다린다. [Docker Desktop Mac 설치](https://docs.docker.com/desktop/setup/install/mac-install/)

**Windows (WSL 2)**

1. **설정 → 시스템 → 정보**에서 시스템 유형을 확인한다. 작업 관리자 → **성능 → CPU**에서 가상화가 활성화되어 있는지 확인한다. 꺼져 있으면 장치 제조사 안내에 따라 UEFI의 가상화 설정을 활성화한다.
2. PowerShell에서 WSL 상태를 확인한다. WSL이 설치되어 있지 않다면 관리자 PowerShell에서 `wsl --install`을 실행하고, 재부팅 안내에 따른 뒤 `wsl --update`로 갱신한다.

   ```powershell
   wsl --status
   wsl --version
   wsl --update
   ```

3. 공식 페이지에서 시스템 유형에 맞는 설치 파일을 받아 Docker Desktop을 설치한다. Docker Desktop의 **Settings → General**에서 WSL 2 기반 엔진을 사용하고, Linux 컨테이너 모드에서 실행한다. WSL 배포판 안의 터미널을 사용할 때는 **Settings → Resources → WSL Integration**에서 해당 배포판도 활성화한다. [Docker Desktop Windows 설치](https://docs.docker.com/desktop/setup/install/windows-install/)

Mac 터미널 또는 Windows PowerShell에서 다음을 확인한다. `docker version`에 **Client**와 **Server**가 표시되어야 한다.

```bash
docker version
docker compose version
```

### Step 2. 저장소와 환경 변수 준비

최초 다운로드 시 아래 명령을 실행한다. 이미 저장소가 있다면 해당 폴더로 이동하고, 작업 중인 변경 사항을 확인한 뒤 병합된 코드를 가져온다.

```bash
git clone https://github.com/moonjy613/Oz_codingSchool.git
cd Oz_codingSchool
git status
```

이후 명령은 `docker-compose.yml`, `alembic.ini`, `pyproject.toml`이 보이는 저장소 루트에서 실행한다. `.env`가 없을 때만 템플릿을 복사한다.

```bash
# Mac / WSL
[ -f .env ] || cp .env.example .env
```

```powershell
# Windows PowerShell
if (-not (Test-Path .env)) { Copy-Item .env.example .env }
```

1. `docker-compose.yml`의 `mysql` 서비스에서 `image`, `environment` 또는 `env_file`, `ports`, `volumes`, `healthcheck`를 확인한다.
2. `.env.example`과 애플리케이션 설정 코드가 사용하는 키를 대조한다. DB 이름과 접속 계정은 팀 설정을 따르고, 팀이 제공한 로컬 설정이나 본인이 생성한 개발용 암호를 사용한다. Compose의 초기화 값과 앱·Alembic의 접속 정보가 같은 DB를 가리키도록 맞춘다.
3. 로컬에서 실행하는 앱·Alembic·DBeaver는 `127.0.0.1`과 **호스트 포트**를 사용한다. 같은 Compose 네트워크 안의 앱은 서비스 이름 `mysql`과 **컨테이너 포트**를 사용한다. `ports`가 `호스트 포트:컨테이너 포트` 형식이라면 왼쪽이 호스트 포트다.
4. `git check-ignore .env`로 무시 설정을 확인한다. 실제 암호와 연결 URL은 커밋, PR, 스크린샷에서 제외한다.

### Step 3. MySQL 컨테이너 시작 및 접속 확인

MySQL 서버는 Compose로 실행하므로 호스트에 MySQL 서버를 따로 설치할 필요가 없다. CLI 확인에는 컨테이너에 들어 있는 MySQL 클라이언트를 사용할 수 있다.

```bash
docker compose config --quiet
docker compose config --services
docker compose up -d mysql
docker compose ps mysql
docker compose port mysql 3306
docker compose logs --tail=80 mysql
```

`3306`은 MySQL 기본 컨테이너 포트다. 저장소 설정이 다른 포트를 사용하면 명령의 인자를 바꾼다. 포트 조회 결과를 호스트용 접속 설정에 사용한다. 초기 실행 시 이미지 다운로드와 DB 초기화가 걸릴 수 있다. 상태가 `Up`이고 헬스체크가 정의되어 있다면 `healthy`인지 확인한다. 로그를 공유하기 전에는 민감한 값이 있는지 확인한다.

아래 명령에서 `DB_USER`와 `DB_NAME`은 본인의 로컬 설정값으로 바꾼다. `-p`는 암호를 대화형으로 입력하게 한다.

```bash
docker compose exec mysql mysql -u DB_USER -p -D DB_NAME
```

```sql
SELECT DATABASE(), VERSION();
SHOW TABLES;
```

컨테이너 안의 접속 확인 후에는 Step 6의 DBeaver 연결 테스트 또는 호스트에서 실행한 Alembic으로 호스트 포트 경로도 확인한다.

### Step 4. Python 환경과 ORM 모델 통합

저장소 README의 Python 버전과 의존성 설치 절차를 먼저 확인한다. 첨부 화면에 `uv.lock`이 있으므로 README에서 uv를 사용하는 경우, uv 설치 후 다음 방식으로 실행할 수 있다.

```bash
uv sync --locked
uv run alembic --version
```

기존 가상환경을 활성화해 작업 중이라면 아래 `uv run alembic` 명령에서 `uv run`을 빼고 실행해도 된다. 이 경우 프로젝트 의존성과 MySQL 드라이버가 해당 환경에 설치되어 있어야 한다.

새로 모델을 통합할 때는 다음 순서로 점검한다. 병합된 Day 4를 재현할 때는 코드에서 같은 구성을 확인한 뒤 Step 5의 적용 절차로 이동한다.

1. 기존 프로젝트가 정의한 공용 선언적 `Base`를 찾아 ORM 모델 5개가 같은 메타데이터에 등록되도록 한다.
2. 각 모델의 테이블명, PK, FK 대상 테이블·컬럼, 타입, NULL 허용, 기본값, UNIQUE 및 인덱스를 검토한다. FK 양쪽의 타입과 정수 부호 여부를 맞추고, 문자열 FK라면 문자 집합과 정렬 규칙도 확인한다.
3. `alembic/env.py`가 모델 모듈을 모두 로드한 후 `target_metadata = Base.metadata`를 사용하도록 확인한다. 예를 들어 공용 `Base`를 가져온 직후에도 모델 모듈이 로드되지 않았다면 메타데이터는 비어 있을 수 있다. 실제 모델 및 import 경로는 저장소 구성을 따른다.
4. 앱과 Alembic이 로컬 개발용 MySQL 스키마에 연결되는지 확인한다. 기존 `env.py`의 동기·비동기 엔진 구성과 드라이버 선택을 따른다. 스키마 생성은 버전 관리된 마이그레이션으로 진행한다.

### Step 5. Alembic 마이그레이션 생성, 적용 및 검증

**생성 — 통합 작업자가 새 리비전을 만들 때**

초기 리비전이라면 의도한 로컬 개발 DB가 비어 있는지 먼저 확인한다. 기존 리비전이 있는 프로젝트의 후속 작업이라면 그 DB를 먼저 기존 head까지 적용한다. 팀에서 하나의 초기 파일을 관리하고, 이미 병합된 리비전을 재현하는 팀원은 바로 적용 절차로 이동한다.

```bash
uv run alembic heads
uv run alembic current
uv run alembic revision --autogenerate -m "initial database schema"
```

`alembic/versions/`에 생성된 파일의 `revision`, `down_revision`, `upgrade()`, `downgrade()`를 검토한다. 5개 모델의 테이블과 FK가 반영되었는지, 참조 대상이 먼저 생성되는지, 의도하지 않은 삭제나 제약 변경이 없는지 확인한다. 자동 생성 결과는 검토 후 적용한다. [Alembic 자동 생성 문서](https://alembic.sqlalchemy.org/en/latest/autogenerate.html)

**적용 — 병합된 코드를 재현하거나 새 리비전 검토를 마친 뒤**

```bash
uv run alembic heads
uv run alembic current
uv run alembic upgrade head
uv run alembic current
uv run alembic check
```

- `heads`의 저장소 리비전과 적용 후 `current`의 DB 리비전이 일치하는지 확인한다. 이 과제는 단일 head를 기준으로 한다.
- `check`에서 `No new upgrade operations detected.`가 나오면 Alembic 자동 비교 범위에서 추가로 감지된 변경이 없다는 뜻이다. 실제 FK와 기타 제약은 DB에서도 확인한다.

```sql
SELECT DATABASE();
SHOW TABLES;
SELECT version_num FROM alembic_version;
SELECT DISTINCT TABLE_NAME, COLUMN_NAME,
       REFERENCED_TABLE_NAME, REFERENCED_COLUMN_NAME
FROM information_schema.KEY_COLUMN_USAGE
WHERE TABLE_SCHEMA = DATABASE()
  AND REFERENCED_TABLE_NAME IS NOT NULL
ORDER BY TABLE_NAME, COLUMN_NAME;
```

실제 테이블 목록을 마이그레이션 파일과 대조한다. `alembic_version`은 업무 모델과 별도로 Alembic이 관리하는 리비전 테이블이다.

### Step 6. DBeaver로 ERD 확인 및 문서 작성

1. DBeaver Community를 설치한 뒤 **New Database Connection → MySQL**을 선택한다. 최초 연결 시 요구되는 JDBC 드라이버를 다운로드한다.
2. Host에는 `127.0.0.1`, Port에는 Compose에서 확인한 호스트 포트를 넣는다. Database·Username·Password는 본인의 로컬 설정을 사용하고 **Test Connection**을 실행한다.
3. **Database Navigator**에서 스키마를 새로고침하고 테이블을 펼친다. 스키마 또는 테이블 편집기의 **Diagram**을 열어 테이블, PK, FK와 연결선을 마이그레이션 코드 및 SQL 조회 결과와 대조한다.
4. 다이어그램 도구 모음에서 **Save diagram as image**를 선택해 PNG로 내보낸다. 보고서와 같은 `docs/` 폴더에 `day04_erd.png`로 저장한다. [DBeaver 다이어그램 문서](https://dbeaver.com/docs/dbeaver/ER-Diagrams/)
5. `docs/D4_db_migration.md`에 DB 선택, 실행 명령, 마이그레이션 결과, 검증 결과를 적고 다음 상대 경로로 이미지를 삽입한다.

```markdown
![Day 4 MySQL ERD](./day04_erd.png)
```

## 4. 원격 저장소(GitHub)에서의 작업 과정

### Step 1. 통합 및 문서 변경을 `day04`로 반영

대화 기록상 ORM과 초기 마이그레이션을 통합한 뒤 문서 PR을 병합했다. 문서 작업 후 터미널에는 `d4-db-docs`에서 `day04`로 전환한 내용이 남아 있다. 문서 PR 번호와 승인 내역은 확인 자료에서 식별되지 않는다.

같은 작업을 재현할 때는 최신 `day04`를 기반으로 작업 브랜치를 만들고, PR의 base를 `day04`, compare를 작업 브랜치로 지정한다. 모델·마이그레이션 PR은 FK, 리비전 연결, 의도하지 않은 삭제를 검토한다. 문서 PR은 보고서와 ERD 파일을 검토한다. 아래는 문서 변경만 올리는 예시다.

```bash
git status
git add docs/D4_db_migration.md docs/day04_erd.png
git diff --cached --stat
git commit -m "docs: add day04 database migration report and ERD"
git push -u origin HEAD
```

머지 이후 첨부 화면에 기록된 로컬 동기화 명령은 다음과 같다. 화면에서 `342d08f` → `aa29334` fast-forward와 원격 `day04` 동기화를 확인했다.

```bash
git switch day04
git pull origin day04
git status
```

### Step 2. 최종 PR을 통해 `main`에 병합

GitHub에서 **New pull request**를 열고 base `main`, compare `day04`를 선택한다. **Files changed**에서 ORM, 초기 마이그레이션, 문서, ERD와 기존 과제 파일에 대한 변경을 확인한다. 팀 리뷰와 필요한 상태 검사를 거친 뒤 병합한다.

첨부 GitHub 화면에서 PR #16의 `day04 → main` 병합을 확인했다. 병합 후에는 아래 명령으로 로컬 `main`을 동기화하고 원격 `main`에서 보고서의 PNG 렌더링을 확인한다. [PR #16](https://github.com/moonjy613/Oz_codingSchool/pull/16) · [main 보고서](https://github.com/moonjy613/Oz_codingSchool/blob/main/docs/D4_db_migration.md)

```bash
git status
git switch main
git pull --ff-only origin main
git status
```

## 5. 문제 해결 및 작업 종료

아래는 재현 중 발생할 수 있는 증상과 점검 순서다.

| 증상 | 확인 및 조치 |
|---|---|
| Docker 서버에 연결할 수 없음 | Desktop 실행 상태를 확인하고 `docker version`의 Server 응답을 기다린다. Windows에서는 WSL 상태와 Linux 컨테이너 모드를 확인한다. |
| `port is already allocated` | `docker ps`와 OS 포트 사용 현황으로 기존 컨테이너나 로컬 MySQL을 확인한다. 필요한 기존 서비스는 유지하고 개발용 Compose 호스트 포트를 바꾼 뒤 호스트용 앱·Alembic·DBeaver 설정도 맞춘다. |
| `Connection refused` 또는 MySQL 초기화 지연 | `docker compose ps -a mysql`, 로그, 포트 매핑을 확인한다. 헬스체크가 있으면 `healthy` 이후 다시 연결한다. |
| `Access denied` 또는 `Unknown database` | 접속 계정, 권한, 스키마와 실제 접속 대상을 확인한다. 초기화 환경 변수는 보통 빈 데이터 디렉터리에 처음 적용된다. 기존 볼륨에서는 해당 DB의 실제 계정과 스키마를 점검한다. |
| 자동 생성 파일이 비어 있거나 예상 밖의 삭제가 표시됨 | 모델 import, 공유 `Base.metadata`, 접속 스키마, 현재 리비전을 점검한다. 삭제가 예상 밖이면 적용 전에 원인을 찾는다. |
| 여러 head, 테이블 중복 또는 적용 도중 실패 | `heads`, `history`, `current`, 실제 테이블을 대조한다. MySQL DDL은 일부만 적용될 수 있으므로 오류 직후 재실행하거나 `stamp`하기 전에 실제 스키마와 리비전의 차이를 확인한다. |
| ERD에 FK 관계가 없거나 이미지가 깨짐 | 스키마를 새로고침하고 SQL로 실제 FK를 확인한다. GitHub에서는 PNG가 같은 브랜치에 있는지, 상대 경로와 파일명 대소문자가 일치하는지 확인한다. |
| `D4_db_migration_prep.md`가 미추적으로 표시됨 | 첨부 화면과 같은 상태다. 결과 파일만 지정해서 스테이징한다. |

### 작업 종료 및 재시작

실행 중인 FastAPI 서버는 터미널에서 `Ctrl+C`로 멈춘다. DBeaver에 미완료 트랜잭션이 있으면 의도에 맞게 커밋 또는 롤백하고 연결을 닫는다. 같은 프로젝트 폴더에서 MySQL을 정지한다.

```bash
docker compose ps mysql
docker compose stop mysql
docker compose ps -a mysql
```

마지막 명령에서 MySQL이 `Exited`인지 확인한다. 다른 컨테이너가 필요 없다면 Docker Desktop 메뉴에서 **Quit**할 수 있다. `stop`은 컨테이너와 데이터를 보존한다. `down`은 컨테이너와 네트워크를 제거하며, 기존 MySQL 데이터 재사용은 저장소 마운트 구성에 따라 달라진다. `down -v`는 Compose 관리 볼륨의 데이터를 삭제할 수 있으므로 종료에는 `stop`을 사용한다.

다음 작업을 시작할 때는 Docker Desktop을 열고 기존 프로젝트 설정으로 MySQL을 다시 올린다. 상태 확인 후 기존 리비전을 확인한다.

```bash
docker compose up -d mysql
docker compose ps mysql
uv run alembic current
uv run alembic check
```

## 6. 최종 작업 결과

- [x] MySQL Compose 실행, ORM 모델 5개 통합, 초기 마이그레이션 적용 및 검증 — 이전 대화 기록
- [x] DBeaver ERD 확인과 보고서 정리 — 이전 대화 기록
- [x] 보고서·ERD가 포함된 로컬 `day04` 동기화 — 터미널 첨부 화면
- [x] PR #16을 통해 원격 `main`에 최종 병합 — GitHub 첨부 화면
- [ ] 로컬 `main` 동기화와 GitHub ERD 렌더링 확인
- [ ] 제출 시 실제 보고서 파일명 사용 가능 여부 확인
- [ ] 작업 종료 시 MySQL 정지 여부 확인

## 7. 오늘의 학습 및 느낀 점

팀 DB 통합에서는 각 모델의 컬럼 정의뿐 아니라 모델 간 FK와 공용 메타데이터를 함께 검토해야 한다. 같은 리비전 파일을 팀에서 공유하면 각자 만든 로컬 DB에도 동일한 변경 순서를 적용할 수 있다. `current`로 적용 위치를 확인하고, `check`와 SQL·ERD로 실제 구조를 대조하는 과정을 팀의 검증 절차로 정리했다.

## 8. 참고 자료

- 구조 참고 — 첨부 `d3_leader_note.md`
- 작업 근거 — 「깃허브 PR 병합 과정 설명」 대화 및 2026.12.03 18:57:35, 19:01:26 첨부 화면
- [Docker Desktop Mac 설치](https://docs.docker.com/desktop/setup/install/mac-install/)
- [Docker Desktop Windows 설치](https://docs.docker.com/desktop/setup/install/windows-install/)
- [Alembic 자동 생성과 검증](https://alembic.sqlalchemy.org/en/latest/autogenerate.html)
- [DBeaver ERD 확인 및 내보내기](https://dbeaver.com/docs/dbeaver/ER-Diagrams/)
