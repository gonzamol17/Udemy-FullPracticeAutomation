import pytest
import time

from POM.FormFieldsPage import FormFieldsPage
from POM.HomePage import HomePage
from Utils.BaseClass import BaseClass

class TestFillForm(BaseClass):
    def test_firllForm(self):
        driver = self.driver
        hp = HomePage(driver)
        hp.selectFormFieldsBtn()
        ff = FormFieldsPage(driver)

        #Se completo el field Name y Password
        name = "Pedro"
        password = "Pedro223"
        ff.completeNameAndPassword(name, password)

        #Se selecciono una opción del checkbox Favorite Drink
        product = "Wine"
        isSelected = ff.selectOnlyOneItem(product)
        assert isSelected == True

        #se selecciono una opoción del Radio Button color favorito
        time.sleep(1)
        driver.execute_script("window.scrollTo(0, 400)")
        time.sleep(1)
        color = "#FFC0CB"
        isSelectedColor = ff.selectOneOptionFromRadioButton(color)
        assert isSelectedColor is True

        #se selecciono una opción del dropdown
        time.sleep(1)
        driver.execute_script("window.scrollTo(0, 800)")
        time.sleep(1)
        option = "No"
        ff.selectOneOptionFromDropdown(option)

        #se imprime por consola la lista automation Tools
        time.sleep(1)
        driver.execute_script("window.scrollTo(0, 800)")
        time.sleep(1)
        ff.printAllOptionsFromAutomationTools()

        #se completa email y box message
        time.sleep(1)
        driver.execute_script("window.scrollTo(0, 800)")
        time.sleep(1)
        email= "pepe@yahoo.com"
        message = "Hola buenas tardes, este es un mensaje de prueba"
        ff.completeEmailAndMessage(email, message)

        #se selecciona el botón Submit
        ff.selectSubmitBtn()

        #se captura mensaje del pop up-Alert
        time.sleep(1)
        message = ff.returnForm()
        assert message == "Message received!"
        time.sleep(3)
