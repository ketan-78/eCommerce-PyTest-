from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class CheckoutPage(BasePage):
    FNAME=(By.ID,"first-name")
    LNAME=(By.ID,"last-name")
    POSTCODE=(By.ID,"postal-code")
    CONTINUE=(By.ID,"continue")
    CHECKOUT = (By.ID, "checkout")
    FINISH=(By.ID,"finish")

    def checkout(self):
        self.find(self.CHECKOUT)
        self.click(self.CHECKOUT)

    def info(self,fname,lanme,code):
        self.type(self.FNAME,fname)
        self.type(self.LNAME,lanme)
        self.type(self.POSTCODE,code)
        self.click(self.CONTINUE)
        self.find(self.FINISH)
        self.click(self.FINISH)
