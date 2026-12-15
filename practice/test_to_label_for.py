from selenium import webdriver
from urban_routes_page import UrbanRoutesPage

SERVER_URL = "https://cnt-f266bd40-db48-4ce8-9425-228973f1d018.containerhub.tripleten-services.com?lng=es"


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
