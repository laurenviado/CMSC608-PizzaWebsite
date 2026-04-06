import flet as ft
from theme.app_colors import AppColors
from utils.order_status import get_auto_status
from utils.api import post, get as api_get

def order_tracking_screen(page: ft.Page) -> ft.View:
    current_order = getattr(page, "current_order", None)

    if current_order:
        try:
            refreshed = api_get(f"/orders/{current_order['order_id']}")
            refreshed["estimated_time"] = current_order.get("estimated_time", "20-30 min")
            current_order = refreshed
        except Exception:
            pass  # fall back to the in-memory version

    if not current_order:
        return ft.View(
            route="/order-tracking",
            bgcolor=AppColors.BACKGROUND,
            controls=[
                ft.Container(
                    expand=True,
                    padding=20,
                    content=ft.Column(
                        alignment=ft.MainAxisAlignment.CENTER,
                        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                        controls=[
                            ft.Text(
                                "No active order found.",
                                size=22,
                                weight=ft.FontWeight.BOLD,
                                color=AppColors.TEXT,
                            ),
                            ft.ElevatedButton(
                                "Back to Home",
                                style=ft.ButtonStyle(
                                    bgcolor=AppColors.PRIMARY,
                                    color=AppColors.WHITE,
                                    shape=ft.RoundedRectangleBorder(radius=12),
                                ),
                                on_click=lambda e: page.navigate("/customer-home"),
                            ),
                        ],
                    ),
                )
            ],
        )

    order_type = current_order.get("order_type", "pickup").lower()
    current_status = get_auto_status(current_order)

    if order_type == "delivery":
        status_steps = ["placed", "preparing", "out_for_delivery", "delivered"]
    else:
        status_steps = ["placed", "preparing", "ready"]

    status_index = status_steps.index(current_status) if current_status in status_steps else 0

    order_items_column = ft.Column(spacing=12)

    for item in current_order.get("items", []):
        order_items_column.controls.append(
            ft.Container(
                bgcolor=AppColors.WHITE,
                border=ft.border.all(1, AppColors.OUTLINE),
                border_radius=12,
                padding=12,
                content=ft.Row(
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                    controls=[
                        ft.Column(
                            spacing=4,
                            expand=True,
                            controls=[
                                ft.Text(
                                    item["pizza_name"],
                                    size=18,
                                    weight=ft.FontWeight.BOLD,
                                    color=AppColors.TEXT,
                                ),
                                ft.Text(
                                    f'Size: {item["pizza_size"]}',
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
                        ft.Text(
                            f'${item["unit_price"]:.2f}',
                            size=16,
                            weight=ft.FontWeight.BOLD,
                            color=AppColors.PRIMARY,
                        ),
                    ],
                ),
            )
        )

    status_controls = []
    for i, step in enumerate(status_steps):
        active = i <= status_index
        status_controls.append(
            ft.Container(
                expand=True,
                padding=12,
                border_radius=12,
                bgcolor=AppColors.PRIMARY if active else AppColors.OUTLINE,
                content=ft.Text(
                    step.replace("_", " ").title(),
                    color=AppColors.WHITE if active else AppColors.TEXT,
                    size=14,
                    weight=ft.FontWeight.BOLD,
                    text_align=ft.TextAlign.CENTER,
                ),
            )
        )

    rating_dropdown = ft.Dropdown(
        label="Rating",
        value="5",
        options=[
            ft.dropdown.Option("5"),
            ft.dropdown.Option("4"),
            ft.dropdown.Option("3"),
            ft.dropdown.Option("2"),
            ft.dropdown.Option("1"),
        ],
        border_radius=12,
        border_color=AppColors.OUTLINE,
        focused_border_color=AppColors.PRIMARY,
        bgcolor=AppColors.WHITE,
    )

    comments_field = ft.TextField(
        label="Comments",
        hint_text="Tell us about your order...",
        multiline=True,
        min_lines=4,
        max_lines=6,
        border_radius=12,
        border_color=AppColors.OUTLINE,
        focused_border_color=AppColors.PRIMARY,
        bgcolor=AppColors.WHITE,
    )

    review_message = ft.Text("", size=14, color=AppColors.PRIMARY)

    def submit_review(e):
        if not comments_field.value.strip():
            review_message.value = "Please enter a comment before submitting."
            page.update()
            return

        payload = {
            "order_id": current_order["order_id"],
            "customer_name": current_order.get("customer_name", "Guest"),
            "rating": int(rating_dropdown.value),
            "feedback": comments_field.value.strip(),
        }

        try:
            post("/reviews", payload)
            review_message.value = "Thank you for your feedback!"
        except Exception as ex:
            review_message.value = f"Could not submit review: {ex}"

        page.update()

    return ft.View(
        route="/order-tracking",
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
                                    "Order Tracking",
                                    size=30,
                                    weight=ft.FontWeight.BOLD,
                                    color=AppColors.TEXT,
                                ),
                                ft.TextButton(
                                    "Home",
                                    on_click=lambda e: page.navigate("/customer-home"),
                                ),
                            ],
                        ),

                        ft.Container(
                            bgcolor=AppColors.SURFACE,
                            border=ft.border.all(1, AppColors.OUTLINE),
                            border_radius=18,
                            padding=16,
                            content=ft.Column(
                                spacing=14,
                                controls=[
                                    ft.Text(
                                        "Order Status",
                                        size=24,
                                        weight=ft.FontWeight.BOLD,
                                        color=AppColors.TEXT,
                                    ),
                                    ft.Row(
                                        spacing=12,
                                        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                                        controls=status_controls,
                                    ),
                                ],
                            ),
                        ),

                        ft.Container(
                            bgcolor=AppColors.SURFACE,
                            border=ft.border.all(1, AppColors.OUTLINE),
                            border_radius=18,
                            padding=16,
                            content=ft.Column(
                                spacing=18,
                                controls=[
                                    ft.Text(
                                        f'Order #{current_order["order_id"]}',
                                        size=24,
                                        weight=ft.FontWeight.BOLD,
                                        color=AppColors.TEXT,
                                    ),
                                    ft.Text(
                                        f'Order Type: {order_type.title()}',
                                        size=15,
                                        color=AppColors.MUTED_TEXT,
                                    ),
                                    ft.Text(
                                        f'Customer: {current_order["customer_name"]}',
                                        size=15,
                                        color=AppColors.MUTED_TEXT,
                                    ),
                                    ft.Text(
                                        f'Estimated Time: {current_order.get("estimated_time", "20-30 min")}',
                                        size=15,
                                        color=AppColors.MUTED_TEXT,
                                    ),
                                    ft.Divider(),
                                    ft.Text(
                                        "Order Items",
                                        size=22,
                                        weight=ft.FontWeight.BOLD,
                                        color=AppColors.TEXT,
                                    ),
                                    order_items_column,
                                    ft.Divider(),
                                    ft.Text(
                                        "Pricing",
                                        size=22,
                                        weight=ft.FontWeight.BOLD,
                                        color=AppColors.TEXT,
                                    ),
                                    ft.Text(
                                        f'Subtotal: ${current_order["subtotal"]:.2f}',
                                        color=AppColors.TEXT,
                                    ),
                                    ft.Text(
                                        f'Discount: -${current_order["discount_amount"]:.2f}',
                                        color=AppColors.TEXT,
                                    ),
                                    ft.Text(
                                        f'Tax: ${current_order["tax_amount"]:.2f}',
                                        color=AppColors.TEXT,
                                    ),
                                    ft.Text(
                                        f'Delivery Fee: ${current_order["delivery_fee"]:.2f}',
                                        color=AppColors.TEXT,
                                    ),
                                    ft.Text(
                                        f'Total: ${current_order["total_amount"]:.2f}',
                                        size=20,
                                        weight=ft.FontWeight.BOLD,
                                        color=AppColors.PRIMARY,
                                    ),
                                ],
                            ),
                        ),

                        ft.Container(
                            bgcolor=AppColors.SURFACE,
                            border=ft.border.all(1, AppColors.OUTLINE),
                            border_radius=18,
                            padding=16,
                            content=ft.Column(
                                spacing=14,
                                controls=[
                                    ft.Text(
                                        "Reviews & Feedback",
                                        size=22,
                                        weight=ft.FontWeight.BOLD,
                                        color=AppColors.TEXT,
                                    ),
                                    rating_dropdown,
                                    comments_field,
                                    review_message,
                                    ft.ElevatedButton(
                                        "Submit Review",
                                        style=ft.ButtonStyle(
                                            bgcolor=AppColors.PRIMARY,
                                            color=AppColors.WHITE,
                                            shape=ft.RoundedRectangleBorder(radius=12),
                                        ),
                                        on_click=submit_review,
                                    ),
                                ],
                            ),
                        ),
                    ],
                ),
            )
        ],
    )