from playwright.sync_api import sync_playwright, Page


def test_navigate_to_saucedemo_login_and_validate_inventory_homepage_url(page:Page):
    # with sync_playwright() as playwright:
    #     browser = playwright.chromium.launch(headless=False)
        try:
    #         page = browser.new_page()
            page.goto("https://www.saucedemo.com")
            page.wait_for_timeout(5000)
            page.locator("#user-name").fill("standard_user")
            page.locator("#password").fill("secret_sauce")
            page.locator("#login-button").click()

            assert page.url == "https://www.saucedemo.com/inventory.html"
            page.wait_for_timeout(5000)
        finally:
            page.close()
