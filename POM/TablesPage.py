from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class TablesLocators:
    tableRows = (By.CSS_SELECTOR, ".wp-block-table>table>tbody>tr")







class TablePage:

    def __init__(self, driver):
        self.driver = driver


    def getTableRows(self):
        return self.driver.find_elements(*TablesLocators.tableRows)

    def findProduct(self, product):
        rows = self.getTableRows()
        for row in rows[1:]:
            column = row.find_elements(By.TAG_NAME, "td")
            productName = column[0].text
            productPrice = column[1].text
            if productName == product:
                return productName, productPrice
        return None








