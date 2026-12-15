from selenium import webdriver
from urban_routes_page import UrbanRoutesPage

SERVER_URL = "https://cnt-f266bd40-db48-4ce8-9425-228973f1d018.containerhub.tripleten-services.com?lng=es"


def test_camping_car_name():
    from_address = "East 2nd Street, 601"
    to_address = "1300 1st St"
    expected_car_name = "Audi A3 Sedan"

    driver = webdriver.Chrome()

    try:
        driver.maximize_window()
        driver.get("https://cnt-f266bd40-db48-4ce8-9425-228973f1d018.containerhub.tripleten-services.com?lng=es")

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