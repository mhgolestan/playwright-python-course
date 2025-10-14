from email.utils import collapse_rfc2231_value

from playwright.sync_api import Page, expect


def test_ui_validation(page: Page) -> None:
    page.goto("https://rahulshettyacademy.com/angularpractice/shop")
    iphone_product = page.locator("app-card").filter(has_text="iphone X")
    iphone_product.get_by_role("button").click()
    nokia_edge = page.locator("app-card").filter(has_text="Nokia Edge")
    nokia_edge.get_by_role("button").click()
    page.get_by_text("Checkout").click()
    expect(page.locator(".media")).to_have_count(2)

def child_window_handle(page: Page) -> None:
    page.goto("https://rahulshettyacademy.com/angularpractice/shop")
    with page.expect_popup() as popup_info:
        page.locator(".blinkingText").click()
        child_page = popup_info.value
        text = child_page.locator(".hero_headline").text_content()
        print(text)

def handle_alert(dialog):
    print(f"Alert message: {dialog.message}")
    dialog.accept() # Or dialog.dismiss()

def test_pop_up(page: Page) -> None:
    page.goto("https://rahulshettyacademy.com/AutomationPractice/")

    expect(page.get_by_placeholder("Hide/Show Example")).to_be_visible()
    page.get_by_role("button", name="Hide").click()
    expect(page.get_by_placeholder("Hide/Show Example")).to_be_hidden()

    # alert handling
    # page.on("dialog", handle_alert)
    page.on("dialog", lambda dialog: dialog.accept())
    page.get_by_role("button", name="Confirm").click()

    #frame handling
    page_frame = page.frame_locator("#courses-iframe")
    page_frame.get_by_role("link", name="All Access plan").click()
    expect(page_frame.locator("body")).to_contain_text("All Access Subscription")

def test_table(page: Page) -> None:
    # check the price of rice
    page.goto("https://rahulshettyacademy.com/seleniumPractise/#/offers")
    for i in range(page.locator("th").count()):
        if page.locator("th").nth(i).filter(has_text="Price").count() > 0:
            column_value = i
            print(f"column value is {column_value}")
            break

    rice_row = page.locator("tr").filter(has_text="Rice")
    expect(rice_row.locator("td").nth(column_value)).to_have_text("37")

def test_mouse_hover(page: Page) -> None:
    page.goto("https://rahulshettyacademy.com/AutomationPractice/")
    page.locator("#mousehover").hover()
    page.get_by_role("link", name="Top").click()