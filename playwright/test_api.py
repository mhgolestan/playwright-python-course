import os
from dotenv import load_dotenv
import pytest
from playwright.sync_api import Playwright, expect

from page_objects.login import LoginPage
from page_objects.oder_details import OrderDetails
from page_objects.order_history import OrderHistoryPage
from page_objects.dashboard import DashboardPage
from utils.apibase import ApiUtils

load_dotenv()

def test_e2e_web_api(playwright: Playwright, browser_instance) -> None:
    username = os.getenv("EMAIL")
    password = os.getenv("PASSWORD")

    # create order with api call
    api_utils = ApiUtils()
    order_id = api_utils.create_order(playwright)

    # login with ui
    login_page: LoginPage = LoginPage(browser_instance)
    login_page.navigate()
    dashboard_page: DashboardPage = login_page.login(username, password)

    # go to the order page
    order_history_page: OrderHistoryPage = dashboard_page.select_orders_nav_link(browser_instance)
    order_details: OrderDetails = order_history_page.select_order(order_id)
    order_details.verify_order_message()
