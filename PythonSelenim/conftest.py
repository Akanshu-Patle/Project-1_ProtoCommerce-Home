import os
import pytest
from selenium import webdriver


def pytest_addoption(parser):
    parser.addoption(
        "--browser_name", action="store",default="firefox",help="browser_selection"
    )


@pytest.fixture(scope="function")
def browser_instance(request):
    global driver
    browser_name= request.config.getoption("browser_name")
    if browser_name== "chrome":
        driver = webdriver.Chrome()

    elif browser_name== "firefox":
        driver = webdriver.Firefox()

    driver.implicitly_wait(10)
    driver.maximize_window()
    driver.get("https://rahulshettyacademy.com/loginpagePractise/")
    yield driver  # before test function execute

    driver.close()  # post your test function execution


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item):
    pytest_html = item.config.pluginmanager.getplugin('html')
    outcome = yield
    report = outcome.get_result()
    extra = getattr(report, 'extra', [])

    if report.when == 'call' or report.when == "setup":
        xfail = hasattr(report, 'wasxfail')
        if (report.skipped and xfail) or (report.failed and not xfail):
            reports_dir = os.path.join(os.path.dirname(__file__), 'reports')

            # Purani Line 42 ko hata kar ye 2 lines likhein:
            clean_nodeid = report.nodeid.replace("::", "_").replace("/", "_").replace("\\", "_")
            file_name = os.path.join(reports_dir, clean_nodeid + ".png")

            print("file name is " + file_name)
            _capture_screenshot(file_name)
            if file_name:
                html = '<div><img src="%s" alt="screenshot" style="width:304px;height:228px;" ' \
                       'onclick="window.open(this.src)" align="right"/></div>' % file_name
                extra.append(pytest_html.extras.html(html))
        report.extra = extra


def _capture_screenshot(file_name):
    global driver
    driver.get_screenshot_as_file(file_name)
