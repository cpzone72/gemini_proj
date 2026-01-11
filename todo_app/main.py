import typer
import sys
import os
from rich.console import Console
from rich.table import Table

# 상위 디렉토리를 sys.path에 추가하여 모듈을 찾을 수 있게 함
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from todo_app import database

app = typer.Typer()
console = Console()

@app.command()
def add(task: str, category: str = "General"):
    """새로운 할 일을 추가합니다."""
    database.add_todo(task, category)
    console.print(f"[bold green]할 일이 추가되었습니다:[/bold green] {task} ({category})")

@app.command()
def delete(index: int):
    """인덱스를 사용하여 할 일을 삭제합니다."""
    if database.delete_todo(index - 1): # User friendly index starts at 1
        console.print(f"[bold red]할 일 #{index}이(가) 삭제되었습니다.[/bold red]")
    else:
        console.print(f"[bold red]오류:[/bold red] 할 일 #{index}을(를) 찾을 수 없습니다.")

@app.command()
def complete(index: int):
    """할 일을 완료 상태로 변경합니다."""
    if database.complete_todo(index - 1): # User friendly index starts at 1
        console.print(f"[bold green]할 일 #{index} 완료![/bold green]")
    else:
        console.print(f"[bold red]오류:[/bold red] 할 일 #{index}을(를) 찾을 수 없습니다.")

@app.command()
def list():
    """모든 할 일 목록을 보여줍니다."""
    todos = database.get_todos()
    
    if not todos:
        console.print("[yellow]할 일 목록이 비어있습니다.[/yellow]")
        return

    table = Table(title="할 일 목록")
    table.add_column("No.", style="cyan", no_wrap=True)
    table.add_column("Task", style="magenta")
    table.add_column("Category", style="green")
    table.add_column("Status", style="yellow")

    for idx, todo in enumerate(todos, 1):
        status_color = "green" if todo["status"] == "Done" else "red"
        status_text = f"[{status_color}]{todo['status']}[/{status_color}]"
        
        # Strike-through for done tasks
        task_display = todo["task"]
        if todo["status"] == "Done":
            task_display = f"[strike]{task_display}[/strike]"

        table.add_row(str(idx), task_display, todo["category"], status_text)

    console.print(table)

if __name__ == "__main__":
    app()
