import json
import time

from pages.login_page import LoginPage
from utils.configReader import ConfigReader


def test_valid_login(driver):
    config = ConfigReader()
    driver.get(config.get_url())

    with open("testdata/login_data.json",'r') as f:
        data = json.load(f)

    login = LoginPage(driver)
    login.login(data['username'],data['password'])

    time.sleep(10)

    assert "inventory" in driver.current_url