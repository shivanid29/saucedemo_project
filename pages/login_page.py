from keywords.web_keywords import WebKeywords
from locators.login_locators import LoginLocators


class LoginPage(WebKeywords):
    def login(self,username,password):
        self.enter_text(LoginLocators.USERNAME,username)
        self.enter_text(LoginLocators.PASSWORD,password)
        self.click(LoginLocators.LOGIN_BTN)