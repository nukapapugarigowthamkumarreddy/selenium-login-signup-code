from pages.login_page import Homepage
from pages.signup_page import signup
from pages.signup_form import signupform

def test_login(driver):
    login = Homepage(driver)
    login.click_signup_login()

    assert "login" in driver.current_url.lower()

    logup = signup(driver)
    logup.click_signup('gowtham', 'gowtham000@111.com')

    assert "signup" in driver.current_url.lower()

    signpup = signupform(driver)
    signpup.fill_form()
    signpup.click_create_account()


