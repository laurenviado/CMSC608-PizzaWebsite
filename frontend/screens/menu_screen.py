import requests
import flet as ft
from theme.app_colors import AppColors


API_URL = "http://127.0.0.1:8000"


def menu_screen(page: ft.Page) -> ft.View:
    menu_items = []
    menu_grid = ft.ResponsiveRow(run_spacing=16, spacing=16)

    search_field = ft.TextField(
        hint_text="Search pizzas...",
        width=260,
        border_radius=12,
        border_color=AppColors.OUTLINE,
        focused_border_color=AppColors.PRIMARY,
        bgcolor=AppColors.WHITE,
    )

    category_dropdown = ft.Dropdown(
        width=180,
        border_radius=12,
        border_color=AppColors.OUTLINE,
        focused_border_color=AppColors.PRIMARY,
        bgcolor=AppColors.WHITE,
        value="All",
        options=[ft.dropdown.Option("All")],
    )

    def go_back(e):
        page.navigate("/customer-home")

    def open_cart(e):
        page.navigate("/cart")

    cart_button = ft.TextButton(
        "View Cart",
        on_click=open_cart,
    )

    cart_count_label = ft.Text(
        f"({len(page.cart_items)})",
        size=16,
        color=AppColors.TEXT,
    )

    def refresh_cart_button():
        cart_count_label.value = f"({len(page.cart_items)})"
        
    def add_to_cart(item):
        page.cart_items.append(item)
        refresh_cart_button()
        page.update()

    def load_menu():
        nonlocal menu_items
        try:
            response = requests.get(f"{API_URL}/menu")
            if response.ok:
                menu_items = response.json()
            else:
                menu_items = []
        except Exception:
            menu_items = []

    def render_menu():
        menu_grid.controls.clear()

        search_value = (search_field.value or "").lower().strip()
        selected_category = (category_dropdown.value or "All").strip()

        for item in menu_items:
            item_category = item.get("pizza_category", "").strip()

            matches_search = (
                search_value in item.get("pizza_name", "").lower()
                or search_value in item.get("pizza_ingredients", "").lower()
            )
            matches_category = (
                selected_category == "All"
                or item_category == selected_category
            )

            if matches_search and matches_category:
                menu_grid.controls.append(menu_card(page, item, add_to_cart))

    def apply_filters(e):
        render_menu()
        page.update()

    def clear_filters(e):
        search_field.value = ""
        category_dropdown.value = "All"
        render_menu()
        page.update()

    load_menu()

    categories = sorted(
        {
            item.get("pizza_category", "").strip()
            for item in menu_items
            if item.get("pizza_category", "").strip()
        }
    )
    category_dropdown.options = [ft.dropdown.Option("All")] + [
        ft.dropdown.Option(category) for category in categories
    ]
    category_dropdown.value = "All"

    render_menu()

    return ft.View(
        route="/menu",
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
                                    "Menu",
                                    size=30,
                                    weight=ft.FontWeight.BOLD,
                                    color=AppColors.TEXT,
                                ),
                                ft.Row(
                                    spacing=12,
                                    controls=[
                                        ft.Row(
                                            spacing=0,
                                            vertical_alignment=ft.CrossAxisAlignment.CENTER,
                                            controls=[
                                                cart_button,
                                                cart_count_label,
                                            ],
                                        ),
                                        ft.TextButton("Back", on_click=go_back),
                                    ],
                                ),
                            ],
                        ),
                        ft.Text(
                            "Pick your pizza and start building your order.",
                            size=16,
                            color=AppColors.MUTED_TEXT,
                        ),
                        ft.ResponsiveRow(
                            run_spacing=12,
                            spacing=12,
                            controls=[
                                ft.Container(
                                    col={"xs": 12, "md": 4},
                                    content=search_field,
                                ),
                                ft.Container(
                                    col={"xs": 12, "md": 3},
                                    content=category_dropdown,
                                ),
                                ft.Container(
                                    col={"xs": 12, "md": 3},
                                    content=ft.ElevatedButton(
                                        "Apply Filters",
                                        style=ft.ButtonStyle(
                                            bgcolor=AppColors.PRIMARY,
                                            color=AppColors.WHITE,
                                            shape=ft.RoundedRectangleBorder(radius=12),
                                        ),
                                        on_click=apply_filters,
                                    ),
                                ),
                                ft.Container(
                                    col={"xs": 12, "md": 2},
                                    content=ft.OutlinedButton(
                                        "Clear",
                                        style=ft.ButtonStyle(
                                            color=AppColors.PRIMARY,
                                            side=ft.BorderSide(1.5, AppColors.PRIMARY),
                                            shape=ft.RoundedRectangleBorder(radius=12),
                                        ),
                                        on_click=clear_filters,
                                    ),
                                ),
                            ],
                        ),
                        menu_grid,
                    ],
                ),
            )
        ],
    )


def menu_card(page, item, add_to_cart_callback):
    size_options = item["sizes"]
    default_size = size_options[0]["pizza_size"]
    default_price = size_options[0]["unit_price"]

    price_text = ft.Text(
        f"${default_price:.2f}",
        size=18,
        weight=ft.FontWeight.BOLD,
        color=AppColors.PRIMARY,
    )

    size_dropdown = ft.Dropdown(
        value=default_size,
        width=120,
        options=[
            ft.dropdown.Option(size["pizza_size"]) for size in size_options
        ],
    )

    def update_price(e):
        selected_size = size_dropdown.value
        selected = next(
            s for s in size_options if s["pizza_size"] == selected_size
        )
        price_text.value = f'${selected["unit_price"]:.2f}'
        page.update()

    size_dropdown.on_change = update_price

    def handle_add_to_cart(e):
        selected_size = size_dropdown.value
        selected = next(
            s for s in size_options if s["pizza_size"] == selected_size
        )

        cart_item = {
            "pizza_name": item["pizza_name"],
            "pizza_category": item["pizza_category"],
            "pizza_ingredients": item["pizza_ingredients"],
            "pizza_size": selected["pizza_size"],
            "unit_price": selected["unit_price"],
            "special_instructions": "",
        }

        add_to_cart_callback(cart_item)

    def fetch_review_summary(pizza_name):
        try:
            res = requests.get(
                f"http://127.0.0.1:8000/reviews/summary",
                params={"order_id": item["order_id"]},
            )
            data = res.json()
            if data:
                return data[0]["avg_rating"], data[0]["total_reviews"]
        except:
            pass

        return 0, 0
    
    avg_rating, total_reviews = fetch_review_summary(item["pizza_name"])

    return ft.Container(
        col={"xs": 12, "md": 4},
        bgcolor=AppColors.SURFACE,
        border=ft.border.all(1, AppColors.OUTLINE),
        border_radius=18,
        padding=16,
        content=ft.Stack(
            controls=[
                ft.Column(
                    spacing=10,
                    controls=[
                        ft.Text(
                            item["pizza_name"],
                            size=20,
                            weight=ft.FontWeight.BOLD,
                            color=AppColors.TEXT,
                        ),

                        ft.Text(
                            item["pizza_ingredients"],
                            size=14,
                            color=AppColors.MUTED_TEXT,
                        ),

                        # ⭐ 👇 REVIEW SECTION ADDED HERE
                        ft.Row(
                            spacing=6,
                            controls=[
                                ft.Icon(
                                    ft.Icons.STAR,
                                    color=AppColors.PRIMARY,
                                    size=16,
                                ),
                                ft.Text(
                                    f"{avg_rating:.1f}",
                                    size=14,
                                    weight=ft.FontWeight.BOLD,
                                    color=AppColors.TEXT,
                                ),
                                ft.Text(
                                    f"({total_reviews} reviews)",
                                    size=13,
                                    color=AppColors.MUTED_TEXT,
                                ),
                            ],
                        ),

                        ft.Row(
                            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                            vertical_alignment=ft.CrossAxisAlignment.CENTER,
                            controls=[
                                size_dropdown,
                                price_text,
                            ],
                        ),

                        ft.ElevatedButton(
                            "Add to Cart",
                            style=ft.ButtonStyle(
                                bgcolor=AppColors.PRIMARY,
                                color=AppColors.WHITE,
                                shape=ft.RoundedRectangleBorder(radius=12),
                            ),
                            on_click=handle_add_to_cart,
                        ),
                    ],
                ),

                ft.Container(
                    content=ft.Row(
                        alignment=ft.MainAxisAlignment.END,
                        controls=[
                            ft.Image(
                                src="https://images.unsplash.com/photo-1628840042765-356cda07504e",
                                width=43,
                                height=43,
                                fit="cover",
                                border_radius=30,
                            )
                        ],
                    ),
                ),
            ],
        )
    )