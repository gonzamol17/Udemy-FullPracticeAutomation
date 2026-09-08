from selenium.webdriver import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class PopUpsLocators:
    alertPopUpBtn = (By.ID, "alert")
    confirmPopUpBtn = (By.ID, "confirm")
    confirmMsg = (By.ID, "confirmResult")
    promptBtn = (By.ID, "prompt")
    promptMsg = (By.ID, "promptResult")







class PopUpsPage:

    def __init__(self, driver):
        self.driver = driver


    def selectAlertPopUpBtn(self):
        self.driver.find_element(*PopUpsLocators.alertPopUpBtn).click()

    def selectConfirmPopUpBtn(self):
        self.driver.find_element(*PopUpsLocators.confirmPopUpBtn).click()

    def selectPromptPopUpBtn(self):
        self.driver.find_element(*PopUpsLocators.promptBtn).click()

    def returnAlertPopUpMsg(self):
        alert = self.driver.switch_to.alert
        message = alert.text
        alert.accept()
        return message

    def returnConfirmAcceptPopUpMsg(self):
        alert = self.driver.switch_to.alert
        alert.accept()
        return self.driver.find_element(*PopUpsLocators.confirmMsg).text

    def returnConfirmCancelPopUpMsg(self):
        alert = self.driver.switch_to.alert
        alert.dismiss()
        return self.driver.find_element(*PopUpsLocators.confirmMsg).text


    def returnPromptlPopUpMsg(self, name):
        alert = self.driver.switch_to.alert
        alert.send_keys(name)
        alert.accept()
        return self.driver.find_element(*PopUpsLocators.promptMsg).text



