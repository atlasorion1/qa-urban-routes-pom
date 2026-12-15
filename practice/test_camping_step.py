from selenium import webdriver
from urban_routes_page import UrbanRoutesPage

SERVER_URL = "SERVER URL"


def test_camping_step():
    from_address = "East 2nd Street, 601"
    to_address = "1300 1st St"
    expected_car_name = "Audi A3 Sedan"
    driver = webdriver.Chrome()

    try:
        driver.maximize_window()
        driver.get(SERVER_URL)

        page = UrbanRoutesPage(driver)
        page.choose_camping_car(from_address, to_address)

        assert page.get_car_name() == expected_car_name
    finally:
        driver.quit()
