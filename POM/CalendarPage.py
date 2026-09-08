import datetime
import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class CalendarLocators:
    dateField = (By.ID, "g1065-1-selectorenteradate")
    currentMonth = (By.CSS_SELECTOR, "button.dp-focusable.dp-cal-month")
    currentYear = (By.CSS_SELECTOR,  "button.dp-focusable.dp-cal-year")
    nextMonthBtn = (By.CSS_SELECTOR, "button.dp-focusable.dp-next")
    previousMonthBtn = (By.CSS_SELECTOR, "button.dp-focusable.dp-prev")
    days = (By.CSS_SELECTOR, "button.dp-day")
    submitBtn = (By.XPATH, "(//button[text()='Submit'])[1]")
    lastDate = (By.XPATH, "//div[@class='field-value']")




class CalendarPage:

    def __init__(self, driver):
        self.driver = driver

    def selectDateField(self):
        self.driver.find_element(*CalendarLocators.dateField).click()

    def selectMonthAndYear(self, month, year):

        months = {
            "January": 1,
            "February": 2,
            "March": 3,
            "April": 4,
            "May": 5,
            "June": 6,
            "July": 7,
            "August": 8,
            "September": 9,
            "October": 10,
            "November": 11,
            "December": 12
        }

        targetMonth = months[month]
        targetYear = int(year)

        while True:

            currentMonth = self.driver.find_element(*CalendarLocators.currentMonth).text.strip()
            currentYear = self.driver.find_element(*CalendarLocators.currentYear).text.strip()
            currentMonthNumber = months[currentMonth]
            currentYearNumber = int(currentYear)

            if (currentMonthNumber == targetMonth and currentYearNumber == targetYear):
                break

            elif (currentYearNumber < targetYear or (currentYearNumber == targetYear and currentMonthNumber < targetMonth)):
                self.driver.find_element(*CalendarLocators.nextMonthBtn).click()

            else:
                self.driver.find_element(*CalendarLocators.previousMonthBtn).click()


    def selectDay(self, day):
        days = self.driver.find_elements(*CalendarLocators.days)
        for d in days:
            classes = d.get_attribute("class")
            if "dp-edge-day" in classes:
                continue
            if d.text == day:
                d.click()
                return

    def getSelectedDate(self):
        return self.driver.find_element(*CalendarLocators.dateField).get_attribute("value")

    def selectSubmitBtn(self):
        self.driver.find_element(*CalendarLocators.submitBtn).click()

    def getLastDate(self):
        return self.driver.find_element(*CalendarLocators.lastDate).text


