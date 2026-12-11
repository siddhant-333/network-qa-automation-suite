from playwright.sync_api import Page, expect

BASE_URL = "http://127.0.0.1:8000/"


def test_dashboard_filter_and_set_online(page: Page) -> None:
    page.goto(BASE_URL)

    page.get_by_label("Filter by Status:").select_option("Online")
    expect(page.get_by_text("core-router-ott-01")).to_be_visible()

    page.get_by_label("Filter by Status:").select_option("All")
    expect(page.get_by_test_id("status-dev-3")).to_be_visible()

    page.get_by_label("Filter by Status:").select_option("Offline")
    expect(page.get_by_text("edge-fw-ott-03")).to_be_visible()

    page.get_by_test_id("btn-online-dev-3").click()

    page.get_by_label("Filter by Status:").select_option("All")
    expect(page.get_by_test_id("status-dev-3")).to_have_text("Online")