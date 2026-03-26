from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

class BasePage:
    def __init__(self,driver):
        self.driver=driver
        self.wait=WebDriverWait(driver,10)

    def open(self,url:str): # typing(url:str) hints do NOT enforce types.
        self.driver.get(url)

    def find(self,locator:tuple): # type is not necessary/mandatory
        return self.wait.until(expected_conditions.presence_of_element_located(locator))

    def click(self,locator):
        self.wait.until(expected_conditions.element_to_be_clickable(locator)).click()

    def type(self,locator:tuple,text):
        self.find(locator).send_keys(text)

    def textOfElement(self,locator)->str: # return type HINT, says this method returns a string / not mandatory
        return self.find(locator).text.strip()

    def textCredentials(self,locator):
        return self.find(locator).text.split("\n")[1].strip()

    def isVisible(self,locator): return self.wait.until(expected_conditions.visibility_of_element_located(locator))