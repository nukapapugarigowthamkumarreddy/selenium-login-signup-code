from selenium.webdriver.common.by import By

class signup:

    def __init__(self, driver):
        self.driver = driver

    signup_name = (By.CSS_SELECTOR, '[data-qa="signup-name"]')
    signup_email = (By.CSS_SELECTOR, '[data-qa="signup-email"]')
    signup_button = (By.CSS_SELECTOR, '[data-qa="signup-button"]')

    def click_signup(self, name, password):
        self.driver.find_element(*self.signup_name).send_keys(name)
        self.driver.find_element(*self.signup_email).send_keys(password)
        self.driver.find_element(*self.signup_button).click()

