from selenium.webdriver.common.by import By
from pageObjects.checkout_confirmation import CheckOutConfirmation
from utils.browserutils import BrowserUtils

class ShopPage(BrowserUtils):
    def __init__(self, driver):
        super().__init__(driver)

        self.driver = driver
        self.shop_link = (By.XPATH, "//li[contains(.,'Shop')]")
        self.product_cards = (By.XPATH, "//div[@class='card h-100']")
        self.checkout_button = (By.XPATH, "//a[@class='nav-link btn btn-primary']")




    def add_product_to_cart(self,product_name):

        self.driver.find_element(*self.shop_link).click()
        all_phone = self.driver.find_elements(*self.product_cards)
        for phone in all_phone:
            phone_name = phone.find_element(By.XPATH, "div/h4/a").text
            if phone_name == product_name:
                phone.find_element(By.XPATH, "div/button").click()


    def go_to_cart(self):
        self.driver.find_element(*self.checkout_button).click()
        checkout_confirmation = CheckOutConfirmation(self.driver)
        return checkout_confirmation