# vibe-todo

터미널에서 쓰는 간단한 할 일 관리 프로그램이에요. 파이썬을 처음 배우면서 만든 연습용 프로젝트예요.

할 일을 추가하고, 완료로 표시하고, 지우고, 검색할 수 있어요. 할 일 목록은 `todos.json` 파일에 저장되어서 프로그램을 껐다 켜도 그대로 남아 있어요.

## 기능

프로그램을 실행하면 메뉴가 나와요. 번호를 골라서 쓰면 돼요.

| 번호 | 메뉴 | 하는 일 |
|---|---|---|
| 1 | 목록 보기 | 할 일 전체를 번호, 상태, 할 일 세 칸짜리 표로 보여 줘요. 완료한 할 일은 "완료"가 초록색으로 보여요. |
| 2 | 추가 | 새 할 일을 넣어요. |
| 3 | 완료 | 번호를 골라 그 할 일을 완료로 바꿔요. |
| 4 | 삭제 | 번호를 골라 그 할 일을 지워요. |
| 5 | 종료 | 프로그램을 끝내요. |
| 6 | 검색 | 검색어를 넣으면 제목에 그 검색어가 들어간 할 일만 보여 줘요. |

검색 결과에 나오는 번호는 전체 목록의 번호와 같아요. 그래서 검색으로 찾은 번호를 3번(완료)이나 4번(삭제)에서 바로 쓸 수 있어요.

## 설치와 실행

이 프로젝트는 [uv](https://docs.astral.sh/uv/)로 관리해요. uv는 파이썬과 패키지를 대신 설치하고 실행해 주는 도구예요.

### 1. uv 설치하기

uv가 없다면 먼저 설치해요.

Windows (PowerShell):

```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

macOS, Linux:

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

### 2. 코드 내려받기

```bash
git clone https://github.com/northblackbear/vibe-todo.git
cd vibe-todo
```

### 3. 실행하기

```bash
uv run main.py
```

처음 실행하면 uv가 필요한 파이썬(3.15)과 `rich` 패키지를 알아서 설치한 다음 프로그램을 시작해요. 따로 설치 명령을 칠 필요가 없어요.

## 알아 둘 점

- 할 일은 명령을 실행한 폴더의 `todos.json`에 저장돼요. 꼭 `vibe-todo` 폴더 안에서 실행해 주세요.
- `todos.json`은 개인 할 일이 들어 있어서 git에 올리지 않아요 (`.gitignore`에 들어 있어요).
- 표와 색깔은 [rich](https://github.com/Textualize/rich) 패키지로 그려요.
