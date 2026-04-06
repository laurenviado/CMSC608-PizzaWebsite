import flet as ft
import requests
from theme.app_colors import AppColors
from utils.api import post
from datetime import datetime

DELIVERY_FEE = 3.99
TAX_RATE = 0.06
DISCOUNT_RATE = 0.25


def checkout_screen(page: ft.Page) -> ft.View:
    if not hasattr(page, "orders"):
        page.orders = []

    name_field = ft.TextField(
        label="Full Name",
        border_radius=12,
        border_color=AppColors.OUTLINE,
        focused_border_color=AppColors.PRIMARY,
        bgcolor=AppColors.WHITE,
    )

    email_field = ft.TextField(
        label="Email",
        border_radius=12,
        border_color=AppColors.OUTLINE,
        focused_border_color=AppColors.PRIMARY,
        bgcolor=AppColors.WHITE,
    )

    phone_field = ft.TextField(
        label="Phone Number",
        border_radius=12,
        border_color=AppColors.OUTLINE,
        focused_border_color=AppColors.PRIMARY,
        bgcolor=AppColors.WHITE,
    )

    order_type_dropdown = ft.Dropdown(
        label="Order Type",
        value="pickup",
        options=[
            ft.dropdown.Option("pickup"),
            ft.dropdown.Option("delivery"),
        ],
        border_radius=12,
        border_color=AppColors.OUTLINE,
        focused_border_color=AppColors.PRIMARY,
        bgcolor=AppColors.WHITE,
    )

    address_section_label = ft.Text(
        "Delivery Address",
        size=16,
        weight=ft.FontWeight.BOLD,
        color=AppColors.MUTED_TEXT,
    )

    address_field = ft.TextField(
        label="Street Address",
        border_radius=12,
        border_color=AppColors.OUTLINE,
        focused_border_color=AppColors.PRIMARY,
        bgcolor=AppColors.WHITE,
    )

    city_field = ft.TextField(
        label="City",
        border_radius=12,
        border_color=AppColors.OUTLINE,
        focused_border_color=AppColors.PRIMARY,
        bgcolor=AppColors.WHITE,
    )

    state_field = ft.TextField(
        label="State",
        border_radius=12,
        border_color=AppColors.OUTLINE,
        focused_border_color=AppColors.PRIMARY,
        bgcolor=AppColors.WHITE,
    )

    zip_field = ft.TextField(
        label="ZIP Code",
        border_radius=12,
        border_color=AppColors.OUTLINE,
        focused_border_color=AppColors.PRIMARY,
        bgcolor=AppColors.WHITE,
    )

    message_text = ft.Text(
        "",
        size=14,
        color=AppColors.PRIMARY,
    )

    order_items_column = ft.Column(spacing=10)

    subtotal_text = ft.Text("", size=16, color=AppColors.TEXT)
    discount_text = ft.Text("", size=16, color=AppColors.TEXT)
    tax_text = ft.Text("", size=16, color=AppColors.TEXT)
    delivery_text = ft.Text("", size=16, color=AppColors.TEXT)
    total_text = ft.Text(
        "",
        size=20,
        weight=ft.FontWeight.BOLD,
        color=AppColors.PRIMARY,
    )

    def go_back(e):
        page.navigate("/cart")

    def render_order_items():
        order_items_column.controls.clear()

        if not page.cart_items:
            order_items_column.controls.append(
                ft.Text(
                    "Your cart is empty.",
                    size=16,
                    color=AppColors.MUTED_TEXT,
                )
            )
        else:
            for item in page.cart_items:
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
                                    controls=[
                                        ft.Text(
                                            item["pizza_name"],
                                            size=16,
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

    def update_totals():
        subtotal = sum(item["unit_price"] for item in page.cart_items)
        discount_amount = subtotal * DISCOUNT_RATE
        discounted_subtotal = subtotal - discount_amount
        tax = discounted_subtotal * TAX_RATE

        selected_order_type = (order_type_dropdown.value or "pickup").lower().strip()
        delivery_fee = DELIVERY_FEE if selected_order_type == "delivery" else 0

        total = discounted_subtotal + tax + delivery_fee

        subtotal_text.value = f"Subtotal: ${subtotal:.2f}"
        discount_text.value = f"Featured Offer (25% off): -${discount_amount:.2f}"
        tax_text.value = f"Tax: ${tax:.2f}"
        delivery_text.value = f"Delivery Fee: ${delivery_fee:.2f}"
        total_text.value = f"Total: ${total:.2f}"

    def update_order_type_state(e=None):
        is_delivery = (order_type_dropdown.value or "pickup").strip().lower() == "delivery"

        address_section_label.color = AppColors.TEXT if is_delivery else AppColors.MUTED_TEXT

        address_field.disabled = not is_delivery
        city_field.disabled = not is_delivery
        state_field.disabled = not is_delivery
        zip_field.disabled = not is_delivery

        update_totals()
        page.update()

    def place_order(e):
        if not page.cart_items:
            message_text.value = "Your cart is empty."
            page.update()
            return

        if not name_field.value or not email_field.value or not phone_field.value:
            message_text.value = "Please fill out name, email, and phone."
            page.update()
            return

        selected_order_type = (order_type_dropdown.value or "pickup").strip().lower()

        if selected_order_type == "delivery":
            if (
                not address_field.value
                or not city_field.value
                or not state_field.value
                or not zip_field.value
            ):
                message_text.value = "Please fill out the delivery address."
                page.update()
                return

        subtotal = sum(item["unit_price"] for item in page.cart_items)
        discount_amount = subtotal * DISCOUNT_RATE
        discounted_subtotal = subtotal - discount_amount
        tax_amount = discounted_subtotal * TAX_RATE
        delivery_fee = DELIVERY_FEE if selected_order_type == "delivery" else 0
        total_amount = discounted_subtotal + tax_amount + delivery_fee

        payload = {
            "customer_name": name_field.value,
            "email": email_field.value,
            "phone": phone_field.value,
            "order_type": selected_order_type,
            "address_street": address_field.value,
            "address_city": city_field.value,
            "address_zip": zip_field.value,
            "subtotal": subtotal,
            "discount_amount": discount_amount,
            "tax_amount": tax_amount,
            "delivery_fee": delivery_fee,
            "total_amount": total_amount,
            "items": [
                {
                    "pizza_name": item["pizza_name"],
                    "pizza_size": item["pizza_size"],
                    "unit_price": item["unit_price"],
                    "quantity": 1,
                    "special_instructions": item.get("special_instructions", ""),
                }
                for item in page.cart_items
            ],
        }

        try:
            order_data = post("/orders", payload)
            order_data["estimated_time"] = (
                "15-20 min" if selected_order_type == "pickup" else "25-35 min"
            )
            # items come back from the API; fall back to cart items if missing
            if not order_data.get("items"):
                order_data["items"] = [dict(i) for i in page.cart_items]

            page.current_order = order_data
            page.cart_items = []
            page.navigate("/order-tracking")
        except Exception as ex:
            message_text.value = f"Could not place order: {ex}"
            page.update()

    order_type_dropdown.on_change = update_order_type_state

    render_order_items()
    update_totals()

    return ft.View(
        route="/checkout",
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
                                    "Checkout",
                                    size=30,
                                    weight=ft.FontWeight.BOLD,
                                    color=AppColors.TEXT,
                                ),
                                ft.TextButton("Back to Cart", on_click=go_back),
                            ],
                        ),
                        ft.ResponsiveRow(
                            run_spacing=16,
                            spacing=16,
                            controls=[
                                ft.Container(
                                    col={"xs": 12, "md": 7},
                                    content=ft.Column(
                                        spacing=14,
                                        controls=[
                                            name_field,
                                            email_field,
                                            phone_field,
                                            order_type_dropdown,
                                            address_section_label,
                                            address_field,
                                            city_field,
                                            state_field,
                                            zip_field,
                                            message_text,
                                            ft.ElevatedButton(
                                                "Place Order",
                                                style=ft.ButtonStyle(
                                                    bgcolor=AppColors.PRIMARY,
                                                    color=AppColors.WHITE,
                                                    shape=ft.RoundedRectangleBorder(radius=12),
                                                ),
                                                on_click=place_order,
                                            ),
                                        ],
                                    ),
                                ),
                                ft.Container(
                                    col={"xs": 12, "md": 5},
                                    bgcolor=AppColors.SURFACE,
                                    border=ft.border.all(1, AppColors.OUTLINE),
                                    border_radius=18,
                                    padding=16,
                                    content=ft.Column(
                                        spacing=14,
                                        controls=[
                                            ft.Text(
                                                "Order Summary",
                                                size=22,
                                                weight=ft.FontWeight.BOLD,
                                                color=AppColors.TEXT,
                                            ),
                                            order_items_column,
                                            ft.Divider(),
                                            subtotal_text,
                                            discount_text,
                                            tax_text,
                                            delivery_text,
                                            total_text,
                                        ],
                                    ),
                                ),
                            ],
                        ),
                    ],
                ),
            )
        ],
    )