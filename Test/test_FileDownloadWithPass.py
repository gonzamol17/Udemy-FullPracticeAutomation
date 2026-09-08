import os

import pytest
import time

from POM.CalendarPage import CalendarPage
from POM.FileDownloadPage import FileDownloadPage
from POM.HomePage import HomePage
from POM.TablesPage import TablePage
from Utils.BaseClass import BaseClass


class TestFileDownloadWithPass(BaseClass):
    def test_FileDownloadWithPass(self):
        driver = self.driver
        hp = HomePage(driver)
        driver.execute_script("window.scrollTo(0, 1200)")
        time.sleep(1)
        hp.selectFileDownloadBtn()
        time.sleep(1)
        fdp = FileDownloadPage(driver)
        password = fdp.getPassword()
        print(fdp.getPassword())
        time.sleep(1)
        fdp.selectDownloadBtn()
        time.sleep(1)
        fdp.enterPassword(password)
        time.sleep(1)
        fdp.submitPassword()
        time.sleep(1)
        fdp.closeModal()
        time.sleep(3)
        fileName = "test.docx"
        assert fdp.isFileDownloaded(fileName)
        assert fdp.isFileNotEmpty(fileName)
        time.sleep(3)
