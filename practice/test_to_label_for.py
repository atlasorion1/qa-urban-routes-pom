from selenium import webdriver
from urban_routes_page import UrbanRoutesPage

SERVER_URL = "SERVER URL"


def test_to_label_for():
    expected_address = "1300 1st St"
    driver = webdriver.Chrome()

    try:
        driver.maximize_window()
        driver.get(SERVER_URL)

        page = UrbanRoutesPage(driver)
        page.enter_to_location(expected_address)

        assert page.get_to_label_for() == "to"
        assert page.get_to_location() == expected_address
    finally:
        driver.quit()
