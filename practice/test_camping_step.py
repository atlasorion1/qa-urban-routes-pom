from selenium import webdriver
from urban_routes_page import UrbanRoutesPage

SERVER_URL = "https://cnt-8238cd0c-9652-4083-99de-6fab1176f1f3.containerhub.tripleten-services.com?lng=es"


def test_camping_step():
    from_address = "East 2nd Street, 601"
    to_address = "1300 1st St"
    expected_car_name = "Audi A3 Sedan"
    driver = webdriver.Chrome()

    try:
        driver.maximize_window()
        driver.get("https://cnt-8238cd0c-9652-4083-99de-6fab1176f1f3.containerhub.tripleten-services.com?lng=es")

        page = UrbanRoutesPage(driver)
        page.choose_camping_car(from_address, to_address)

        assert page.get_car_name() == expected_car_name
    finally:
        driver.quit()
