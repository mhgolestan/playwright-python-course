from .order_history import OrderHistoryPage


class DashboardPage:
    def __init__(self, page):
        self.page = page

    def select_orders_nav_link(self, page):
        page.get_by_role("button", name="ORDERS").click()
        return OrderHistoryPage(page)