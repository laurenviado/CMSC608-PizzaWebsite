import flet as ft
from theme.app_colors import AppColors
from utils.order_status import get_auto_status, is_active_order
from utils.api import get as api_get


def current_orders_screen(page: ft.Page) -> ft.View:
    # orders_column = ft.Column(spacing=12)
    orders_grid = ft.ResponsiveRow(run_spacing=16, spacing=16)

    def open_order(order):
        page.current_order = order
        page.navigate("/order-tracking")


    def render_orders():
        orders_grid.controls.clear()

        try:
            all_orders = api_get("/orders")
        except Exception as ex:
            orders_grid.controls.append(
                ft.Text(f"Could not load orders: {ex}", color=AppColors.PRIMARY)
            )
            return

        active_orders = [order for order in all_orders if is_active_order(order)]

        if not active_orders:
            orders_grid.controls.append(
                ft.Text(
                    "No current orders.",
                    size=16,
                    color=AppColors.MUTED_TEXT,
                )
            )
            return

        for order in reversed(active_orders):
            status = get_auto_status(order)

            orders_grid.controls.append(
                ft.Container(
                    col={"xs": 12, "md": 6},
                    bgcolor=AppColors.SURFACE,
                    border=ft.border.all(1, AppColors.OUTLINE),
                    border_radius=16,
                    padding=16,
                    content=ft.Column(
                        spacing=8,
                        controls=[
                            ft.Row(
                                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                                controls=[
                                    ft.Text(
                                        f'Order #{order["order_id"]}',
                                        size=20,
                                        weight=ft.FontWeight.BOLD,
                                        color=AppColors.TEXT,
                                    ),
                                    ft.Text(
                                        status.replace("_", " ").title(),
                                        size=14,
                                        weight=ft.FontWeight.BOLD,
                                        color=AppColors.PRIMARY,
                                    ),
                                ],
                            ),
                            ft.Text(
                                f'Type: {order["order_type"].title()}',
                                size=14,
                                color=AppColors.MUTED_TEXT,
                            ),
                            ft.Text(
                                f'Total: ${order["total_amount"]:.2f}',
                                size=14,
                                color=AppColors.MUTED_TEXT,
                            ),
                            ft.Text(
                                f'Estimated Time: {order.get("estimated_time", "20-30 min")}',
                                size=14,
                                color=AppColors.MUTED_TEXT,
                            ),
                            ft.ElevatedButton(
                                "Track Order",
                                style=ft.ButtonStyle(
                                    bgcolor=AppColors.PRIMARY,
                                    color=AppColors.WHITE,
                                    shape=ft.RoundedRectangleBorder(radius=12),
                                ),
                                on_click=lambda e, selected_order=order: open_order(selected_order),
                            ),
                        ],
                    ),
                )
            )

    render_orders()

    return ft.View(
        route="/current-orders",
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
                                    "Current Orders",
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
                        orders_grid,
                    ],
                ),
            )
        ],
    )