from selenium import webdriver
from urban_routes_page import UrbanRoutesPage

SERVER_URL = "https://cnt-f266bd40-db48-4ce8-9425-228973f1d018.containerhub.tripleten-services.com?lng=es"


def test_return_route_addresses():
    from_address = "1300 1st St"
    to_address = "East 2nd Street, 601"
    driver = webdriver.Chrome()

    try:
        driver.maximize_window()
        driver.get("https://cnt-f266bd40-db48-4ce8-9425-228973f1d018.containerhub.tripleten-services.com?lng=es")

        page = UrbanRoutesPage(driver)
        page.enter_locations(from_address,to_address)

        assert page.get_from_location() == from_address
        assert page.get_to_location() == to_address
    finally:
        driver.quit()
