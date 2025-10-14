import pytest


@pytest.fixture(scope="session")
def user_credentials(request):
    return request.param

def pytest_addoption(parser):
    parser.addoption(
        "--browser_name",
        action="store",
        default="chrome",
        help="options: chrome, firefox or edge",
        choices=("chrome", "firefox"),
    )
    parser.addoption(
        "--url_name",
        action="store",
        default="https://rahulshettyacademy.com/client/",
        help="default url: https://rahulshettyacademy.com/client/",
    )


@pytest.fixture
def browser_instance(playwright, request):
    browser_name = request.config.getoption("--browser_name")
    url_name = request.config.getoption("--url_name")
    if browser_name == "chrome":
        browser = playwright.chromium.launch(headless=False)
    elif browser_name == "firefox":
        browser = playwright.firefox.launch(headless=False)

    context = browser.new_context()
    page = context.new_page()
    # page.goto(url_name)
    yield page
    context.close()
    browser.close()