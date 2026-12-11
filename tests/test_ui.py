import re
from playwright.sync_api import Playwright, sync_playwright, expect


def run(playwright: Playwright) -> None:
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()
    page.goto("http://127.0.0.1:8000/")
    page.get_by_label("Filter by Status:").select_option("Online")
    page.get_by_label("Filter by Status:").select_option("All")
    page.get_by_label("Filter by Status:").select_option("Offline")
    page.get_by_test_id("btn-online-dev-3").click()
    page.get_by_label("Filter by Status:").select_option("All")
    page.close()

    # ---------------------
    context.close()
    browser.close()


with sync_playwright() as playwright:
    run(playwright)
