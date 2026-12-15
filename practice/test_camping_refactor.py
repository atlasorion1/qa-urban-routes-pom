from selenium import webdriver
from urban_routes_page import UrbanRoutesPage

SERVER_URL = "SERVER URL"


def test_camping_car_name():
    from_address = "East 2nd Street, 601"
    to_address = "1300 1st St"
    expected_car_name = "Audi A3 Sedan"
    driver = webdriver.Chrome()

    try:
        driver.maximize_window()
        driver.get(SERVER_URL)

        page = UrbanRoutesPage(driver)
        page.enter_from_location(from_address)
        page.enter_to_location(to_address)
        page.click_personal_option()
        page.click_drive_icon()
        page.click_book_button()
        page.click_camping()

        actual_car_name = page.get_car_name()
        assert actual_car_name == expected_car_name
    finally:
        driver.quit()
