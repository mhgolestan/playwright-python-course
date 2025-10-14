import os
from dotenv import load_dotenv
import pytest
from pytest_bdd import scenario, given, when, then, parsers

from page_objects.login import LoginPage
from page_objects.dashboard import DashboardPage
from page_objects.order_history import OrderHistoryPage
from page_objects.oder_details import OrderDetails
from utils.apiBaseFramework import ApiUtils

load_dotenv()

@scenario("features/order_transactions.feature",
          "Verify order success message shown in details page")
def test_orders():
    pass

@pytest.fixture
def shared_data():
    return {}

@given(parsers.parse("place the item order with {username}"))
def place_item_order(playwright, username, shared_data):
    api_utils = ApiUtils()
    order_id = api_utils.create_order(playwright)
    shared_data["order_id"] = order_id

@given("the user is on landing page")
def user_on_landing_page(browser_instance, shared_data):
    login_page: LoginPage = LoginPage(browser_instance)
    login_page.navigate()
    shared_data["login_page"] = login_page


@when(parsers.parse("I login to portal with {username}"))
def login_to_portal(username, shared_data):
    login_page: LoginPage = shared_data["login_page"]
    password = os.getenv("PASSWORD")
    dashboard_page: DashboardPage = login_page.login(username, password)
    shared_data["dashboard_page"] = dashboard_page


@when("navigate to the orders page")
def navigate_to_order_page(shared_data, browser_instance):
    dashboard_page: DashboardPage = shared_data["dashboard_page"]
    order_history_page: OrderHistoryPage = dashboard_page.select_orders_nav_link(browser_instance)
    shared_data["order_history_page"] = order_history_page


@when("select the orderId")
def select_order_id(shared_data):
    order_history_page: OrderHistoryPage = shared_data["order_history_page"]
    order_id = shared_data["order_id"]
    order_details: OrderDetails = order_history_page.select_order(order_id)
    shared_data["order_details"] = order_details


@then("order message is successfully displayed")
def step_impl(shared_data):
    order_details = shared_data["order_details"]
    order_details.verify_order_message()