import pytest
import time

from POM.CalendarPage import CalendarPage
from POM.HomePage import HomePage
from POM.TablesPage import TablePage
from Utils.BaseClass import BaseClass

class TestTableFoundAProduct(BaseClass):
    def test_TableFoundAProduct(self):
        driver = self.driver
        hp = HomePage(driver)
        driver.execute_script("window.scrollTo(0, 600)")
        time.sleep(1)
        hp.selectTablesBtn()
        tp = TablePage(driver)
        product = "Laptop"
        result = tp.findProduct(product)
        assert result is not None
        productName, ProductPrice = result
        print(f"Producto Encontrado: {productName}")
        print(f"Precio del producto encontrado: {ProductPrice}")
        assert productName == product




        time.sleep(3)
