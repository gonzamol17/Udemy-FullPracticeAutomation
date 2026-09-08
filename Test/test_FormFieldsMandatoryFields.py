import pytest
import time

from POM.FormFieldsPage import FormFieldsPage
from POM.HomePage import HomePage
from Utils.BaseClass import BaseClass

class TestFormFieldsMandatoryFields(BaseClass):
    def test_FormFieldsMantadoryFields(self):
        driver = self.driver
        hp = HomePage(driver)
        hp.selectFormFieldsBtn()
        ff = FormFieldsPage(driver)
        ff.selectSubmitBtn()
        assert ff.showRedWarningMsg() == "* Required"
        time.sleep(3)
