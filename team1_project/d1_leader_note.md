
# Day 1. Git & GitHub 팀 프로젝트 환경 구축

- 학습일: 2026.11.30
- 학습 주제: Git/GitHub를 활용한 팀 프로젝트 협업 환경 구축
- 팀 (팀명): 1조 (일조라도안보이면)
- 역할: 팀장
- 팀원: 권지수님, 김지혜님, 전신애님
- 프로젝트: AI Health Web Assignment

---

## 1. 학습 목표

- GitHub에 존재하는 프로젝트 템플릿을 로컬에 복제하기
- 로컬 저장소와 원격 저장소의 관계 이해하기
- 팀 프로젝트용 GitHub Repository 생성하기
- git remote를 활용하여 원격 저장소 연결 변경하기
- 팀원들에게 협업 권한 부여하기
- 프로젝트 파일 및 팀 규칙을 원격 저장소에 업로드하기

---

## 2. 로컬 프로젝트 폴더 생성

### 2.1 현재 작업 위치 확인

```bash
pwd
```

- pwd: Print Working Directory
- 현재 터미널에서 작업 중인 디렉터리의 경로를 출력한다.

### 2.2 상위 폴더로 이동

```bash
cd ..
```

- cd: Change Directory
- .. : 현재 디렉터리의 상위 디렉터리
- . : 현재 디렉터리
- ~ : 사용자의 홈 디렉터리

### 2.3 프로젝트 폴더 생성 및 이동

```bash
mkdir team1
cd team1
```

- mkdir: Make Directory
- 새로운 폴더를 생성하는 명령어이다.

오늘 생성한 프로젝트 폴더:

```text
~/Documents/OzWeb/team1
```

---

## 3. Git init과 Git clone

### 3.1 git init

```bash
git init
```

현재 폴더를 Git으로 관리할 수 있도록 초기화한다.

실행하면 숨김 폴더인 .git이 생성된다.

.git 폴더에는 Git의 커밋 기록, 브랜치 정보,
원격 저장소 설정 등 버전 관리에 필요한 정보가 저장된다.

### 3.2 git clone

```bash
git clone 원격저장소URL
```

이미 존재하는 Git 저장소를 로컬에 복제하는 명령어이다.

git clone을 실행하면 다음 작업이 자동으로 이루어진다.

1. 프로젝트 파일 복제
2. 기존 커밋 기록 복제
3. Git 저장소 초기화
4. 원격 저장소를 origin이라는 이름으로 등록

### 3.3 git init과 git clone의 차이

| 명령어 | 사용 목적 |
|---|---|
| git init | 새로운 Git 저장소를 만들 때 |
| git clone | 기존 Git 저장소를 가져올 때 |

기존 프로젝트를 clone할 경우 git init을 별도로 실행할 필요가 없다.

### 3.4 오늘 발생한 상황

처음에 team1 폴더를 생성한 후 git init을 실행했다.

그러나 이번 프로젝트는 기존 GitHub 템플릿을
clone하는 것이 목적이므로 git init은 불필요했다.

방금 생성한 빈 Git 저장소임을 확인한 후
다음 명령어로 초기화 정보를 제거할 수 있다.

```bash
rm -rf .git
```

주의:
이 명령어는 Git 관리 정보를 삭제한다.
기존 커밋 기록이 있는 프로젝트에서는 함부로 사용하면 안 된다.

---

## 4. GitHub 프로젝트 템플릿 가져오기

### 4.1 강의용 원격 저장소

```text
https://github.com/OZ-Coding-School/AH_web_development_assignment.git
```

### 4.2 Git clone 실행

```bash
git clone https://github.com/OZ-Coding-School/AH_web_development_assignment.git .
```

명령어 마지막의 점(.)은 현재 디렉터리에
프로젝트를 복제하겠다는 의미이다.

현재 디렉터리가 비어 있어야 정상적으로 실행할 수 있다.

### 4.3 점(.) 사용 여부에 따른 차이

점을 사용하지 않는 경우:

```text
team1/
└── AH_web_development_assignment/
    ├── .git/
    ├── app/
    └── README.md
```

점을 사용하는 경우:

```text
team1/
├── .git/
├── app/
└── README.md
```

오늘은 이미 team1 폴더를 생성했으므로
현재 폴더에 직접 clone하는 방식을 사용했다.

### 4.4 프로젝트 파일 구조

```text
team1/
├── alembic/
├── app/
├── static/
├── .env.example
├── .gitignore
├── alembic.ini
├── docker-compose.yml
├── pyproject.toml
├── README.md
└── uv.lock
```

오늘은 프로젝트 환경을 구축하는 단계이므로
각 파일의 세부 기능은 이후 학습할 예정이다.

---

## 5. GitHub 팀 Repository 생성

### 5.1 Repository 생성 목적

팀원들이 각자 작성한 코드를 하나의 공용 저장소에서
관리하고 공유하기 위해 팀 Repository를 생성한다.

오늘 생성한 Repository:

- Owner: moonjy613
- Repository: Oz_codingSchool
- Visibility: Public
- Default branch: main

Repository URL:

https://github.com/moonjy613/Oz_codingSchool

### 5.2 Public과 Private Repository

| 구분 | 설명 |
|---|---|
| Public | 누구나 저장소를 열람할 수 있음 |
| Private | 권한을 부여받은 사용자만 접근 가능 |

Public Repository라고 해서 모든 사용자가
코드를 수정하거나 push할 수 있는 것은 아니다.

Push하려면 해당 저장소에 대한 쓰기 권한이 필요하다.

---

## 6. 팀원 협업 권한 설정

### 6.1 Collaborator 등록 방법

GitHub Repository에서 다음 순서로 진행한다.

1. Settings 클릭
2. Collaborators 클릭
3. Add people 클릭
4. 팀원의 GitHub ID 검색
5. 초대 전송
6. 팀원이 초대 수락

### 6.2 Owner와 Collaborator

| 기능 | Owner | Collaborator |
|---|---|---|
| Clone | 가능 | 가능 |
| Pull | 가능 | 가능 |
| Push | 가능 | 가능 |
| Branch 생성 | 가능 | 가능 |
| Pull Request 생성 | 가능 | 가능 |
| Repository 설정 변경 | 가능 | 불가능 |
| 팀원 초대 및 삭제 | 가능 | 불가능 |

Push 및 Merge는 브랜치 보호 규칙에 따라 제한될 수 있다.

### 6.3 Collaborator와 Contributor의 차이

- Collaborator:
  Repository에 협업 권한을 부여받은 사용자

- Contributor:
  Repository에 커밋 등의 기여 기록이 있는 사용자

강의 자료에서는 Contributor 등록이라고 표현했지만,
실제 협업 권한을 부여하는 기능은 Collaborators이다.

팀원을 초대하더라도 GitHub의 Contributors 목록에
즉시 표시되는 것은 아니다.

### 6.4 Admin 권한

개인 계정 소유 Repository에서는 팀원에게
별도의 Admin 역할을 부여할 수 없다.

세부 역할 관리가 필요하다면 GitHub Organization을
사용할 수 있다.

이번 팀 프로젝트에서는 Collaborator 권한으로
일반적인 코드 협업을 진행할 수 있다.

---

## 7. git remote 추가하기 (핵심 학습)

### 7.1 Local Repository와 Remote Repository

Local Repository:
내 컴퓨터에 존재하는 Git 저장소

Remote Repository:
GitHub 등 외부 서버에 존재하는 Git 저장소

```text
Local Repository
        |
        | push / pull
        |
Remote Repository
```

git remote는 로컬 저장소에서 사용할
원격 저장소의 연결 정보를 관리하는 명령어이다.

### 7.2 origin이란?

origin은 원격 저장소 주소에 붙여 놓은 별명이다.

예를 들어 다음 GitHub 주소를

```text
https://github.com/moonjy613/Oz_codingSchool.git
```

origin이라는 이름으로 등록하면
이후 긴 URL 대신 origin을 사용할 수 있다.

origin은 Git에서 관례적으로 사용하는 이름이며
반드시 origin이어야 하는 것은 아니다.

### 7.3 왜 remote를 변경해야 하는가?

강의용 프로젝트를 git clone하면
강의용 Repository가 자동으로 origin으로 등록된다.

그러나 팀 프로젝트에서 작성한 코드는
강의용 Repository가 아닌 팀 Repository에 올려야 한다.

따라서 기존 origin의 연결 대상을 변경해야 한다.

변경 전:

```text
내 로컬 프로젝트
       |
     origin
       |
OZ 강의용 Repository
```

변경 후:

```text
내 로컬 프로젝트
       |
     origin
       |
우리 팀 Repository
```

### 7.4 기존 remote 확인

```bash
git remote -v
```

-v는 verbose의 약자로 상세 정보를 출력한다.

실행 결과:

```text
origin https://github.com/OZ-Coding-School/AH_web_development_assignment.git (fetch)
origin https://github.com/OZ-Coding-School/AH_web_development_assignment.git (push)
```

| 항목 | 의미 |
|---|---|
| origin | 원격 저장소의 별명 |
| URL | 원격 저장소의 실제 주소 |
| fetch | 데이터를 가져올 주소 |
| push | 데이터를 업로드할 주소 |

### 7.5 기존 remote 삭제

```bash
git remote remove origin
```

기존 원격 저장소의 연결 설정을 삭제한다.

삭제되는 것:

- origin 연결 정보
- 해당 remote의 추적 브랜치 및 관련 설정

삭제되지 않는 것:

- 로컬 프로젝트 파일
- 로컬 커밋 기록
- 로컬 main 브랜치
- GitHub에 존재하는 원격 저장소

### 7.6 새로운 remote 등록

```bash
git remote add origin https://github.com/moonjy613/Oz_codingSchool.git
```

명령어 구성:

| 구성 | 의미 |
|---|---|
| git | Git 명령어 사용 |
| remote | 원격 저장소 관리 |
| add | 새로운 연결 추가 |
| origin | 연결에 사용할 별명 |
| URL | 연결할 원격 저장소 주소 |

주의:
git remote add는 연결 정보만 등록한다.
프로젝트 파일을 업로드하는 명령어가 아니다.

### 7.7 연결 결과 확인

```bash
git remote -v
```

실행 결과:

```text
origin https://github.com/moonjy613/Oz_codingSchool.git (fetch)
origin https://github.com/moonjy613/Oz_codingSchool.git (push)
```

이제 로컬 프로젝트가 팀 Repository를
원격 저장소로 사용하도록 설정되었다.

### 7.8 추가 학습: remote 주소 변경

기존 remote를 삭제하고 다시 추가하는 대신
다음 명령어를 사용할 수도 있다.

```bash
git remote set-url origin 새로운_URL
```

오늘 강의에서는 remote 삭제와 추가를
각각 학습하기 위해 두 명령어를 사용했다.

### 7.9 remote 핵심 정리

| 명령어 | 기능 |
|---|---|
| git remote -v | 원격 저장소 연결 확인 |
| git remote remove origin | 기존 연결 삭제 |
| git remote add origin URL | 새로운 연결 등록 |
| git remote set-url origin URL | 기존 연결 주소 변경 |

---

## 8. 프로젝트 템플릿 최초 Push

### 8.1 현재 Git 상태 확인

```bash
git status
```

실행 결과:

```text
On branch main
nothing to commit, working tree clean
```

의미:

- 현재 main 브랜치에 위치하고 있다.
- 새로 커밋할 변경사항이 없다.
- 로컬 작업 파일에 미반영 변경사항이 없다.

### 8.2 원격 브랜치 확인

```bash
git ls-remote --heads origin
```

원격 저장소에 존재하는 브랜치를 확인한다.

오류 없이 아무 결과도 출력되지 않는다면
원격 저장소에 브랜치가 없는 상태이다.

### 8.3 최초 Push

```bash
git push -u origin main
```

| 구성 | 의미 |
|---|---|
| git push | 로컬 커밋을 원격 저장소에 업로드 |
| -u | Upstream 연결 설정 |
| origin | 업로드할 원격 저장소 |
| main | 업로드할 브랜치 |

이미 clone한 프로젝트에는 기존 커밋 기록이 있으므로
최초 템플릿 push를 위해 새로운 commit을 만들 필요는 없다.

### 8.4 Upstream이란?

로컬 브랜치가 기본적으로 추적할 원격 브랜치를
설정하는 기능이다.

```text
Local main
     |
     | upstream
     |
origin/main
```

-u 옵션으로 upstream을 설정하면
이후 다음과 같이 명령어를 간단하게 사용할 수 있다.

```bash
git push
git pull
```

### 8.5 최초 Push 성공 결과

```text
[new branch] main -> main
branch 'main' set up to track 'origin/main'.
```

GitHub에서도 다음 사항을 확인했다.

- main 브랜치 생성
- 프로젝트 템플릿 파일 업로드
- 기존 12개 커밋 기록 유지

---

## 9. 팀 규칙 작성

### 9.1 Markdown 파일 생성

팀 프로젝트를 진행하면서 팀원들이 지켜야 할
공통 규칙을 작성하였다.

프로젝트 루트에 docs 폴더를 생성하고
Markdown 파일을 작성하였다.

실제 작성한 파일:

```text
docs/D1_team_rules.md
```

과제에서 요구한 파일:

```text
docs/1일차_team_rules.md
```

파일명이 다르므로 과제 제출 전
파일명 변경이 허용되는지 확인할 필요가 있다.

### 9.2 작성한 팀 규칙

1. 코어 타임 준수
2. 1일 1커밋을 하려고 노력하기
3. 쿠션어 사용하기
4. 적극적으로 회의에 참여하기
5. 모르는 것을 부끄러워하지 않기
6. 업무 진행 상황을 투명하게 공유하기
7. 맡은 역할에 책임감 갖기
8. 건설적인 피드백 주고받기
9. 경쟁이 아닌 동반 성장 추구하기

### 9.3 Markdown 기본 문법

```markdown
# 제목
## 중제목
### 소제목

**굵은 글씨**

- 목록 항목

1. 순서가 있는 목록

`인라인 코드`
```

Markdown은 GitHub에서 자동으로 렌더링되므로
프로젝트 문서와 학습 노트를 작성할 때 유용하다.

---

## 10. Git add, commit, push

### 10.1 Git의 작업 흐름

```text
Working Directory
        |
        | git add
        v
Staging Area
        |
        | git commit
        v
Local Repository
        |
        | git push
        v
Remote Repository (GitHub)
```

### 10.2 Working Directory

실제로 코드를 작성하거나 파일을 수정하는 작업 공간이다.

VS Code에서 파일을 작성하고 저장하는 것은
Working Directory의 파일을 변경하는 것이다.

파일을 저장한다고 GitHub에 자동으로 올라가지는 않는다.

### 10.3 Staging Area

다음 커밋에 포함할 변경사항을 준비하는 공간이다.

### 10.4 git add

```bash
git add docs/D1_team_rules.md
```

작성한 팀 규칙 파일을 Staging Area에 추가한다.

특정 파일만 add하면 해당 파일의 변경사항만
다음 커밋에 포함하도록 준비할 수 있다.

전체 변경사항을 추가하는 명령어:

```bash
git add .
```

단, 협업 시 불필요한 파일까지 포함되지 않도록
git status로 먼저 확인하는 것이 좋다.

### 10.5 git status

```bash
git status
```

실행 결과:

```text
Changes to be committed:
    new file: docs/D1_team_rules.md
```

새로운 파일이 Staging Area에 추가되었음을 의미한다.

### 10.6 git commit

```bash
git commit -m "Created D1_team_rules.md"
```

Staging Area에 준비된 변경사항을
로컬 Git 저장소에 하나의 버전으로 기록한다.

-m 옵션은 커밋 메시지를 작성하는 옵션이다.

실제 생성된 커밋:

```text
[main cddbae8] Created D1_team_rules.md
1 file changed, 21 insertions(+)
```

이 시점에는 아직 GitHub에 업로드되지 않았다.

### 10.7 git push

```bash
git push origin main
```

로컬 저장소에 기록된 커밋을
팀 GitHub Repository에 업로드한다.

### 10.8 GitHub 반영 확인

GitHub에서 다음 내용을 확인했다.

- docs 폴더 생성
- D1_team_rules.md 작성 커밋 반영
- 최신 Commit ID: cddbae8
- Commit 개수: 12개에서 13개로 증가
- Commit 작성자: moonjy613

---

## 11. 오늘 발생한 오류 및 해결 방법

### 11.1 디렉터리 이동 오류

잘못 입력한 명령어:

```bash
cd ,,
```

오류 메시지:

```text
cd: no such file or directory: ,,
```

올바른 명령어:

```bash
cd ..
```

상위 디렉터리로 이동할 때는
쉼표가 아닌 마침표 두 개를 사용한다.

### 11.2 Git push 명령어 순서 오류

잘못 입력한 명령어:

```bash
git push main origin
```

오류 메시지:

```text
error: src refspec origin does not match any
error: failed to push some refs to 'main'
```

원인:

git push 명령어에서 원격 저장소 이름과
브랜치 이름의 순서를 반대로 입력하였다.

올바른 명령어 구조:

```bash
git push 원격저장소이름 브랜치이름
```

올바른 명령어:

```bash
git push origin main
```

origin은 원격 저장소의 이름이고
main은 브랜치의 이름이다.

| 구분 | 의미 |
|---|---|
| origin | 어느 저장소에? |
| main | 어느 브랜치를? |

이미 upstream이 설정되어 있으므로
다음 명령어도 사용할 수 있다.

```bash
git push
```

### 11.3 오류 해결 결과

```text
ffc81fa..cddbae8 main -> main
```

원격 main 브랜치에 새로운 커밋이
정상적으로 반영되었다.

Push 오류가 발생하더라도 기존 로컬 커밋이
자동으로 삭제되는 것은 아니다.

이번에는 명령어만 수정하여 다시 push하면 되었으며,
git add와 git commit을 반복할 필요가 없었다.

---

## 12. 팀원들의 로컬 환경 설정

### 12.1 아직 프로젝트를 Clone하지 않은 팀원

```bash
git clone https://github.com/moonjy613/Oz_codingSchool.git
```

팀 Repository를 직접 clone하면
origin이 자동으로 팀 Repository로 설정된다.

### 12.2 이미 강의용 템플릿을 Clone한 팀원

```bash
git remote set-url origin https://github.com/moonjy613/Oz_codingSchool.git

git remote -v
```

팀 Repository로 연결을 변경한다.

이후 로컬 변경사항이 없는지 확인한다.

```bash
git status
```

로컬 main 브랜치에서 다음 명령어를 실행한다.

```bash
git switch main
git fetch origin
git branch --set-upstream-to=origin/main main
git pull --ff-only
```

팀장이 업로드한 최신 프로젝트 파일과
팀 규칙을 로컬에 반영한다.

로컬에서 별도의 작업을 진행한 경우에는
변경사항과 브랜치 상태를 먼저 확인해야 한다.

### 12.3 Windows에서 Git 사용하기

Windows의 VS Code에서도 Git 명령어는 동일하다.

VS Code에서 Terminal을 열고 Git 설치 여부를 확인한다.

```powershell
git --version
```

Git이 설치되어 있다면 프로젝트를 저장할 폴더로 이동한다.

```powershell
cd ~
cd Documents
```

팀 Repository를 clone한다.

```powershell
git clone https://github.com/moonjy613/Oz_codingSchool.git
cd Oz_codingSchool
code .
```

Documents 폴더의 실제 위치는 Windows 설정에 따라
OneDrive 등의 다른 경로일 수 있다.

---

## 13. Git pull과 Git fetch의 차이

### git fetch

```bash
git fetch origin
```

원격 저장소의 새로운 커밋 및 브랜치 정보를 가져온다.

현재 작업 중인 브랜치에는 변경사항을
자동으로 통합하지 않는다.

### git pull

```bash
git pull origin main
```

원격 main 브랜치의 변경사항을 가져와
현재 로컬 브랜치에 통합한다.

일반적으로 fetch 후 merge를 수행하며,
Git 설정에 따라 rebase 방식으로 통합할 수도 있다.

### git pull --ff-only

```bash
git pull --ff-only
```

Fast-forward 방식으로 통합할 수 있을 때만
변경사항을 반영한다.

브랜치 기록이 서로 갈라져 있다면
자동으로 통합하지 않고 중단한다.

---

## 14. 향후 팀 협업 방식

다음 내용은 오늘 실습 이후 적용할 협업 방식의 예시이다.

팀원 모두가 main 브랜치에서 직접 작업하면
서로의 코드 변경사항이 충돌할 가능성이 있다.

따라서 각자의 작업 브랜치를 생성하고
기능 개발 후 Pull Request를 통해 통합하는 것이 좋다.

```text
main
 ├── feature/frontend
 ├── feature/backend
 └── feature/docs
```

### 작업 브랜치 생성 예시

```bash
git switch main
git pull --ff-only
git switch -c feature/frontend
```

### 작업 완료 후

```bash
git status
git add .
git commit -m "feat: implement frontend"
git push -u origin feature/frontend
```

이후 GitHub에서 Pull Request를 생성하고
팀원들과 코드 리뷰를 진행한 후 main에 통합한다.

---

## 15. Public Repository 사용 시 주의사항

Public Repository는 누구나 열람할 수 있으므로
다음과 같은 민감한 정보를 업로드하지 않도록 주의한다.

- API Key
- 비밀번호
- Access Token
- 실제 환자의 개인정보
- 데이터베이스 접속 정보
- 민감한 환경변수 파일(.env)

.gitignore를 활용하여 Git으로 관리하지 않을
파일을 지정할 수 있다.

.env.example에는 실제 비밀값이 아닌
환경변수의 예시와 이름만 작성한다.

---

## 16. 오늘 배운 주요 명령어 총정리

| 명령어 | 기능 |
|---|---|
| pwd | 현재 작업 위치 확인 |
| cd | 디렉터리 이동 |
| cd .. | 상위 디렉터리 이동 |
| mkdir | 새로운 디렉터리 생성 |
| ls -la | 숨김 파일을 포함한 파일 목록 확인 |
| git init | Git 저장소 초기화 |
| git clone URL | 기존 저장소 복제 |
| git status | 현재 Git 작업 상태 확인 |
| git remote -v | 원격 저장소 연결 확인 |
| git remote remove origin | 기존 원격 연결 삭제 |
| git remote add origin URL | 새로운 원격 연결 등록 |
| git remote set-url origin URL | 원격 저장소 주소 변경 |
| git ls-remote --heads origin | 원격 브랜치 확인 |
| git add 파일명 | 특정 변경사항을 Staging Area에 추가 |
| git add . | 현재 경로의 변경사항을 Staging Area에 추가 |
| git commit -m "메시지" | 로컬 저장소에 변경사항 기록 |
| git push -u origin main | 최초 Push 및 Upstream 설정 |
| git push origin main | 원격 main 브랜치에 커밋 업로드 |
| git fetch origin | 원격 변경사항 가져오기 |
| git pull origin main | 원격 변경사항 가져오기 및 통합 |
| git switch main | main 브랜치로 이동 |
| git switch -c 브랜치명 | 새로운 브랜치 생성 및 이동 |

---

## 17. 오늘의 과제 진행 현황

### Stage 1. 프로젝트 템플릿 가져오기

- [x] 로컬 프로젝트 폴더 생성
- [x] 강의용 프로젝트 템플릿 Clone
- [x] 기존 remote 확인
- [x] 기존 origin 삭제
- [x] 팀 Repository를 새로운 origin으로 등록
- [x] 원격 저장소 연결 확인

### Stage 2. GitHub Repository 생성하기

- [x] Public Repository 생성
- [ ] 모든 팀원의 Collaborator 등록 및 초대 수락 확인
- [x] main 브랜치에 템플릿 Push
- [x] GitHub 반영 확인

### Stage 3. 팀 규칙 작성하기

- [x] 팀 규칙 협의
- [x] docs 폴더 생성
- [x] 팀 규칙 Markdown 작성
- [x] Git add
- [x] Git commit
- [x] Git push
- [x] GitHub main 브랜치 반영 확인
- [ ] 과제에서 지정한 파일명과 일치하는지 확인

---

## 18. 오늘의 핵심 학습 내용

오늘은 다른 사람이 만든 GitHub 프로젝트를 가져와
우리 팀의 Repository에서 관리할 수 있도록 설정했다.

git clone은 프로젝트 파일뿐만 아니라
기존 Git 기록과 원격 저장소 연결 정보도 가져온다.

git remote는 파일을 직접 이동시키는 명령어가 아니라
어느 원격 저장소와 통신할지 설정하는 명령어이다.

origin은 원격 저장소의 별명이고,
main은 브랜치의 이름이다.

git add는 변경사항을 준비하고,
git commit은 로컬 저장소에 변경사항을 기록하며,
git push는 기록된 커밋을 GitHub에 업로드한다.

파일 저장, Git commit, Git push는
서로 다른 단계이다.

---

## 19. 최종 학습 흐름

```text
강의용 GitHub Repository
          |
          | git clone
          v
내 로컬 프로젝트
          |
          | git remote remove origin
          | git remote add origin URL
          v
팀 Repository 연결 설정
          |
          | git push -u origin main
          v
팀 GitHub Repository
          |
          | 팀 규칙 작성
          | git add
          | git commit
          | git push
          v
팀 Repository 업데이트
          |
          | 팀원 git pull
          v
팀원들의 로컬 프로젝트 동기화
```
