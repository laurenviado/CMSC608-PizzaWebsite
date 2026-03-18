import flet as ft
import requests

API_URL = "http://127.0.0.1:8000"


def main(page: ft.Page) -> None:
    page.title = "Starter Flet App"
    page.padding = 20

    title = ft.Text("Starter Task App", size=28, weight=ft.FontWeight.BOLD)
    task_input = ft.TextField(label="New task", expand=True)
    task_list = ft.Column(spacing=10)
    status_text = ft.Text("")

    def load_tasks() -> None:
        task_list.controls.clear()
        try:
            response = requests.get(f"{API_URL}/tasks", timeout=5)
            response.raise_for_status()
            tasks = response.json()

            if not tasks:
                task_list.controls.append(ft.Text("No tasks yet."))
            else:
                for task in tasks:
                    check = "✅" if task.get("completed") else "⬜"
                    task_list.controls.append(ft.Text(f"{check} {task.get('title', '')}"))

            status_text.value = ""
        except Exception as exc:
            status_text.value = f"Could not load tasks: {exc}"
        page.update()

    def add_task(e) -> None:
        value = task_input.value.strip()
        if not value:
            status_text.value = "Please enter a task title."
            page.update()
            return

        try:
            response = requests.post(
                f"{API_URL}/tasks",
                json={"title": value, "completed": False},
                timeout=5,
            )
            response.raise_for_status()
            task_input.value = ""
            status_text.value = "Task added."
            load_tasks()
        except Exception as exc:
            status_text.value = f"Could not add task: {exc}"
            page.update()

    page.add(
        title,
        ft.Row([task_input, ft.ElevatedButton("Add", on_click=add_task)]),
        status_text,
        ft.Divider(),
        task_list,
    )

    load_tasks()


ft.app(target=main)
