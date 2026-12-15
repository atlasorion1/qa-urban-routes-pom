from selenium import webdriver
# Importa UrbanRoutesPage aquí

SERVER_URL = "SERVER URL"

def test_destination_address():
    expected_address = "1300 1st St"
    driver = webdriver.Chrome()

    try:
        driver.maximize_window()
        driver.get(SERVER_URL)

        # Crea el objeto de página y guárdalo en page

        # Ingresa expected_address en Hasta

        # Guarda el valor actual en actual_address

        assert actual_address == expected_address
    finally:
        driver.quit()
