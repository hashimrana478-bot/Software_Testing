"""Page Object Model for the Product Catalog, Search & Filter page."""

from __future__ import annotations

from typing import List

import allure

from core.base_page import BasePage


class CatalogPage(BasePage):
    """Encapsulates interactions with the /catalog page."""

    URL_PATH = "/catalog"
    SEARCH_INPUT = "[data-testid='search-input']"
    CATEGORY_SELECT = "[data-testid='category-select']"
    SEARCH_BUTTON = "[data-testid='search-submit']"
    CLEAR_BUTTON = "[data-testid='clear-filters']"
    PRODUCT_CARD = "[data-testid='product-card']"
    PRODUCT_TITLE = "[data-testid='product-title']"
    EMPTY_STATE = "[data-testid='no-products-message']"
    CART_BADGE = "[data-testid='cart-count']"
    CART_LINK = "[data-testid='nav-cart']"

    @allure.step("Open Product Catalog page")
    def open(self) -> "CatalogPage":
        self.navigate(self.URL_PATH)
        return self

    @allure.step("Search catalog for '{query}' in category '{category}'")
    def search(self, query: str = "", category: str = "all") -> "CatalogPage":
        self.fill(self.SEARCH_INPUT, query, "Search input")
        if category:
            self.select_option(self.CATEGORY_SELECT, category, "Category filter")
        self.click(self.SEARCH_BUTTON, "Search button")
        return self

    @allure.step("Clear catalog search filters")
    def clear_filters(self) -> "CatalogPage":
        self.click(self.CLEAR_BUTTON, "Clear filters button")
        return self

    def get_product_titles(self) -> List[str]:
        titles = self.locator(self.PRODUCT_TITLE).all_inner_texts()
        return [t.strip() for t in titles if t.strip()]

    def get_product_count(self) -> int:
        return self.locator(self.PRODUCT_CARD).count()

    def get_empty_message(self) -> str:
        return self.get_text(self.EMPTY_STATE)

    @allure.step("Add product '{product_slug}' to cart")
    def add_product_to_cart(self, product_slug: str) -> "CatalogPage":
        selector = f"[data-testid='add-to-cart-{product_slug}']"
        self.click(selector, f"Add to Cart ({product_slug})")
        return self

    def get_cart_count(self) -> int:
        raw = self.get_text(self.CART_BADGE)
        return int(raw) if raw.isdigit() else 0

    @allure.step("Go to Shopping Cart")
    def go_to_cart(self) -> None:
        self.click(self.CART_LINK, "Shopping Cart nav link")
