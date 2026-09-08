import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class FormFieldsLocators:
    submitBtn = (By.ID, "submit-btn")
    redWarningMsg = (By.CSS_SELECTOR, "p.red_txt")
    fieldName = (By.ID, "name-input")
    allTheCheckboxes = (By.XPATH, "//input[contains(@type, 'checkbox')]")
    radioButtonList = (By.XPATH, "//input[@name='fav_color']")
    dropdownAutomation = (By.ID, "automation")
    listOptionsDropdown = (By.XPATH, "//option[contains(@data-cy, 'automation')]")
    emailField = (By.ID, "email")
    formCompleted = (By.ID, "contact-form-1103")
    textBoxMessage = (By.ID, "message")
    passwordField = (By.CSS_SELECTOR, "input[type='password']")
    listAutomationTools = (By.XPATH, "//label[normalize-space()='Automation tools']/following-sibling::ul/li")




class FormFieldsPage:

    def __init__(self, driver):
        self.driver = driver


    def selectSubmitBtn(self):
        element = WebDriverWait(self.driver, 4).until(
            EC.element_to_be_clickable(FormFieldsLocators.submitBtn)
        )
        self.driver.execute_script("arguments[0].scrollIntoView({block:'center'});", element)
        time.sleep(1)
        element.click()

    def showRedWarningMsg(self):
        return self.driver.find_element(*FormFieldsLocators.redWarningMsg).text

    def completeNameAndPassword(self, name, password):
        self.driver.find_element(*FormFieldsLocators.fieldName).send_keys(name)
        self.driver.find_element(*FormFieldsLocators.passwordField).send_keys(password)

    def selectFavoritDrinkFromCheckboxes(self):
        self.driver.find_element(*FormFieldsLocators.redWarningMsg).text

    def selectOnlyOneItem(self, product):
        names = self.driver.find_elements(*FormFieldsLocators.allTheCheckboxes)
        for name in names:
            if name.get_attribute("value") == product:
                name.click()
                print(name.get_attribute("value"))
                return self.driver.find_element(By.XPATH, "//input[@value='"+name.get_attribute("value")+"']").is_selected()
        return False


    def selectOneOptionFromRadioButton(self, color):
        names = self.driver.find_elements(*FormFieldsLocators.radioButtonList)
        for name in names:
            if name.get_attribute("value") == color:
                name.click()
                print(name.get_attribute("value"))
                return name.is_selected()
        return False

    def selectOneOptionFromDropdown(self, opt):
        options = self.driver.find_elements(*FormFieldsLocators.listOptionsDropdown)
        self.driver.find_element(*FormFieldsLocators.dropdownAutomation).click()
        for option in options:
            if option.text == opt:
                print(option.text)
                option.click()
        self.driver.find_element(*FormFieldsLocators.dropdownAutomation).click()


    def printAllOptionsFromAutomationTools(self):
        tools = self.driver.find_elements(*FormFieldsLocators.listAutomationTools)
        for tool in tools:
           print(tool.text)


    def completeEmailAndMessage(self, email, message):
        self.driver.find_element(*FormFieldsLocators.emailField).send_keys(email)
        self.driver.find_element(*FormFieldsLocators.textBoxMessage).send_keys(message)

    def returnForm(self):
        alert = self.driver.switch_to.alert
        message=alert.text
        alert.accept()
        return message
