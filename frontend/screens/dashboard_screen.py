import flet as ft
from theme.app_colors import AppColors
from utils.api import get as api_get
from utils.api import patch as api_patch


def dashboard_screen(page: ft.Page) -> ft.View:
    summary_column = ft.Column(spacing=16)
    recent_orders_column = ft.Column(spacing=12)
    error_text = ft.Text("", size=14, color=AppColors.PRIMARY)

    def load_dashboard():
        summary_column.controls.clear()
        recent_orders_column.controls.clear()

        try:
            data = api_get("/dashboard/summary")
        except Exception as ex:
            error_text.value = f"Could not load dashboard: {ex}"
            return

        # --- stat cards row ---
        stats = [
            ("Total Orders", str(data["total_orders"])),
            ("Total Revenue", f'${data["total_revenue"]:.2f}'),
            ("Active Orders", str(data["active_orders"])),
            ("Pickup", str(data["pickup_count"])),
            ("Delivery", str(data["delivery_count"])),
        ]

        stat_cards = [stat_card(label, value) for label, value in stats]
        summary_column.controls.append(
            ft.ResponsiveRow(run_spacing=12, spacing=12, controls=stat_cards)
        )

        # --- orders by status ---
        status_rows = []
        for status, count in data.get("orders_by_status", {}).items():
            status_rows.append(
                ft.Row(
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                    controls=[
                        ft.Text(
                            status.replace("_", " ").title(),
                            size=14,
                            color=AppColors.TEXT,
                        ),
                        ft.Text(
                            str(count),
                            size=14,
                            weight=ft.FontWeight.BOLD,
                            color=AppColors.PRIMARY,
                        ),
                    ],
                )
            )

        summary_column.controls.append(
            ft.Container(
                bgcolor=AppColors.SURFACE,
                border=ft.border.all(1, AppColors.OUTLINE),
                border_radius=18,
                padding=16,
                content=ft.Column(
                    spacing=10,
                    controls=[
                        ft.Text(
                            "Orders by Status",
                            size=18,
                            weight=ft.FontWeight.BOLD,
                            color=AppColors.TEXT,
                        ),
                        ft.Divider(),
                        *status_rows,
                    ],
                ),
            )
        )

        def update_status(order_id, new_status):
                try:
                    api_patch(f"/orders/{order_id}/status", {"order_status": new_status})
                    load_dashboard()
                    page.update()
                except Exception as e:
                    error_text.value = f"Failed to update: {e}"
                    page.update()


        # --- recent orders table ---
        recent_orders_column.controls.append(
            ft.Text(
                "Recent Orders",
                size=22,
                weight=ft.FontWeight.BOLD,
                color=AppColors.TEXT,
            )
        )

        for order in data.get("recent_orders", []):
            dropdown = ft.Dropdown(
                value=order["order_status"],
                width=160,
                options=[
                    ft.dropdown.Option("placed"),
                    ft.dropdown.Option("preparing"),
                    ft.dropdown.Option("ready"),
                    ft.dropdown.Option("out_for_delivery"),
                    ft.dropdown.Option("completed"),
                    ft.dropdown.Option("cancelled"),
                ],
            )

            dropdown.on_change = lambda e, oid=order["order_id"]: update_status(
                    oid, e.control.value
                )
            
            recent_orders_column.controls.append(
                ft.Container(
                    bgcolor=AppColors.SURFACE,
                    border=ft.border.all(1, AppColors.OUTLINE),
                    border_radius=14,
                    padding=14,
                    content=ft.Row(
                        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                        vertical_alignment=ft.CrossAxisAlignment.CENTER,
                        controls=[
                            ft.Column(
                                spacing=4,
                                expand=True,
                                controls=[
                                    ft.Text(
                                        f'#{order["order_id"]} — {order["customer_name"]}',
                                        size=15,
                                        weight=ft.FontWeight.BOLD,
                                        color=AppColors.TEXT,
                                    ),
                            ft.Row(
                                spacing=10,
                                controls=[
                                    ft.Text(
                                        order["order_type"].title(),
                                        size=13,
                                        color=AppColors.MUTED_TEXT,
                                    ),
                                    dropdown,
                                ],
                            ),
                                ],
                            ),
                            ft.Text(
                                f'${order["total_amount"]:.2f}',
                                size=16,
                                weight=ft.FontWeight.BOLD,
                                color=AppColors.PRIMARY,
                            ),
                        ],
                    ),
                )
            )


    def refresh(e):
        error_text.value = ""
        load_dashboard()
        page.update()

    load_dashboard()

    return ft.View(
        route="/dashboard",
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
                                    "Management Dashboard",
                                    size=28,
                                    weight=ft.FontWeight.BOLD,
                                    color=AppColors.TEXT,
                                ),
                                ft.Row(
                                    spacing=8,
                                    controls=[
                                        ft.OutlinedButton(
                                            "Refresh",
                                            style=ft.ButtonStyle(
                                                color=AppColors.PRIMARY,
                                                side=ft.BorderSide(1.5, AppColors.PRIMARY),
                                                shape=ft.RoundedRectangleBorder(radius=12),
                                            ),
                                            on_click=refresh,
                                        ),
                                        ft.TextButton(
                                            "Log Out",
                                            on_click=lambda e: page.navigate("/"),
                                        ),
                                    ],
                                ),
                            ],
                        ),
                        error_text,
                        summary_column,
                        recent_orders_column,
                    ],
                ),
            )
        ],
    )


def stat_card(label: str, value: str) -> ft.Container:
    return ft.Container(
        col={"xs": 6, "md": 4},
        bgcolor=AppColors.SURFACE,
        border=ft.border.all(1, AppColors.OUTLINE),
        border_radius=16,
        padding=16,
        content=ft.Column(
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=6,
            controls=[
                ft.Text(
                    value,
                    size=28,
                    weight=ft.FontWeight.BOLD,
                    color=AppColors.PRIMARY,
                    text_align=ft.TextAlign.CENTER,
                ),
                ft.Text(
                    label,
                    size=13,
                    color=AppColors.MUTED_TEXT,
                    text_align=ft.TextAlign.CENTER,
                ),
            ],
        ),
    )