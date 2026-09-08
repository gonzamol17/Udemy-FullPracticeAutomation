from pathlib import Path

from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class FileDownloadLocators:
    password = (By.CSS_SELECTOR, ".wp-block-paragraph>strong>strong")
    downloadBtn = (By.XPATH, "//a[@class='wpdm-download-link wpdm-download-locked btn btn-primary ']")
    lockFrame = (By.ID, "wpdm-lock-frame")
    passwordInput = (By.CSS_SELECTOR, "input[type='password']")
    submitBtn = (By.CSS_SELECTOR, "input[type='submit']")
    closePopUp = (By.CSS_SELECTOR, "svg[stroke-linecap='round']")







class FileDownloadPage:

    def __init__(self, driver):
        self.driver = driver


    def getPassword(self):
        password= self.driver.find_element(*FileDownloadLocators.password).text
        return password[1:-1]

    def selectDownloadBtn(self):
        self.driver.find_element(*FileDownloadLocators.downloadBtn).click()

    def enterPassword(self, password):
        WebDriverWait(self.driver, 5).until(EC.frame_to_be_available_and_switch_to_it(FileDownloadLocators.lockFrame))
        self.driver.find_element(*FileDownloadLocators.passwordInput).send_keys(password)

    def submitPassword(self):
        self.driver.find_element(*FileDownloadLocators.submitBtn).click()

    def closeModal(self):
        self.driver.find_element(*FileDownloadLocators.closePopUp).click()

    def isFileDownloaded(self, fileName):
        downloadPath = Path.home() / "Downloads"
        filePath = downloadPath / fileName
        return filePath.exists()

    def isFileNotEmpty(self, fileName):
        downloadPath = Path.home() / "Downloads"
        filePath = downloadPath / fileName
        return filePath.exists() and filePath.stat().st_size > 0





