import os
from dotenv import load_dotenv
from playwright.sync_api import Playwright

load_dotenv()

orders_payload = {"orders":[{"country":"Trinidad and Tobago","productOrderedId":"68a961459320a140fe1ca57a"}]}


class ApiUtils:

    def get_token(self, playwright: Playwright):
        user_email = os.getenv("EMAIL")
        user_password = os.getenv("PASSWORD")
        api_request_context = playwright.request.new_context(base_url="https://rahulshettyacademy.com")
        response = api_request_context.post("/api/ecom/auth/login",
                                            data={"userEmail": user_email, "userPassword": user_password})
        assert response.ok
        print(response.json())
        response_body = response.json()
        return response_body["token"]

    def create_order(self, playwright: Playwright):
        token = self.get_token(playwright)
        api_request_context = playwright.request.new_context(base_url="https://rahulshettyacademy.com")
        response = api_request_context.post(
            url="/api/ecom/order/create-order",
            data=orders_payload,
            headers={
                "Authorization": token,
                "Content-Type": "application/json"
            }
        )
        order_id = response.json().get("orders")[0]
        return order_id
