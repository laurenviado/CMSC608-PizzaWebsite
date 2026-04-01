import flet as ft
from theme.app_colors import AppColors

MANAGER_USERNAME = "admin"
MANAGER_PASSWORD = "pizza123"


def management_login_screen(page: ft.Page) -> ft.View:
    message_text = ft.Text(
        "",
        size=13,
        color=AppColors.PRIMARY,
    )

    def clear_message(e):
        message_text.value = ""
        page.update()

    username_field = ft.TextField(
        label="Username",
        width=260,
        border_radius=12,
        bgcolor=AppColors.WHITE,
        color=AppColors.TEXT,
        border_color=AppColors.OUTLINE,
        focused_border_color=AppColors.PRIMARY,
        on_change=clear_message,
    )

    password_field = ft.TextField(
        label="Password",
        password=True,
        can_reveal_password=True,
        width=260,
        border_radius=12,
        bgcolor=AppColors.WHITE,
        color=AppColors.TEXT,
        border_color=AppColors.OUTLINE,
        focused_border_color=AppColors.PRIMARY,
        on_change=clear_message,
    )

    def handle_sign_in(e):
        if (
            username_field.value == MANAGER_USERNAME
            and password_field.value == MANAGER_PASSWORD
        ):
            message_text.value = "Login successful"
        else:
            message_text.value = "Invalid username or password"

        page.update()

    def go_back(e):
        page.navigate("/")

    return ft.View(
        route="/management-login",
        bgcolor=AppColors.BACKGROUND,
        controls=[
            ft.Container(
                expand=True,
                padding=40,
                content=ft.Column(
                    alignment=ft.MainAxisAlignment.CENTER,
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                    controls=[
                        ft.Text(
                            "Management Sign In",
                            size=32,
                            weight=ft.FontWeight.BOLD,
                            color=AppColors.TEXT,
                        ),
                        ft.Text(
                            "Access the restaurant dashboard",
                            size=16,
                            color=AppColors.MUTED_TEXT,
                        ),
                        ft.Container(height=24),
                        ft.Container(
                            width=360,
                            padding=30,
                            border_radius=24,
                            bgcolor=AppColors.SURFACE,
                            border=ft.border.all(1, AppColors.OUTLINE),
                            content=ft.Column(
                                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                                controls=[
                                    username_field,
                                    ft.Container(height=14),
                                    password_field,
                                    ft.Container(height=10),
                                    message_text,
                                    ft.Container(height=10),
                                    ft.ElevatedButton(
                                        "Sign In",
                                        width=260,
                                        height=48,
                                        style=ft.ButtonStyle(
                                            bgcolor=AppColors.PRIMARY,
                                            color=AppColors.WHITE,
                                            shape=ft.RoundedRectangleBorder(radius=12),
                                        ),
                                        on_click=handle_sign_in,
                                    ),
                                    ft.Container(height=12),
                                    ft.TextButton(
                                        "Back",
                                        on_click=go_back,
                                        style=ft.ButtonStyle(
                                            color=AppColors.PRIMARY,
                                        ),
                                    ),
                                ],
                            ),
                        ),
                    ],
                ),
            )
        ],
    )