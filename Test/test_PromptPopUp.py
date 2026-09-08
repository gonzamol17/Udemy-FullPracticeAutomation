import pytest
import time

from POM.HomePage import HomePage
from POM.JavaScriptDelayPage import JavaScriptDelayPage
from POM.PopUpsPage import PopUpsPage
from Utils.BaseClass import BaseClass

class TestPromptPopUp(BaseClass):
    def test_PromptPopUp(self):
        driver = self.driver
        hp = HomePage(driver)
        hp.selectPopUpBtn()
        pup = PopUpsPage(driver)
        pup.selectPromptPopUpBtn()
        name = "Pedro"
        assert pup.returnPromptlPopUpMsg(name) == "Nice to meet you, "+ name+"!"

        time.sleep(3)
