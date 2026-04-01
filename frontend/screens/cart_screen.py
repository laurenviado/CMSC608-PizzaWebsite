import flet as ft
from theme.app_colors import AppColors


def cart_screen(page: ft.Page) -> ft.View:
    cart_column = ft.Column(spacing=12)

    total_text = ft.Text(
        "",
        size=20,
        weight=ft.FontWeight.BOLD,
        color=AppColors.TEXT,
    )

    checkout_button = ft.ElevatedButton(
        "Proceed to Checkout",
        style=ft.ButtonStyle(
            bgcolor=AppColors.PRIMARY,
            color=AppColors.WHITE,
            shape=ft.RoundedRectangleBorder(radius=12),
        ),
    )

    def go_back(e):
        page.navigate("/menu")

    def open_checkout(e):
        if page.cart_items:
            page.navigate("/checkout")

    checkout_button.on_click = open_checkout

    def remove_item(index):
        if 0 <= index < len(page.cart_items):
            page.cart_items.pop(index)
            render_cart()
            page.update()

    def render_cart():
        cart_column.controls.clear()

        if not page.cart_items:
            cart_column.controls.append(
                ft.Text(
                    "Your cart is empty.",
                    size=16,
                    color=AppColors.MUTED_TEXT,
                )
            )
            checkout_button.disabled = True
        else:
            checkout_button.disabled = False

            for i, item in enumerate(page.cart_items):
                cart_column.controls.append(
                    ft.Container(
                        bgcolor=AppColors.SURFACE,
                        border=ft.border.all(1, AppColors.OUTLINE),
                        border_radius=16,
                        padding=14,
                        content=ft.Row(
                            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                            vertical_alignment=ft.CrossAxisAlignment.CENTER,
                            controls=[
                                ft.Column(
                                    spacing=4,
                                    controls=[
                                        ft.Text(
                                            item["pizza_name"],
                                            size=18,
                                            weight=ft.FontWeight.BOLD,
                                            color=AppColors.TEXT,
                                        ),
                                        ft.Text(
                                            f'{item["pizza_size"]} • ${item["unit_price"]:.2f}',
                                            size=14,
                                            color=AppColors.MUTED_TEXT,
                                        ),
                                        ft.Text(
                                            f'Instructions: {item.get("special_instructions", "") or "None"}',
                                            size=13,
                                            color=AppColors.MUTED_TEXT,
                                        ),
                                    ],
                                ),
                                ft.TextButton(
                                    "Remove",
                                    on_click=lambda e, idx=i: remove_item(idx),
                                ),
                            ],
                        ),
                    )
                )

        total = sum(item["unit_price"] for item in page.cart_items)
        total_text.value = f"Total: ${total:.2f}"

    render_cart()

    return ft.View(
        route="/cart",
        bgcolor=AppColors.BACKGROUND,
        controls=[
            ft.Container(
                expand=True,
                padding=20,
                content=ft.Column(
                    scroll=ft.ScrollMode.AUTO,
                    spacing=20,
                    controls=[
                        ft.Row(
                            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                            controls=[
                                ft.Text(
                                    "Your Cart",
                                    size=30,
                                    weight=ft.FontWeight.BOLD,
                                    color=AppColors.TEXT,
                                ),
                                ft.TextButton("Back to Menu", on_click=go_back),
                            ],
                        ),
                        cart_column,
                        ft.Container(height=8),
                        total_text,
                        checkout_button,
                    ],
                ),
            )
        ],
    )