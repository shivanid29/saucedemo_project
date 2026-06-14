import pytest

from utils.driver_setup import DriverFactory

@pytest.fixture()
def driver():
    driver = DriverFactory.get_driver()
    print(driver.capabilities)
    yield driver
    driver.quit()