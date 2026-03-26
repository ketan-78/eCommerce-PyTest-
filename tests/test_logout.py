from pages.logout_page import LogoutPage

def testlogout(logged_in_user):
    logoffPage = LogoutPage(logged_in_user)
    logoffPage.logoff()