import pytest
import time

from POM.FileUploadPage import FileUploadPage
from POM.HomePage import HomePage
from POM.IframesPage import IframesPage
from POM.JavaScriptDelayPage import JavaScriptDelayPage
from POM.PopUpsPage import PopUpsPage
from Utils.BaseClass import BaseClass


class TestIframes(BaseClass):
    def test_Iframes(self):
        driver = self.driver
        hp = HomePage(driver)
        driver.execute_script("window.scrollTo(0, 1800)")
        time.sleep(1)
        hp.selectIframesBtn()
        ifp = IframesPage(driver)
        assert ifp.showTitleIframes() == "Iframes"
        ifp.selectIframe1()
        ifp.showIframe1Headers()
        ifp.switchToDefaultContent()
        ifp.selectIframe2()
        ifp.showIframe2Headers()
        time.sleep(3)
