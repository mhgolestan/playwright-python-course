import os
from dotenv import load_dotenv
from playwright.sync_api import Page, expect, Playwright

load_dotenv()

def test_playwright_basics(playwright) -> None:
    browser = playwright.chromium.launch(headless=False)
    # create a new incognito browser context
    context = browser.new_context()
    # create a new page inside context.
    page = context.new_page()
    page.goto("https://practicesoftwaretesting.com/")
    # dispose context once it is no longer needed.
    context.close()


def test_playwright_shortcut(page: Page) -> None:
    page.goto("https://practicesoftwaretesting.com/auth/login")
    page.get_by_label("Email address *").fill(os.getenv("PST_EMAIL"))
    page.get_by_label("Password *").fill(os.getenv("PST_PASSWORD"))
    page.locator("[data-test='login-submit']").click()
