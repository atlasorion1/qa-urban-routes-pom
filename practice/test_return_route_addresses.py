from selenium import webdriver
from urban_routes_page import UrbanRoutesPage

SERVER_URL = "SERVER URL"


def test_return_route_addresses():
    from_address = "1300 1st St"
    to_address = "East 2nd Street, 601"
    driver = webdriver.Chrome()

    try:
        driver.maximize_window()
        driver.get(SERVER_URL)

        page = UrbanRoutesPage(driver)
        page.enter_from_location(from_address)
        page.enter_to_location(to_address)

        assert page.get_from_location() == from_address
        assert page.get_to_location() == to_address
    finally:
        driver.quit()
