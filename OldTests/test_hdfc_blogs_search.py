from playwright.sync_api import sync_playwright


def test_open_hdfc_blogs_dismiss_disclaimer_and_open_search():
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=False)
        try:
            page = browser.new_page()
            page.goto("https://www.hdfc.com/")

            with page.expect_popup() as popup_info:
                page.get_by_role("navigation").get_by_role(
                    "link", name="Blogs"
                ).click()

            blog_page = popup_info.value
            blog_page.get_by_role("button", name="CONTINUE", exact=True).click()
            blog_page.locator('a[title="Search"]').click()
            blog_page.wait_for_timeout(5000)
        finally:
            browser.close()
