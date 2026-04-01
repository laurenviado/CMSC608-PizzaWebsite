import flet as ft
from theme.app_colors import AppColors


def customer_home_screen(page: ft.Page) -> ft.View:
    sidebar_overlay = ft.Container(
        visible=False,
        expand=True,
        bgcolor="#00000066",
    )

    sidebar_panel = ft.Container(
        visible=False,
        width=260,
        bgcolor=AppColors.SURFACE,
        border=ft.border.all(1, AppColors.OUTLINE),
        padding=20,
        content=ft.Column(
            spacing=16,
            controls=[],
        ),
    )

    def hide_sidebar(e=None):
        sidebar_overlay.visible = False
        sidebar_panel.visible = False
        page.update()

    def show_sidebar(e):
        sidebar_overlay.visible = True
        sidebar_panel.visible = True
        page.update()

    def go_to_menu(e):
        hide_sidebar()
        page.navigate("/menu")

    def go_to_current_orders(e):
        hide_sidebar()
        page.navigate("/current-orders")

    def go_to_cart(e):
        hide_sidebar()
        page.navigate("/cart")

    def go_to_management(e):
        hide_sidebar()
        page.navigate("/management-login")

    def start_order(e):
        page.navigate("/menu")

    sidebar_overlay.on_click = hide_sidebar

    sidebar_panel.content.controls.extend([
        ft.Row(
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
            controls=[
                ft.Text(
                    "Navigate",
                    size=22,
                    weight=ft.FontWeight.BOLD,
                    color=AppColors.TEXT,
                ),
                ft.TextButton("Close", on_click=hide_sidebar),
            ],
        ),
        ft.Divider(),
        ft.ElevatedButton(
            "Menu",
            width=220,
            style=ft.ButtonStyle(
                bgcolor=AppColors.PRIMARY,
                color=AppColors.WHITE,
                shape=ft.RoundedRectangleBorder(radius=12),
            ),
            on_click=go_to_menu,
        ),
        ft.OutlinedButton(
            "View Current Orders",
            width=220,
            style=ft.ButtonStyle(
                color=AppColors.PRIMARY,
                side=ft.BorderSide(1.5, AppColors.PRIMARY),
                shape=ft.RoundedRectangleBorder(radius=12),
            ),
            on_click=go_to_current_orders,
        ),
        ft.OutlinedButton(
            "View Cart",
            width=220,
            style=ft.ButtonStyle(
                color=AppColors.PRIMARY,
                side=ft.BorderSide(1.5, AppColors.PRIMARY),
                shape=ft.RoundedRectangleBorder(radius=12),
            ),
            on_click=go_to_cart,
        ),
        ft.OutlinedButton(
            "Management Login",
            width=220,
            style=ft.ButtonStyle(
                color=AppColors.PRIMARY,
                side=ft.BorderSide(1.5, AppColors.PRIMARY),
                shape=ft.RoundedRectangleBorder(radius=12),
            ),
            on_click=go_to_management,
        ),
    ])

    main_content = ft.Container(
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
                            "Pizza Website",
                            size=26,
                            weight=ft.FontWeight.BOLD,
                            color=AppColors.TEXT,
                        ),
                        ft.TextButton("☰", on_click=show_sidebar),
                    ],
                ),

                ft.Container(
                    width=float("inf"),
                    height=280,
                    border_radius=20,
                    clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
                    content=ft.Image(
                        src="images/hero_pizza.jpg",
                        fit="cover",
                    ),
                ),

                ft.Container(height=10),

                ft.Column(
                    spacing=8,
                    controls=[
                        ft.Text(
                            "Hot, fresh, and ready when you are",
                            size=28,
                            weight=ft.FontWeight.BOLD,
                            color=AppColors.TEXT,
                        ),
                        ft.Text(
                            "Order your favorites for pickup or delivery.",
                            size=16,
                            color=AppColors.MUTED_TEXT,
                        ),
                    ],
                ),

                ft.Row(
                    alignment=ft.MainAxisAlignment.CENTER,
                    controls=[
                        ft.ElevatedButton(
                            "Start an Order",
                            width=260,
                            height=52,
                            style=ft.ButtonStyle(
                                bgcolor=AppColors.PRIMARY,
                                color=AppColors.WHITE,
                                shape=ft.RoundedRectangleBorder(radius=14),
                                elevation=4,
                            ),
                            on_click=start_order,
                        ),
                        ft.OutlinedButton(
                            "View Current Orders",
                            width=260,
                            height=52,
                            style=ft.ButtonStyle(
                                color=AppColors.PRIMARY,
                                side=ft.BorderSide(1.5, AppColors.PRIMARY),
                                shape=ft.RoundedRectangleBorder(radius=14),
                            ),
                            on_click=go_to_current_orders,
                        )
                    ],
                ),

                ft.Container(height=10),

                ft.Text(
                    "Featured Offers",
                    size=22,
                    weight=ft.FontWeight.BOLD,
                    color=AppColors.TEXT,
                ),

                ft.ResponsiveRow(
                    run_spacing=16,
                    spacing=16,
                    controls=[
                        promo_card(
                            "Limited Time Offer",
                            "Get 25% off your next pizza order.",
                            "images/promo_deal_1.jpg",
                            is_poster=True,
                        ),
                        promo_card(
                            "Fast Delivery",
                            "Hot pizza delivered to your door.",
                            "images/promo_deal_2.jpg",
                        ),
                        promo_card(
                            "Wood-Fired Quality",
                            "Authentic pizzas baked fresh in our ovens.",
                            "images/promo_deal_3.jpg",
                        ),
                    ],
                ),
            ],
        ),
    )

    return ft.View(
        route="/customer-home",
        bgcolor=AppColors.BACKGROUND,
        controls=[
            ft.Stack(
                expand=True,
                controls=[
                    main_content,
                    sidebar_overlay,
                    ft.Row(
                        alignment=ft.MainAxisAlignment.END,
                        controls=[sidebar_panel],
                    ),
                ],
            )
        ],
    )


def promo_card(title: str, subtitle: str, image_path: str, is_poster: bool = False) -> ft.Container:
    return ft.Container(
        col={"xs": 12, "sm": 6, "md": 4},
        bgcolor=AppColors.SURFACE,
        border=ft.border.all(1, AppColors.OUTLINE),
        border_radius=18,
        padding=12,
        content=ft.Column(
            spacing=10,
            tight=True,
            controls=[
                ft.Container(
                    padding=6,
                    border_radius=14,
                    clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
                    content=ft.Row(
                        alignment=ft.MainAxisAlignment.CENTER,
                        controls=[
                            ft.Image(
                                src=image_path,
                                height=220 if is_poster else 160,
                                fit="cover",
                            )
                        ],
                    ),
                ),
                ft.Text(
                    title,
                    size=18,
                    weight=ft.FontWeight.BOLD,
                    color=AppColors.TEXT,
                ),
                ft.Text(
                    subtitle,
                    size=14,
                    color=AppColors.MUTED_TEXT,
                ),
            ],
        ),
    )