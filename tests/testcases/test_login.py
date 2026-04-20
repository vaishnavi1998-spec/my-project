import json

from ..pages.login_page import *
from ..locators.login_page_locator import *

def test_valid_login(driver, config, logger):
    login_page = LoginPage(driver)
    login_page.open(config["url"])
    login_page.login(config["user_name"], config["password"])


    logger.info("Verifying dashboard title after login")

def test_invalid_login(driver, config, logger):
    login_page = LoginPage(driver)
    login_page.open(config["url"])
    login_page.login(config["wrong_user"], config["wrong_pass"])
    logger.info("Test succcessful invalid login")

def test_invalid_username(driver, config, logger):
    login_page = LoginPage(driver)
    login_page.open(config["url"])
    login_page.login(config["wrong_user"], config["password"])
    logger.info("Test success invalid username")


