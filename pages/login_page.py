from selenium.webdriver.common.by import By

class Homepage:

    def __init__(self, driver):
        self.driver = driver

    signup_login_btn = (By.LINK_TEXT, "Signup / Login")


    def click_signup_login(self):
        self.driver.find_element(*self.signup_login_btn).click()