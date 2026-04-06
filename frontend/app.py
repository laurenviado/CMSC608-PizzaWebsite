import os
import flet as ft

from screens.launch_screen import launch_screen
from screens.management_login_screen import management_login_screen
from screens.customer_home_screen import customer_home_screen
from screens.menu_screen import menu_screen
from screens.cart_screen import cart_screen
from screens.checkout_screen import checkout_screen
from screens.order_tracking_screen import order_tracking_screen
from screens.current_orders_screen import current_orders_screen
from screens.dashboard_screen import dashboard_screen
from theme.app_colors import AppColors

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
ASSETS_DIR = os.path.join(BASE_DIR, "assets")


def main(page: ft.Page):
    page.title = "Pizza Website"
    page.window_width = 400
    page.window_height = 800
    page.padding = 0
    page.bgcolor = AppColors.BACKGROUND
    page.theme_mode = ft.ThemeMode.LIGHT

    if not hasattr(page, "cart_items"):
        page.cart_items = []

    if not hasattr(page, "current_route"):
        page.current_route = "/"

    content_container = ft.Container(expand=True)

    def render_route():
        route = page.current_route

        if route == "/":
            view = launch_screen(page)
        elif route == "/management-login":
            view = management_login_screen(page)
        elif route == "/customer-home":
            view = customer_home_screen(page)
        elif route == "/menu":
            view = menu_screen(page)
        elif route == "/cart":
            view = cart_screen(page)
        elif route == "/checkout":
            view = checkout_screen(page)
        elif route == "/order-tracking":
            view = order_tracking_screen(page)
        elif route == "/current-orders":
            view = current_orders_screen(page)
        elif route == "/dashboard":
            view = dashboard_screen(page)
        else:
            view = launch_screen(page)

        content_container.content = ft.Column(
            expand=True,
            controls=view.controls
        )
        page.update()

    def navigate(route: str):
        page.current_route = route
        render_route()

    page.navigate = navigate

    page.add(content_container)
    render_route()


ft.app(target=main, assets_dir=ASSETS_DIR)