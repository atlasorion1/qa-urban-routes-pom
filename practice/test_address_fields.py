from selenium import webdriver
from urban_routes_page import UrbanRoutesPage
SERVER_URL = "https://cnt-2bf306f5-b6d8-4771-9644-925e1501b874.containerhub.tripleten-services.com?lng=es"


class TestAddressFields:
    @classmethod
    def setup_class(cls):
        # Prepara los recursos compartidos.
        cls.driver = webdriver.Chrome()
        cls.driver.maximize_window()


    def test_starting_address(self):
        from_address = "East 2nd Street, 601"
        to_address = "1300 1st St"

        # Abre la página para esta prueba usando el navegador compartido.
        self.driver.get(SERVER_URL)

        # Permite que el objeto de página acceda a ese mismo navegador.
        page = UrbanRoutesPage(self.driver)

        # Prepara la ruta antes de comprobar la dirección de origen.
        page.enter_locations(from_address, to_address)
        assert page.get_from_location() == from_address

    def test_destination_address(self):
        from_address = "East 2nd Street, 601"
        to_address = "1300 1st St"

        # Prepara la página y la ruta de esta prueba de forma independiente.
        self.driver.get(SERVER_URL)
        page = UrbanRoutesPage(self.driver)
        page.enter_locations(from_address, to_address)

        assert page.get_to_location() == to_address

    @classmethod
    def teardown_class(cls):
        # Libera los recursos compartidos.
        cls.driver.quit()




    def test_scenario(self):
        self.driver.get("https://cnt-2bf306f5-b6d8-4771-9644-925e1501b874.containerhub.tripleten-services.com?lng=es")
        # Prepara los datos de esta prueba, realiza las acciones y comprueba el resultado.