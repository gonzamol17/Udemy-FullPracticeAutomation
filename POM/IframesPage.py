from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class IframesLocators:
    iframesTitle = (By.XPATH, "//h1[normalize-space()='Iframes']")
    iframe1 = (By.ID, "iframe-1")
    iframe1Headers = (By.CSS_SELECTOR, "a.navbar__link")
    iframe2 = (By.ID, "iframe-2")
    iframe2Headers = (By.CSS_SELECTOR, "#main_navbar>ul>li")







class IframesPage:

    def __init__(self, driver):
        self.driver = driver


    def showTitleIframes(self):
        return self.driver.find_element(*IframesLocators.iframesTitle).text

    def selectIframe1(self):
        ifra1 = self.driver.find_element(*IframesLocators.iframe1)
        self.driver.switch_to.frame(ifra1)

    def showIframe1Headers(self):
        print("Elementos del header del iframe 1")
        headers = self.driver.find_elements(*IframesLocators.iframe1Headers)
        for header in headers:
            print(header.text)

    def switchToDefaultContent(self):
        self.driver.switch_to.default_content()

    def selectIframe2(self):
        ifra2 = self.driver.find_element(*IframesLocators.iframe2)
        self.driver.switch_to.frame(ifra2)

    def showIframe2Headers(self):
        print("Elementos del header del iframe 2")
        headers = self.driver.find_elements(*IframesLocators.iframe2Headers)
        for header in headers:
            print(header.text)




