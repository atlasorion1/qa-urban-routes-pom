from selenium import webdriver
from urban_routes_page import UrbanRoutesPage

SERVER_URL = "https://cnt-f266bd40-db48-4ce8-9425-228973f1d018.containerhub.tripleten-services.com?lng=es"

class TestBikeOption:
    @classmethod
    def setup_class(cls):
        cls.driver = webdriver.Chrome()
        cls.driver.maximize_window()

    def test_custom_bike_option(self):
        from_address = "East 2nd Street, 601"
        to_address = "1300 1st St"
        expected_text = "Bicicleta"

        self.driver.get("https://cnt-f266bd40-db48-4ce8-9425-228973f1d018.containerhub.tripleten-services.com?lng=es")
        page = UrbanRoutesPage(self.driver)
        page.enter_locations(from_address, to_address)
        page.click_personal_option()
        page.click_bike_icon()

        actual_text = page.get_bike_text()
        assert expected_text in actual_text

    def test_duration_custom_bike_option(self):
        from_address = "East 2nd Street, 601"
        to_address = "1300 1st St"
        expected_text = "Duración"

        self.driver.get(SERVER_URL)
        page = UrbanRoutesPage(self.driver)
        page.enter_locations(from_address, to_address)
        page.click_personal_option()
        page.click_bike_icon()

        actual_text = page.get_duration_text()
        assert expected_text in actual_text

    @classmethod
    def teardown_class(cls):
        cls.driver.quit()