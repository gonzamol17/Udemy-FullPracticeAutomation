import pytest
import time

from POM.FileUploadPage import FileUploadPage
from POM.HomePage import HomePage
from POM.JavaScriptDelayPage import JavaScriptDelayPage
from POM.PopUpsPage import PopUpsPage
from Utils.BaseClass import BaseClass


class TestFileUploadPositive(BaseClass):
    def test_FileUploadPositive(self):
        driver = self.driver
        hp = HomePage(driver)
        driver.execute_script("window.scrollTo(0, 1500)")
        time.sleep(1)
        hp.selectFileUploadBtn()
        time.sleep(1)
        fup = FileUploadPage(driver)
        assert  fup.showFileUploadTitle() == "File Upload"
        fup.uploadFile()
        fup.selectUploadBtn()
        assert fup.verifyUploadMessage() == "Thank you for your message. It has been sent."
        time.sleep(3)
