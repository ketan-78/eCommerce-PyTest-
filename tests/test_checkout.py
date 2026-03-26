from pages.checkout_page import CheckoutPage
def testCheckout(item_in_cart,information):

    checkoutPage = CheckoutPage(item_in_cart)
    checkoutPage.checkout()
    # Filling the details
    checkoutPage.info(information["fname"],information["lname"],information["code"])