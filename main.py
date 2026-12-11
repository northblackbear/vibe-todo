import json
import os

from rich.console import Console
from rich.markup import escape
from rich.table import Table

FILE_NAME = "todos.json"

# rich로 터미널에 표와 색깔을 그려 주는 도구예요.
console = Console()


def load_todos():
    """todos.json 파일에서 할 일 목록을 불러와요. 파일이 없으면 빈 목록을 돌려줘요."""
    if not os.path.exists(FILE_NAME):
        return []

    with open(FILE_NAME, "r", encoding="utf-8") as file:
        todos = json.load(file)
    return todos


def save_todos(todos):
    """할 일 목록을 todos.json 파일에 저장해요."""
    with open(FILE_NAME, "w", encoding="utf-8") as file:
        json.dump(todos, file, ensure_ascii=False, indent=2)


def show_menu():
    """메뉴를 화면에 보여 줘요."""
    print()
    print("===== 할 일 관리 =====")
    print("1. 목록 보기")
    print("2. 추가")
    print("3. 완료")
    print("4. 삭제")
    print("5. 종료")
    print("6. 검색")


def show_todos(todos):
    """할 일 목록을 번호, 상태, 할 일 세 칸짜리 표로 보여 줘요."""
    if len(todos) == 0:
        print("할 일이 아직 없어요.")
        return

    table = Table(title="할 일 목록")
    table.add_column("번호")
    table.add_column("상태")
    table.add_column("할 일")

    number = 1
    for todo in todos:
        if todo["done"]:
            status = "[green]완료[/green]"
        else:
            status = "미완료"
        # escape()는 제목 속 [ ] 를 색깔 표시가 아닌 글자 그대로 보여 줘요.
        table.add_row(str(number), status, escape(todo["title"]))
        number = number + 1

    console.print(table)


def ask_number(todos):
    """번호를 입력받아요. 잘못된 번호면 -1을 돌려줘요."""
    text = input("번호를 입력하세요: ")
    if not text.isdigit():
        print("숫자로 입력해 주세요.")
        return -1

    number = int(text)
    if number < 1 or number > len(todos):
        print("목록에 없는 번호예요.")
        return -1

    return number


def add_todo(todos):
    """새 할 일을 목록에 넣어요."""
    title = input("할 일을 입력하세요: ").strip()
    if title == "":
        print("빈 제목은 넣을 수 없어요.")
        return

    todo = {"title": title, "done": False}
    todos.append(todo)
    save_todos(todos)
    print(f"'{title}'을(를) 추가했어요.")


def complete_todo(todos):
    """고른 할 일을 완료로 바꿔요."""
    if len(todos) == 0:
        print("완료할 할 일이 없어요.")
        return

    show_todos(todos)
    number = ask_number(todos)
    if number == -1:
        return

    todo = todos[number - 1]
    todo["done"] = True
    save_todos(todos)
    print(f"'{todo['title']}'을(를) 완료했어요. 잘했어요!")


def delete_todo(todos):
    """고른 할 일을 목록에서 지워요."""
    if len(todos) == 0:
        print("지울 할 일이 없어요.")
        return

    show_todos(todos)
    number = ask_number(todos)
    if number == -1:
        return

    todo = todos.pop(number - 1)
    save_todos(todos)
    print(f"'{todo['title']}'을(를) 지웠어요.")


def search_todos(todos):
    """검색어가 제목에 들어간 할 일만 표로 보여 줘요."""
    if len(todos) == 0:
        print("할 일이 아직 없어요.")
        return

    keyword = input("검색어를 입력하세요: ").strip()
    if keyword == "":
        print("빈 검색어로는 찾을 수 없어요.")
        return

    table = Table(title=f"'{escape(keyword)}' 검색 결과")
    table.add_column("번호")
    table.add_column("상태")
    table.add_column("할 일")

    # 번호는 전체 목록에서의 번호 그대로 보여 줘요. 그래야 완료나 삭제할 때 같은 번호를 쓸 수 있어요.
    number = 1
    found_count = 0
    for todo in todos:
        if keyword in todo["title"]:
            if todo["done"]:
                status = "[green]완료[/green]"
            else:
                status = "미완료"
            table.add_row(str(number), status, escape(todo["title"]))
            found_count = found_count + 1
        number = number + 1

    if found_count == 0:
        print(f"'{keyword}'이(가) 들어간 할 일이 없어요.")
        return

    console.print(table)
    print(f"{found_count}개를 찾았어요.")


def main():
    """5번(종료)을 고를 때까지 메뉴를 반복해요."""
    todos = load_todos()

    while True:
        show_menu()
        choice = input("메뉴 번호를 고르세요: ").strip()

        if choice == "1":
            show_todos(todos)
        elif choice == "2":
            add_todo(todos)
        elif choice == "3":
            complete_todo(todos)
        elif choice == "4":
            delete_todo(todos)
        elif choice == "5":
            print("프로그램을 끝낼게요. 안녕히 가세요!")
            break
        elif choice == "6":
            search_todos(todos)
        else:
            print("1부터 6 사이의 번호를 골라 주세요.")


if __name__ == "__main__":
    main()
