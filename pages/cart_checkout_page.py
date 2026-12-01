"""Page Object Model for Shopping Cart and Checkout pages."""

from __future__ import annotations

from typing import List

import allure

from core.base_page import BasePage


class CartCheckoutPage(BasePage):
    """Encapsulates interactions with /cart and /checkout flows."""

    CART_PATH = "/cart"
    CHECKOUT_PATH = "/checkout"

    CART_ITEM = "[data-testid='cart-item']"
    CART_ITEM_NAME = "[data-testid='cart-item-name']"
    CART_TOTAL = "[data-testid='cart-total']"
    EMPTY_CART_MSG = "[data-testid='empty-cart-message']"
    PROCEED_CHECKOUT_BTN = "[data-testid='proceed-checkout']"

    FULL_NAME_INPUT = "[data-testid='checkout-name']"
    EMAIL_INPUT = "[data-testid='checkout-email']"
    ADDRESS_INPUT = "[data-testid='checkout-address']"
    CITY_INPUT = "[data-testid='checkout-city']"
    POSTAL_INPUT = "[data-testid='checkout-postal']"
    PAYMENT_SELECT = "[data-testid='checkout-payment']"
    PLACE_ORDER_BTN = "[data-testid='place-order-btn']"

    CHECKOUT_ERROR = "[data-testid='checkout-error']"
    ORDER_CONFIRMATION = "[data-testid='order-confirmation']"
    ORDER_ID = "[data-testid='order-id']"

    @allure.step("Open Shopping Cart page")
    def open_cart(self) -> "CartCheckoutPage":
        self.navigate(self.CART_PATH)
        return self

    def get_cart_item_names(self) -> List[str]:
        return [n.strip() for n in self.locator(self.CART_ITEM_NAME).all_inner_texts() if n.strip()]

    def get_cart_total(self) -> str:
        return self.get_text(self.CART_TOTAL)

    @allure.step("Remove item '{product_slug}' from cart")
    def remove_item(self, product_slug: str) -> "CartCheckoutPage":
        self.click(f"[data-testid='remove-item-{product_slug}']", f"Remove {product_slug}")
        return self

    @allure.step("Proceed to Checkout")
    def proceed_to_checkout(self) -> "CartCheckoutPage":
        self.click(self.PROCEED_CHECKOUT_BTN, "Proceed to Checkout button")
        return self

    @allure.step("Submit checkout form for '{full_name}'")
    def submit_checkout(
        self,
        full_name: str,
        email: str,
        address: str,
        city: str,
        postal_code: str,
        payment_method: str = "credit_card",
    ) -> "CartCheckoutPage":
        self.fill(self.FULL_NAME_INPUT, full_name, "Full Name")
        self.fill(self.EMAIL_INPUT, email, "Email")
        self.fill(self.ADDRESS_INPUT, address, "Street Address")
        self.fill(self.CITY_INPUT, city, "City")
        self.fill(self.POSTAL_INPUT, postal_code, "Postal Code")
        self.select_option(self.PAYMENT_SELECT, payment_method, "Payment Method")
        self.click(self.PLACE_ORDER_BTN, "Place Order button")
        return self

    def is_order_confirmed(self) -> bool:
        return self.is_visible(self.ORDER_CONFIRMATION)

    def get_order_id(self) -> str:
        return self.get_text(self.ORDER_ID)

    def get_checkout_error(self) -> str:
        return self.get_text(self.CHECKOUT_ERROR)
