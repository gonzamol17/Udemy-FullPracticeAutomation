import os

from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class FileUploadLocators:
    fileUploadTitle = (By.XPATH, "//h1[normalize-space()='File Upload']")
    fileInput = (By.CSS_SELECTOR, "input#file-upload")
    uploadBtn = (By.ID, "upload-btn")
    uploadMsg = (By.CSS_SELECTOR, "div.wpcf7-response-output")






class FileUploadPage:

    def __init__(self, driver):
        self.driver = driver


    def showFileUploadTitle(self):
        return self.driver.find_element(*FileUploadLocators.fileUploadTitle).text

    def uploadFile(self):
        download_path = os.path.join(os.path.expanduser('~'),"Downloads")
        file_path = os.path.join(download_path, "test.docx")
        assert os.path.exists(file_path)
        self.driver.find_element(*FileUploadLocators.fileInput).send_keys(file_path)


    def selectUploadBtn(self):
        self.driver.find_element(*FileUploadLocators.uploadBtn).click()

    def verifyUploadMessage(self):
        WebDriverWait(self.driver, 10).until(EC.text_to_be_present_in_element(FileUploadLocators.uploadMsg,
                                "Thank you for your message. It has been sent."))
        return self.driver.find_element(*FileUploadLocators.uploadMsg).text






