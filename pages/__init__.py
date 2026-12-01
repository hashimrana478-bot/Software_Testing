"""Page Object Model exports."""

from pages.cart_checkout_page import CartCheckoutPage
from pages.catalog_page import CatalogPage
from pages.contact_page import ContactPage
from pages.login_page import LoginPage

__all__ = [
    "LoginPage",
    "CatalogPage",
    "CartCheckoutPage",
    "ContactPage",
]
