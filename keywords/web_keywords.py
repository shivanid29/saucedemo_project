from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class WebKeywords:

    def __init__(self,driver):
        self.driver = driver
        self.wait = WebDriverWait(driver,10)

    def click(self,locator):
        try:
            ele = self.wait.until(EC.element_to_be_clickable(locator))
            ele.click()
        except Exception as e:
            print(f"Unable to click: {e}")
            raise

    def enter_text(self,locator,text):
        try:
            ele = self.wait.until(EC.visibility_of_element_located(locator))
            ele.send_keys(text)
        except Exception as e:
            print(f"Unable to enter text: {e}")
            raise

    def get_text(self,locator):
        ele = self.wait.until(EC.visibility_of_element_located(locator)).text
        return ele

    def get_title(self):
        return self.driver.title