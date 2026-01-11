import json
import os
from typing import List, Dict

# 데이터 파일을 현재 파일(database.py)이 있는 디렉토리에 저장
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_FILE = os.path.join(BASE_DIR, "todos.json")

def get_todos() -> List[Dict]:
    if not os.path.exists(DB_FILE):
        return []
    try:
        with open(DB_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except json.JSONDecodeError:
        return []

def save_todos(todos: List[Dict]):
    with open(DB_FILE, "w", encoding="utf-8") as f:
        json.dump(todos, f, indent=4, ensure_ascii=False)

def add_todo(task: str, category: str = "General"):
    todos = get_todos()
    new_todo = {"task": task, "category": category, "status": "Pending"}
    todos.append(new_todo)
    save_todos(todos)

def delete_todo(index: int) -> bool:
    todos = get_todos()
    if 0 <= index < len(todos):
        todos.pop(index)
        save_todos(todos)
        return True
    return False

def complete_todo(index: int) -> bool:
    todos = get_todos()
    if 0 <= index < len(todos):
        todos[index]["status"] = "Done"
        save_todos(todos)
        return True
    return False
