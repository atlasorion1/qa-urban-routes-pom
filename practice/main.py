import time
import pytest
from selenium.webdriver import Keys

import helpers
import data
from selenium import webdriver #import agregado para que no haya error en webdriver.Chrome()
from pages import UrbanRoutesPage

class TestUrbanRoutes:
    @classmethod
    def setup_class(cls):
        # no modificar
        from selenium.webdriver import DesiredCapabilities
        capabilities = DesiredCapabilities.CHROME
        capabilities["goog:loggingPrefs"] = {'performance': 'ALL'}
        cls.driver = webdriver.Chrome()
        cls.driver.implicitly_wait(5)
        # Revisa que la URL no ha expirado
        if helpers.is_url_reachable(data.URBAN_ROUTES_URL):
            print("Connected to the Urban Routes server")
        else:
            print("Cannot connect to Urban Routes. Check the server is on and still running")

    def test_set_route (self):
        # Verifica que se pueda establecer una ruta
        self.driver.get(data.URBAN_ROUTES_URL)
        page = UrbanRoutesPage(self.driver)
        page.enter_from_field(data.ADDRESS_FROM)
        page.enter_to_field(data.ADDRESS_TO)
        assert page.get_from_location() == data.ADDRESS_FROM
        assert page.get_to_location() == data.ADDRESS_TO

    def test_select_plan(self):
        # Verifica que se pueda seleccionar un plan de viaje.
        self.driver.get(data.URBAN_ROUTES_URL)
        page = UrbanRoutesPage(self.driver)
        self.test_set_route ()
        page.click_request_taxi()
        page.click_comfort_card()
        assert page.get_selected_fare_card() == 'Comfort'

    #@pytest.mark.skip(reason="No se dispone del código de verificación")
    def test_fill_phone_number(self):
        # Verifica que se pueda ingresar un número telefónico.
        self.driver.get(data.URBAN_ROUTES_URL)
        page = UrbanRoutesPage(self.driver)
        self.test_select_plan()
        page.click_button_to_display_modal()
        page.enter_field_to_phone_number(data.PHONE_NUMBER)
        page.click_next_button_in_phone_number_modal()
        page.enter_field_to_enter_SMS_code() #se espera un codigo aun no proporcionado
        page.click_confirm_button_in_phone_number_modal()
        assert page.get_phone_number_saved_in_the_form() == data.PHONE_NUMBER

    def test_fill_card(self):
        # Verifica que se puedan ingresar los datos de una tarjeta
        self.driver.get(data.URBAN_ROUTES_URL)
        page = UrbanRoutesPage(self.driver)
        self.test_select_plan()
        page.click_button_to_display_modal_to_add_payment_method()
        page.click_Add_card_button()
        page.enter_field_to_enter_card_number(data.CARD_NUMBER)
        page.enter_field_to_enter_card_code(data.CARD_CODE)
        page.click_confirmation_button_to_add_card()
        page.click_button_to_close_add_card_modal()
        assert page.get_Payment_method_type_saved_in_the_form() == 'Tarjeta'

    def test_comment_for_driver(self):
        # Verifica que se pueda agregar un comentario para el conductor
        self.driver.get(data.URBAN_ROUTES_URL)
        page = UrbanRoutesPage(self.driver)
        self.test_fill_card()
        page.enter_field_for_entering_comment(data.MESSAGE_FOR_DRIVER)
        assert page.get_field_for_entering_comment() == 'Por favor llega a la tienda por un jugo'

    def test_order_blanket_and_handkerchiefs(self):
        # Verifica que se puedan solicitar una manta y pañuelos.
        self.driver.get(data.URBAN_ROUTES_URL)
        page = UrbanRoutesPage(self.driver)
        self.test_comment_for_driver()
        page.click_button_to_add_Blanket_and_Scarves()
        assert page.get_status_of_the_button_to_add_Blanket_and_Scarves() == True

    def test_order_2_ice_creams(self):
        # verifica que se puedan solicitar 2 helados
        self.driver.get(data.URBAN_ROUTES_URL)
        page = UrbanRoutesPage(self.driver)
        self.test_comment_for_driver()
        for i in range(2):
            page.click_button_to_add_an_ice_cream()
        assert page.get_amount_of_ice_cream() == 2

    def test_car_search_model_appears(self):
        # Verifica que al buscar el automovil aparece el modelo del vehículo.
        self.driver.get(data.URBAN_ROUTES_URL)
        page = UrbanRoutesPage(self.driver)
        self.test_order_2_ice_creams()
        page.click_button_to_order_a_taxi()
        assert page.get_car_search_mode().is_displayed()

    @classmethod
    def teardown_class(cls):
        cls.driver.quit()

