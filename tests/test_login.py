from pages.login_page import LoginPage

def testlogin(logged_in_user,base_url,credentials):
    loginPage = LoginPage(logged_in_user)

    # To laod the website
    loginPage.load(base_url["base_url"])

    # Logging in to the website
    loginPage.login(credentials["username"],credentials["password"])

    # assert "wrong url" in driver.current_url,"Login failed"
