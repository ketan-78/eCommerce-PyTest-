from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class LoginPage(BasePage):
    USERNAME=(By.ID,"user-name")
    PASSWORD=(By.ID,"password")
    LOGIN_BUTTON=(By.ID,"login-button")

    def load(self,base_url):
        self.open(base_url)

    def login(self,username,password):
        self.type(self.USERNAME,username) # tuple, basically self.type(locator,text)
        self.type(self.PASSWORD,password)
        self.click(self.LOGIN_BUTTON)
