from selenium import webdriver
# Importa UrbanRoutesPage aquí
from urban_routes_page import UrbanRoutesPage
SERVER_URL = "https://cnt-f266bd40-db48-4ce8-9425-228973f1d018.containerhub.tripleten-services.com?lng=es"

def test_destination_address():
    expected_address = "1300 1st St"
    driver = webdriver.Chrome()

    try:
        driver.maximize_window()
        driver.get("https://cnt-f266bd40-db48-4ce8-9425-228973f1d018.containerhub.tripleten-services.com?lng=es")

        # Crea el objeto de página y guárdalo en page
        page = UrbanRoutesPage(driver)
        # Ingresa expected_address en Hasta
        page.enter_to_location(expected_address)
        # Guarda el valor actual en actual_address
        actual_address = page.get_to_location()
        assert actual_address == expected_address
    finally:
        driver.quit()
