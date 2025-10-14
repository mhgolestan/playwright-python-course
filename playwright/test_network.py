import pytest
from playwright.sync_api import Page, Route, expect, Playwright

from utils.apibase import ApiUtils

fake_payload_response = {"data":[],"message":"No Orders"}
def handle_route(route: Route) -> None:
     route.fulfill(
         json=fake_payload_response
     )

def test_network_response(page: Page) -> None:
    page.route("https://rahulshettyacademy.com/api/ecom/order/get-orders-for-customer/*", handle_route)
    # login with ui
    page.goto("https://rahulshettyacademy.com/client/")
    page.get_by_placeholder("email@example.com").fill("golestan1369@gmail.com")
    page.get_by_placeholder("enter your passsword").fill("Mhg!123456")
    page.get_by_role("button", name="Login").click()


    page.get_by_role("button", name="ORDERS").click()
    expect(page.locator(".mt-4")).to_contain_text("You have No Orders to show at this time.")


def intercept_request(route: Route) -> None:
    route.continue_(
        url="https://rahulshettyacademy.com/api/ecom/order/get-orders-details?id=6711e249ae2afd4c0b9f6fb0"
    )


def test_network_request(page: Page) -> None:
    # login with ui
    page.goto("https://rahulshettyacademy.com/client/")

    page.route("https://rahulshettyacademy.com/api/ecom/order/get-orders-details?id=*", intercept_request)

    page.get_by_placeholder("email@example.com").fill("golestan1369@gmail.com")
    page.get_by_placeholder("enter your passsword").fill("Mhg!123456")
    page.get_by_role("button", name="Login").click()
    page.get_by_role("button", name="ORDERS").click()
    page.get_by_role("button", name="VIEW").first.click()
    message = page.locator(".blink_me").text_content()
    print(message)

def test_session_storage(playwright: Playwright) -> None:
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()
    api_util = ApiUtils()
    session_token = api_util.get_token(playwright)
    page.add_init_script(f'''localStorage.setItem("token", "{session_token}")''')

    page.goto("https://rahulshettyacademy.com/client/")
    page.get_by_role("button", name="ORDERS").click()
    expect(page.get_by_text("Your Orders")).to_be_visible()
