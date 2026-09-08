from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select



class HomePageLocators:
    javaScriptDelayBtn = (By.XPATH, "//a[normalize-space()='JavaScript Delays']")
    formFieldsBtn = (By.XPATH, "//a[normalize-space()='Form Fields']")
    popUpBtn = (By.XPATH, "//a[normalize-space()='Popups']")
    calendarsBtn = (By.XPATH, "//a[normalize-space()='Calendars']")
    tablesBtn = (By.XPATH, "//a[normalize-space()='Tables']")
    fileDownloadBtn = (By.XPATH, "//a[normalize-space()='File Download']")
    fileUploadBtn = (By.XPATH, "//a[normalize-space()='File Upload']")
    iframesBtn = (By.XPATH, "//a[normalize-space()='Iframes']")






class HomePage:

    def __init__(self, driver):
        self.driver = driver


    def selectJavaScriptDelayBtn(self):
        self.driver.find_element(*HomePageLocators.javaScriptDelayBtn).click()

    def selectFormFieldsBtn(self):
        self.driver.find_element(*HomePageLocators.formFieldsBtn).click()

    def selectPopUpBtn(self):
        self.driver.find_element(*HomePageLocators.popUpBtn).click()

    def selectCalendarsBtn(self):
        self.driver.find_element(*HomePageLocators.calendarsBtn).click()

    def selectTablesBtn(self):
        self.driver.find_element(*HomePageLocators.tablesBtn).click()

    def selectFileDownloadBtn(self):
        self.driver.find_element(*HomePageLocators.fileDownloadBtn).click()

    def selectFileUploadBtn(self):
        self.driver.find_element(*HomePageLocators.fileUploadBtn).click()

    def selectIframesBtn(self):
        self.driver.find_element(*HomePageLocators.iframesBtn).click()

