from selenium.webdriver.common.by import By

class signupform:

    def __init__(self, driver):
        self.driver = driver

    password = (By.ID, "password")
    first_name = (By.ID, "first_name")
    last_name = (By.ID, "last_name")
    address = (By.ID, "address1")
    state = (By.ID, "state")
    city = (By.ID, "city")
    zipcode = (By.ID, "zipcode")
    mobile = (By.ID, "mobile_number")
    create_account = (By.XPATH, "//button[@data-qa='create-account']")

    def fill_form(self):
        self.driver.find_element(*self.password).send_keys("Test@123")
        self.driver.find_element(*self.first_name).send_keys("Gowtham")
        self.driver.find_element(*self.last_name).send_keys("QA")
        self.driver.find_element(*self.address).send_keys("Hyderabad")
        self.driver.find_element(*self.state).send_keys("Telangana")
        self.driver.find_element(*self.city).send_keys("Hyderabad")
        self.driver.find_element(*self.zipcode).send_keys("500001")
        self.driver.find_element(*self.mobile).send_keys("9999999999")

    def click_create_account(self):
        self.driver.find_element(*self.create_account).click()