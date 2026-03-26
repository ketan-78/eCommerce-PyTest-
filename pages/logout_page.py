from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class LogoutPage(BasePage):
    BURGER=(By.ID,"react-burger-menu-btn")
    LOGOUT=(By.ID,"logout_sidebar_link")

    def logoff(self):
        self.click(self.BURGER)
        self.find(self.LOGOUT)
        self.click(self.LOGOUT)