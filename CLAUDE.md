# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## 이 폴더는 무엇인가요

코딩을 처음 배우는 사람이 파이썬을 연습하는 `vibe-coding/` 폴더 안의 하위 프로젝트예요. `uv`로 관리해요. 테스트와 린터(코드 검사 도구)는 없어요.

상위 폴더 `vibe-coding/`에는 `hello.py`, `game.py`, `quiz.py`, `main.py` 같은 연습용 파일이 따로 있어요. 이 프로젝트와는 연결되어 있지 않아요.

## 프로그램 기능

`uv run main.py`로 실행하면 메뉴가 나오고, 5번(종료)을 고를 때까지 반복해요. 메뉴에 없는 값을 넣으면 "1부터 5 사이의 번호를 골라 주세요."라고 알려 줘요.

1. 목록 보기: `show_todos()`가 `rich` 패키지로 번호, 상태, 할 일 세 칸짜리 표를 그려요. 완료된 할 일은 상태 칸의 "완료" 글자만 초록색(`[green]완료[/green]`)이에요. 제목은 `escape()`로 감싸서 `[ ]` 같은 글자도 그대로 보여요. 할 일이 없으면 "할 일이 아직 없어요."라고 말해요.
2. 추가: 제목을 입력받아 새 할 일을 넣어요. 빈 제목은 넣지 않아요.
3. 완료: 표를 보여 주고 번호를 입력받아 그 할 일을 완료로 바꿔요.
4. 삭제: 표를 보여 주고 번호를 입력받아 그 할 일을 지워요.
5. 종료

번호 입력은 `ask_number()`가 확인해요. 숫자가 아니거나 목록에 없는 번호면 -1을 돌려주고, 그러면 아무것도 바꾸지 않아요. 1번, 3번, 4번 모두 같은 `show_todos()` 표를 써요.

참고: 예전 버전은 완료된 줄 전체를 회색 배경(`style="white on grey50"`)으로 보여 줬지만, 지금은 "완료" 글자만 초록색이에요.

## 파일 구조

2026-12-11에 빈 폴더에서 `uv init --no-package`로 만들었어요.

- `main.py`: 프로그램 코드 전부가 여기 있어요. 함수: `load_todos`, `save_todos`, `show_menu`, `show_todos`, `ask_number`, `add_todo`, `complete_todo`, `delete_todo`, `main`.
- `todos.json`: 할 일 목록이 저장되는 파일이에요. 개인적인 할 일이 들어 있어서 `.gitignore`에 넣었어요 (git에 올리지 않아요).
- `pyproject.toml`, `uv.lock`: 프로젝트 정보와 설치한 패키지 목록이에요. 설치한 패키지는 `rich` 하나예요.
- `.python-version`: 파이썬 3.15를 써요.
- `README.md`: 비어 있어요.
- `.git`, `.gitignore`: `uv init`이 git 저장소도 함께 만들었어요. 아직 커밋은 없어요.

## 데이터 저장 방식 (todos.json)

할 일 하나는 `{"title": 제목, "done": 완료 여부}` 딕셔너리이고, 목록 전체를 리스트로 저장해요:

```json
[
  {"title": "장보기", "done": false},
  {"title": "숙제하기", "done": true}
]
```

- 시작할 때 `load_todos()`가 파일을 읽어요. 파일이 없으면 빈 목록으로 시작해요.
- 추가, 완료, 삭제를 할 때마다 `save_todos()`가 바로 저장해요. 한글이 그대로 보이게 `ensure_ascii=False`, `indent=2`, `encoding="utf-8"`을 써요.
- 파일 이름이 `"todos.json"`(폴더 없이 이름만)이라서, 명령을 실행한 폴더에서 파일을 찾아요. 그래서 꼭 `todo/` 폴더 안에서 실행해야 해요.

## 실행 방법

파이썬 실행은 `python` 대신 항상 `uv run`을 써요. 명령은 `todo/` 폴더 안에서 실행해요:

```powershell
uv run main.py
uv add <패키지이름>
```

## 지켜야 할 규칙

- 사용자는 코딩 초보자예요. 설명은 쉬운 한국어로 해요.
- 코드 주석, docstring, 화면에 출력하는 글은 **한국어**로, 친절하고 쉬운 말투로 써요.
- 패키지 설치는 `pip` 대신 `uv add`를 써요. 새 패키지를 설치하기 전에는 왜 필요한지 먼저 설명해요.
- `input()`으로 사용자 입력을 받는 프로그램은 Claude가 직접 실행하지 않아요. 사용자가 실행할 명령(예: `uv run main.py`)만 알려 줘요.
- 코드는 초보자 수준으로 유지해요. 반복문을 풀어서 쓰고, `count = count + 1` 같은 방식으로 쓰고, 한 줄 docstring이 달린 작은 함수로 나눠요 (상위 폴더의 `quiz.py` 참고). 사용자가 요청하지 않으면 클래스, 타입 힌트, 추가 라이브러리를 넣지 않아요.
- 사용자가 "이 폴더"라고 하면, `uv init` 같은 명령을 실행하거나 파일을 만들기 전에 상위 `vibe-coding/` 폴더인지 이 `todo/` 폴더인지 먼저 확인해요.
