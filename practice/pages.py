import helpers
from selenium import webdriver
from selenium.webdriver import DesiredCapabilities, Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait

class UrbanRoutesPage:
    From_field = (By.ID, 'from')
    To_field = (By.ID, 'to')
    Comfort_card = (By.XPATH, '//div[contains(text(), "Comfort")]')
    Request_taxi = (By.XPATH, '//button[contains(text(), "Pedir un taxi")]')
    Selected_fare_card = (By.XPATH, '//div[@class="tcard active"]//div[@class="tcard-title"]')
    Button_to_display_modal = (By.XPATH, '//div[@class="np-button"]//div[contains(text(), "Número de teléfono")]')
    Enter_field_to_phone_number = (By.ID, 'phone')
    Next_button_in_phone_number_modal = (By.CSS_SELECTOR, '.full')
    Field_to_enter_SMS_code = (By.ID, 'code')
    Confirm_button_in_phone_number_modal = (By.XPATH, '//button[contains(text(), "Confirmar")]')
    Phone_number_saved_in_the_form = (By.CLASS_NAME, 'np-text')
    Button_to_display_modal_to_add_payment_method = (By.XPATH,
'//div[@class="pp-button filled"]//div[contains(text(), "Método de pago")]')
    Add_card_button = (By.XPATH, '//div[contains(text(), "Agregar tarjeta")]')
    Field_to_enter_card_number = (By.ID, 'number')
    Field_to_enter_card_code = (By.XPATH, '//input[@class="card-input" and @id="code"]')
    Confirmation_button_to_add_card = 	(By.XPATH, '//button[contains(text(), "Agregar")]')
    Button_to_close_add_card_modal = (By.XPATH,'//div[@class="payment-picker open"]//button[@class="close-button section-close"]')
    Payment_method_type_saved_in_the_form = (By.CLASS_NAME, 'pp-value-text')
    Field_for_entering_comment = (By.ID, 'comment')
    Button_to_add_Blanket_and_Scarves = (By.CLASS_NAME, 'switch')
    Status_of_the_button_to_add_Blanket_and_Scarves = (By.CLASS_NAME, 'switch-input')
    Button_to_add_an_ice_cream = (By.CLASS_NAME, 'counter-plus')
    Amount_of_ice_cream = (By.CLASS_NAME, 'counter-value')
    Button_to_order_a_taxi = (By.CLASS_NAME, 'smart-button-wrapper')
    Car_search_mode	= (By.CLASS_NAME, 'order-body')

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def enter_from_field(self, address):
        from_field = self.wait.until(
            EC.visibility_of_element_located(self.From_field)
        )
        from_field.send_keys(address)

    def enter_to_field(self, address):
        to_field = self.wait.until(
            EC.visibility_of_element_located(self.To_field)
        )
        to_field.send_keys(address)

    def get_from_location(self):
        from_field = self.wait.until(
            EC.visibility_of_element_located(self.From_field)
        )
        return from_field.get_property("value")

    def get_to_location(self):
        to_field = self.wait.until(
            EC.visibility_of_element_located(self.To_field)
        )
        return to_field.get_property("value")

    def click_comfort_card(self):
        self.wait.until(
            EC.element_to_be_clickable(self.Comfort_card)
        ).click()

    def click_request_taxi(self):
        self.wait.until(
            EC.element_to_be_clickable(self.Request_taxi)
        ).click()

    def get_selected_fare_card(self):
        selected_fare_card = self.wait.until(
            EC.visibility_of_element_located(self.Selected_fare_card)
        )
        return selected_fare_card.text

    def click_button_to_display_modal(self):
        self.wait.until(
            EC.element_to_be_clickable(self.Button_to_display_modal)
        ).click()

    def enter_field_to_phone_number(self,phone_number):
        enter_phone_number = self.wait.until(
            EC.visibility_of_element_located(self.Enter_field_to_phone_number)
        )
        enter_phone_number.send_keys(phone_number)

    def get_phone_number(self):
        phone_number = self.wait.until(
            EC.presence_of_element_located(self.Enter_field_to_phone_number)
        )
        return phone_number

    def click_next_button_in_phone_number_modal(self):
        self.wait.until(
            EC.element_to_be_clickable(self.Next_button_in_phone_number_modal)
        ).click()

    def enter_field_to_enter_SMS_code(self):
        field_to_enter_SMS_code = self.wait.until(
            EC.visibility_of_element_located(self.Field_to_enter_SMS_code)
        )
        field_to_enter_SMS_code.send_keys(helpers.retrieve_phone_code(self.driver))

    def click_confirm_button_in_phone_number_modal(self):
        self.wait.until(
            EC.element_to_be_clickable(self.Confirm_button_in_phone_number_modal)
        ).click()

    def get_phone_number_saved_in_the_form(self):
        phone_number_saved_in_the_form = self.wait.until(
            EC.visibility_of_element_located(self.Phone_number_saved_in_the_form)
        )
        return phone_number_saved_in_the_form.text

    def click_button_to_display_modal_to_add_payment_method(self):
        self.wait.until(
            EC.element_to_be_clickable(self.Button_to_display_modal_to_add_payment_method)
        ).click()

    def click_Add_card_button(self):
        self.wait.until(
            EC.element_to_be_clickable(self.Add_card_button)
        ).click()

    def enter_field_to_enter_card_number(self,card_number):
        field_to_enter_card_number = self.wait.until(
            EC.visibility_of_element_located(self.Field_to_enter_card_number)
        )
        field_to_enter_card_number.send_keys(card_number)

    def enter_field_to_enter_card_code(self,card_code):
        field_to_enter_card_code = self.wait.until(
            EC.visibility_of_element_located(self.Field_to_enter_card_code)
        )
        field_to_enter_card_code.send_keys(card_code)
        field_to_enter_card_code.send_keys(Keys.TAB)

    def click_confirmation_button_to_add_card(self):
        self.wait.until(
            EC.element_to_be_clickable(self.Confirmation_button_to_add_card)
        ).click()

    def click_button_to_close_add_card_modal(self):
        self.wait.until(
            EC.element_to_be_clickable(self.Button_to_close_add_card_modal)
        ).click()

    def get_Payment_method_type_saved_in_the_form(self):
        payment_method_type_saved_in_the_form = self.wait.until(
            EC.visibility_of_element_located(self.Payment_method_type_saved_in_the_form)
        )
        return payment_method_type_saved_in_the_form.text

    def enter_field_for_entering_comment(self,comment):
        field_for_enter_comment = self.wait.until(
            EC.visibility_of_element_located(self.Field_for_entering_comment)
        )
        field_for_enter_comment.send_keys(comment)

    def get_field_for_entering_comment(self):
        field_for_enter_comment = self.wait.until(
            EC.visibility_of_element_located(self.Field_for_entering_comment)
        )
        return field_for_enter_comment.get_attribute('value')


    def click_button_to_add_Blanket_and_Scarves(self):
        self.wait.until(
            EC.element_to_be_clickable(self.Button_to_add_Blanket_and_Scarves)
        ).click()

    def get_status_of_the_button_to_add_Blanket_and_Scarves(self):
        status_of_the_button = self.wait.until(
            EC.presence_of_element_located(self.Status_of_the_button_to_add_Blanket_and_Scarves)
        )
        return status_of_the_button.is_selected()

    def click_button_to_add_an_ice_cream(self):
        for i in range(2):
            self.wait.until(
                EC.element_to_be_clickable(self.Button_to_add_an_ice_cream)
            ).click()

    def get_amount_of_ice_cream(self):
        amount_of_ice_cream = self.wait.until(
            EC.visibility_of_element_located(self.Amount_of_ice_cream)
        )
        return int(amount_of_ice_cream.text)

    def click_button_to_order_a_taxi(self):
        self.wait.until(
            EC.element_to_be_clickable(self.Button_to_order_a_taxi)
        ).click()

    def get_car_search_mode(self):
        car_search_mode = self.wait.until(
            EC.visibility_of_element_located(self.Car_search_mode)
        )
        car_search_mode = WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located((By.CLASS_NAME, "order-body"))
        )
        return car_search_mode
