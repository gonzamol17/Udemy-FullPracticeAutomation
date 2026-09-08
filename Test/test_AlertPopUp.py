import pytest
import time

from POM.HomePage import HomePage
from POM.JavaScriptDelayPage import JavaScriptDelayPage
from POM.PopUpsPage import PopUpsPage
from Utils.BaseClass import BaseClass

class TestAlertPopUp(BaseClass):
    def test_AlertPopUp(self):
        driver = self.driver
        hp = HomePage(driver)
        hp.selectPopUpBtn()
        pup = PopUpsPage(driver)
        pup.selectAlertPopUpBtn()
        assert pup.returnAlertPopUpMsg() == "Hi there, pal!"
        time.sleep(3)
