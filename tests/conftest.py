import pytest
import json
import os
from selenium import webdriver
from datetime import datetime
from .utils.logger import get_logger


# Command line option for environment
def pytest_addoption(parser):
    parser.addoption(
        "--env",
        action="store",
        default="dev",
        help="Environment: dev, staging, or prod"
    )

@pytest.fixture(scope="session")
def config(pytestconfig):
    env = pytestconfig.getoption("env")
    with open(f"tests/config/{env}.json") as f:
        return json.load(f)

@pytest.fixture()
def driver():
    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")
    options.add_argument("--ignore-certificate-errors")
    options.add_argument("--ignore-ssl-errors=yes")
    options.add_argument("--allow-insecure-localhost")
    driver = webdriver.Chrome(options=options)
    yield driver
    driver.quit()

@pytest.fixture()
def logger():
    return get_logger(__name__)

# Attach screenshot and logs to HTML report
@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item):
    outcome = yield
    rep = outcome.get_result()
    if rep.when == "call" and rep.failed:
        driver = item.funcargs.get("driver", None)
        if driver:
            screenshot_dir = "screenshots"
            os.makedirs(screenshot_dir, exist_ok=True)
            file_path = os.path.join(
                screenshot_dir, f"{item.name}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
            )
            driver.save_screenshot(file_path)
            if "pytest_html" in item.config.pluginmanager.list_name_plugin():
                extra = getattr(rep, "extra", [])
                extra.append(pytest_html.extras.image(file_path))
                rep.extra = extra

# Add logs to HTML report
def pytest_html_results_table_header(cells):
    cells.insert(2, html.th('Description'))

def pytest_html_results_table_row(report, cells):
    cells.insert(2, html.td(getattr(report, 'description', '')))

@pytest.mark.optionalhook
def pytest_html_results_table_html(report, data):
    if report.failed:
        data.append(html.div('See attached screenshot in report or screenshots folder.'))

def pytest_html_report_title(report):
    report.title = "Web Automation Report"

def pytest_html_results_summary(prefix, summary, postfix):
    prefix.extend([html.p("Environment under test: dynamic via --env")])

def pytest_html_results_table_html(report, data):
    if hasattr(report, 'extra'):
        data.extend(report.extra)

def pytest_configure(config):
    global pytest_html
    from pytest_html import extras, plugin
    global html
    # from py.xml import html
    # pytest_html = plugin
