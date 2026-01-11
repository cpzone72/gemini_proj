# Gemini Project

이 프로젝트는 간단한 CLI 투두 앱(Todo App)과 몇 가지 유틸리티 스크립트를 포함하고 있습니다.

## 프로젝트 구성

*   **todo_app/**: `Typer`와 `Rich` 라이브러리를 사용한 CLI 기반의 할 일 관리 애플리케이션입니다.
*   **square.py**: 입력된 숫자의 제곱을 계산하는 스크립트입니다.
*   **sum.py**: 두 숫자의 합을 계산하는 스크립트입니다.

## 설치

필요한 라이브러리를 설치합니다:

```bash
pip install -r requirements.txt
```

## 사용 방법

### 1. Todo App

할 일 목록 애플리케이션을 실행하는 방법입니다.

*   **할 일 추가**:
    ```bash
    python todo_app/main.py add "할 일 내용" --category "카테고리"
    ```
*   **목록 조회**:
    ```bash
    python todo_app/main.py list
    ```
*   **할 일 완료**:
    ```bash
    python todo_app/main.py complete <할 일 번호>
    ```
*   **할 일 삭제**:
    ```bash
    python todo_app/main.py delete <할 일 번호>
    ```

### 2. 유틸리티 스크립트

*   **제곱 계산**:
    ```bash
    python square.py
    ```
*   **합계 계산**:
    ```bash
    python sum.py
    ```
