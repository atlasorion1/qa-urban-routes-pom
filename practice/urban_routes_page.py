from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait


class UrbanRoutesPage:
    FROM_LOCATOR = (By.ID, "from")
    TO_LOCATOR = (By.ID, "to")
    PERSONAL_OPTION_LOCATOR = (
        By.XPATH, "//div[contains(@class, 'mode') and text()='Personal']"
    )
    DRIVE_ICON_LOCATOR = (By.CSS_SELECTOR, ".type.drive")
    BIKE_ICON_LOCATOR = (By.XPATH, "//img[contains(@src, 'bike')]/parent::div")
    BOOK_BUTTON_LOCATOR = (By.XPATH, "//div[@class='results-container']//button")
    CAMPING_LOCATOR = (
        By.XPATH, "//div[@class='tcard-title' and text()='Camping']"
    )
    CAR_NAME_LOCATOR = (By.CLASS_NAME, "drive-preview-title")
    BIKE_TEXT_LOCATOR = (By.CSS_SELECTOR, ".results-text .text")
    DURATION_TEXT_LOCATOR = (By.CSS_SELECTOR, ".results-text .duration")
    # 9.4.2: añade aquí LOGO_LOCATOR y TO_LABEL_LOCATOR

    LOGO_LOCATOR = (By.CLASS_NAME, "logo-image")
    TO_LABEL_LOCATOR =(By.XPATH,"//input[@id='to']/following-sibling::label")
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def enter_from_location(self, address):
        from_field = self.wait.until(
            EC.visibility_of_element_located(self.FROM_LOCATOR)
        )
        from_field.send_keys(address)

    def enter_to_location(self, address):
        to_field = self.wait.until(
            EC.visibility_of_element_located(self.TO_LOCATOR)
        )
        to_field.send_keys(address)

    def clear_from_location(self):
        from_field = self.wait.until(
            EC.visibility_of_element_located(self.FROM_LOCATOR)
        )
        from_field.clear()

    def get_from_location(self):
        from_field = self.wait.until(
            EC.visibility_of_element_located(self.FROM_LOCATOR)
        )
        return from_field.get_property("value")

    def get_to_location(self):
        to_field = self.wait.until(
            EC.visibility_of_element_located(self.TO_LOCATOR)
        )
        return to_field.get_property("value")

    def click_personal_option(self):
        self.wait.until(
            EC.element_to_be_clickable(self.PERSONAL_OPTION_LOCATOR)
        ).click()

    def click_drive_icon(self):
        self.wait.until(EC.element_to_be_clickable(self.DRIVE_ICON_LOCATOR)).click()

    def click_book_button(self):
        self.wait.until(EC.element_to_be_clickable(self.BOOK_BUTTON_LOCATOR)).click()

    def click_camping(self):
        self.wait.until(EC.element_to_be_clickable(self.CAMPING_LOCATOR)).click()

    def get_car_name(self):
        car_name = self.wait.until(
            EC.visibility_of_element_located(self.CAR_NAME_LOCATOR)
        )
        return car_name.text

    def click_bike_icon(self):
        self.wait.until(EC.element_to_be_clickable(self.BIKE_ICON_LOCATOR)).click()

    def get_bike_text(self):
        bike_text = self.wait.until(
            EC.visibility_of_element_located(self.BIKE_TEXT_LOCATOR)
        )
        return bike_text.text

    def get_duration_text(self):
        duration_text = self.wait.until(
            EC.visibility_of_element_located(self.DURATION_TEXT_LOCATOR)
        )
        return duration_text.text

    # 9.4.2: añade aquí get_logo_alt() y get_to_label_for()
    def get_logo_alt(self):
        logo_alt = self.wait.until(
            EC.visibility_of_element_located(self.LOGO_LOCATOR)
        )
    def get_to_label_for(self):
        return WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located(self.TO_LABEL_LOCATOR)
        ).get_attribute("for")

    def enter_locations(self, from_field1, to_field1):
        from_field = self.wait.until(
            EC.visibility_of_element_located(self.FROM_LOCATOR)
        )
        from_field.send_keys(from_field1)

        to_field = self.wait.until(
            EC.visibility_of_element_located(self.TO_LOCATOR)
        )
        to_field.send_keys(to_field1)

    # 9.4.3: añade aquí enter_locations() y completa choose_camping_car()
    def choose_camping_car(self, from_address, to_address):
        # Call the existing page methods here
        #self.enter_locations(from_address, to_address)
        self.enter_from_location(from_address)
        self.enter_to_location(to_address)
        self.click_personal_option()
        self.click_drive_icon()
        self.click_book_button()
        self.click_camping()

