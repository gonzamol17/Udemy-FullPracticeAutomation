from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class JavaScriptDelayLocators:
    javaScriptDelayTitle = (By.XPATH, "//h1[normalize-space()='JavaScript Delays']")
    startBtn = (By.ID, "start")
    litoffMsg = (By.CSS_SELECTOR, "div#delay")






class JavaScriptDelayPage:

    def __init__(self, driver):
        self.driver = driver


    def showTitleJavaScriptDelay(self):
        return self.driver.find_element(*JavaScriptDelayLocators.javaScriptDelayTitle).text

    def selectStartBtn(self):
        self.driver.find_element(*JavaScriptDelayLocators.startBtn).click()

    def verifyLitoffMsg(self):
        WebDriverWait(self.driver, 11).until(
            EC.text_to_be_present_in_element(JavaScriptDelayLocators.litoffMsg, "Liftoff!"))
        return self.driver.find_element(*JavaScriptDelayLocators.litoffMsg).text





