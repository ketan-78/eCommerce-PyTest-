from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.checkout_page import CheckoutPage
from pages.logout_page import LogoutPage

def testE2E(driver,logged_in_user,credentials,information,item_in_cart,base_url):
    loginPage = LoginPage(logged_in_user)
    loginPage.load(base_url["base_url"])
    loginPage.login(credentials["username"], credentials["password"])

    inventoryPage = InventoryPage(logged_in_user)
    inventoryPage.itemSeletion()
    inventoryPage.itemCheck()

    checkoutPage = CheckoutPage(item_in_cart)
    checkoutPage.checkout()
    checkoutPage.info(information["fname"], information["lname"], information["code"])

    logoffPage = LogoutPage(logged_in_user)
    logoffPage.logoff()

