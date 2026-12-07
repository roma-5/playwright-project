from playwright.sync_api import Page

from pages.Base_Page import BasePage


class Cart(BasePage):
    def __init__(self,page:Page):
        super().__init__(page)

    _cart= "#cart-total"
    _click_prod = ".fa.fa-shopping-cart"
    _txt_message = "#content > p"
    _remove = ".fa.fa-times-circle"
    _checkout = ".fa.fa-share"
    _cart_visible = "#cart-total"
    _view_cart = "#cart > ul > li:nth-child(2) > div > p > a:nth-child(1) > strong"
    _txt_center = "#cart > ul > li > p"
     _quantity_inputs = "input[name^='quantity']"
    _update_buttons = "button[data-original-title='Update']"
    _coupon_input = "#input-coupon"
    _coupon_button = "#button-coupon"
    _cart_alert = ".alert"
    _coupon = "a[href='#collapse-coupon']"



    def cart_visible(self):
        return self.is_visible(self._cart_visible)

    def open_cart(self):
        self.page.click(self._cart)

    def get_cart_message(self):
        return self.page.inner_text(self._txt_center)

    def remove_product(self):
        self.click(self._remove)

    def checkout(self):
        self.click(self._checkout)

    def view_cart(self):
        self.click(self._view_cart)

    def shopping_cart_message(self):
        return self.page.inner_text(self._txt_message)



    def update_product_quantity(self, quantity: int, index: int = 0):

        if quantity < 1:
            raise ValueError("Quantity must be at least 1")

        inputs = self.page.locator(self._quantity_inputs)

        if index < 0 or index >= inputs.count():
            raise IndexError("Cart item index is out of range")

        inputs.nth(index).fill(str(quantity))

        update_buttons = self.page.locator(self._update_buttons)
        update_buttons.nth(index).click()

        self.page.wait_for_load_state("domcontentloaded")

    def apply_coupon(self, coupon_code: str):

        if not coupon_code or not coupon_code.strip():
            raise ValueError("Coupon code cannot be empty")

        coupon_input = self.page.locator(self._coupon_input)

        if not coupon_input.is_visible():
            self.page.locator(
                self._coupon
            ).click()

            coupon_input.wait_for(state="visible")

        coupon_input.fill(coupon_code.strip())

        self.page.locator(self._coupon_button).click()

        alert = self.page.locator(self._cart_alert).first
        alert.wait_for(state="visible")

    def get_quantity(self):
        return self.page.locator(self._quantity_inputs).input_value()



