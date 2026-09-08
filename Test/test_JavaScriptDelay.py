import pytest
import time

from POM.HomePage import HomePage
from POM.JavaScriptDelayPage import JavaScriptDelayPage
from Utils.BaseClass import BaseClass

class TestJavaScriptDelay(BaseClass):
    def test_javaScriptDelay(self):
        driver = self.driver
        hp = HomePage(driver)
        hp.selectJavaScriptDelayBtn()
        jsdp = JavaScriptDelayPage(driver)
        assert jsdp.showTitleJavaScriptDelay() == "JavaScript Delays"
        jsdp.selectStartBtn()
        assert jsdp.verifyLitoffMsg() == "Liftoff!"
        time.sleep(3)
