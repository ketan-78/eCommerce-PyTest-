from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class InventoryPage(BasePage):
    ITEM1=(By.CSS_SELECTOR,"[id*='backpack']")
    ITEM2=(By.CSS_SELECTOR,"[id*='fleece-jacket']")
    CART=(By.CSS_SELECTOR,".shopping_cart_link")

    def itemSeletion(self):
        self.find(self.ITEM1)
        self.click(self.ITEM1)

        self.find(self.ITEM2)
        self.click(self.ITEM2)

    def itemCheck(self):
        self.click(self.CART)


