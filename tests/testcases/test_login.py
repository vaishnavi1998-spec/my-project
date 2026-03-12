import json

from ..pages.login_page import *
from ..locators.login_page_locator import *

def test_valid_login(driver, config, logger):
    login_page = LoginPage(driver)
    login_page.open(config["url"])
    login_page.login(config["user_name"], config["password"])


    logger.info("Verifying dashboard title after login")

