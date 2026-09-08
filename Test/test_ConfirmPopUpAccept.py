import pytest
import time

from POM.HomePage import HomePage
from POM.JavaScriptDelayPage import JavaScriptDelayPage
from POM.PopUpsPage import PopUpsPage
from Utils.BaseClass import BaseClass

@pytest.mark.report
class TestConfirmPopUpAccept(BaseClass):
    def test_ConfirmPopUpAccept(self):
        log = self.get_Logger()
        driver = self.driver
        hp = HomePage(driver)
        hp.selectPopUpBtn()
        log.info("Estoy Seleccionando el botón de Select Pop Up")
        pup = PopUpsPage(driver)
        pup.selectConfirmPopUpBtn()
        log.info("Ya acabo de seleccionar el botón Confirm Pop up")
        assert pup.returnConfirmAcceptPopUpMsg() == "OK it is!"
        log.info("Pude confirmar que el pop up muestra Ok")
        time.sleep(3)
