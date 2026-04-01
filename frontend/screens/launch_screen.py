import flet as ft
from theme.app_colors import AppColors


def launch_screen(page: ft.Page) -> ft.View:
    def open_management(e):
        page.navigate("/management-login")

    def open_customer(e):
        page.navigate("/customer-home")

    return ft.View(
        route="/",
        bgcolor=AppColors.BACKGROUND,
        controls=[
            ft.Container(
                expand=True,
                padding=40,
                content=ft.Column(
                    alignment=ft.MainAxisAlignment.CENTER,
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                    controls=[
                        ft.Container(
                            width=110,
                            height=110,
                            border_radius=55,
                            bgcolor=AppColors.PRIMARY,
                            content=ft.Column(
                                alignment=ft.MainAxisAlignment.CENTER,
                                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                                controls=[
                                    ft.Text("🍕", size=42)
                                ],
                            ),
                        ),
                        ft.Container(height=20),
                        ft.Text(
                            "Pizza Website",
                            size=34,
                            weight=ft.FontWeight.BOLD,
                            color=AppColors.TEXT,
                        ),
                        ft.Text(
                            "Fresh pizza, simple ordering",
                            size=16,
                            color=AppColors.MUTED_TEXT,
                        ),
                        ft.Container(height=36),
                        ft.Container(
                            width=360,
                            padding=30,
                            border_radius=24,
                            bgcolor=AppColors.SURFACE,
                            border=ft.border.all(1, AppColors.OUTLINE),
                            content=ft.Column(
                                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                                tight=True,
                                controls=[
                                    ft.Text(
                                        "Choose how you want to continue",
                                        size=18,
                                        weight=ft.FontWeight.W_500,
                                        color=AppColors.TEXT,
                                    ),
                                    ft.Container(height=24),
                                    ft.ElevatedButton(
                                        "Sign in as Management",
                                        width=240,
                                        height=48,
                                        style=ft.ButtonStyle(
                                            bgcolor=AppColors.PRIMARY,
                                            color=AppColors.WHITE,
                                            shape=ft.RoundedRectangleBorder(radius=12),
                                        ),
                                        on_click=open_management,
                                    ),
                                    ft.Container(height=12),
                                    ft.OutlinedButton(
                                        "Continue as Customer",
                                        width=240,
                                        height=48,
                                        style=ft.ButtonStyle(
                                            color=AppColors.PRIMARY,
                                            side=ft.BorderSide(1.5, AppColors.PRIMARY),
                                            shape=ft.RoundedRectangleBorder(radius=12),
                                        ),
                                        on_click=open_customer,
                                    ),
                                ],
                            ),
                        ),
                    ],
                ),
            )
        ],
    )