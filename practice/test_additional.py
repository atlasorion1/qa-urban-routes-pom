from selenium import webdriver
from urban_routes_page import UrbanRoutesPage

SERVER_URL = "https://cnt-2bf306f5-b6d8-4771-9644-925e1501b874.containerhub.tripleten-services.com?lng=es"

class TestSingleAddressEntry:
    @classmethod
    def setup_class(cls):
        cls.driver = webdriver.Chrome()
        cls.driver.maximize_window()

    def test_starting_address_only(self):
        from_address = "East 2nd Street, 601"

        self.driver.get(SERVER_URL)
        page = UrbanRoutesPage(self.driver)
        page.enter_from_location(from_address)

        assert page.get_from_location() == from_address
        assert page.get_to_location() == ""

    def test_destination_address_only(self):
        to_address = "1300 1st St"

        self.driver.get(SERVER_URL)
        page = UrbanRoutesPage(self.driver)
        page.enter_to_location(to_address)

        assert page.get_from_location() == ""
        assert page.get_to_location() == to_address

    @classmethod
    def teardown_class(cls):
        cls.driver.quit()