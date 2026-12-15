import pytest
import time


from Utils.BaseClass import BaseClass

@pytest.mark.report
class TestPrueba(BaseClass):
    def test_Prueba(self):
        log = self.get_Logger()
        log.info("Test prueba")
        driver = self.driver
        assert 1 <0




