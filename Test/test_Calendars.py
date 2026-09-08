import pytest
import time

from POM.CalendarPage import CalendarPage
from POM.HomePage import HomePage
from Utils.BaseClass import BaseClass

class TestCalendars(BaseClass):
    def test_Calendars(self):
        driver = self.driver
        hp = HomePage(driver)
        driver.execute_script("window.scrollTo(0, 400)")
        time.sleep(1)
        hp.selectCalendarsBtn()
        cp = CalendarPage(driver)
        cp.selectDateField()
        cp.selectMonthAndYear("May", "2026")
        cp.selectDay("17")
        actualDate = cp.getSelectedDate()
        #print(actualDate)
        #expectedDate = "2026-11"
        #assert expectedDate in actualDate
        cp.selectSubmitBtn()
        lastDate = cp.getLastDate()
        #print(lastDate)
        assert actualDate == lastDate

        time.sleep(3)
