import pytest
import time

from POM.HomePage import HomePage
from POM.JavaScriptDelayPage import JavaScriptDelayPage
from POM.PopUpsPage import PopUpsPage
from Utils.BaseClass import BaseClass

@pytest.mark.report
class TestConfirmPopUpCancel(BaseClass):
    def test_ConfirmPopUpCancel(self):
        log = self.get_Logger()
        driver = self.driver
        hp = HomePage(driver)
        hp.selectPopUpBtn()
        log.info("Seleccion también el botón Pop up")
        pup = PopUpsPage(driver)
        pup.selectConfirmPopUpBtn()
        assert pup.returnConfirmCancelPopUpMsg() == "Cancel it is!"
        log.info("Pude confirmar que el pop up muestra Cancel")
        time.sleep(3)
