from playwright.sync_api import sync_playwright,Page


def test_navigate_to_bing(page:Page):

    # with sync_playwright() as playwright:
    #     browser = playwright.chromium.launch()
    try:
        # page = page.new_page()
        page.goto("https://www.bing.com/account/general?ru=")

        strict_radio = page.get_by_role("radio", name="Strict")
        strict_radio.check()
        assert strict_radio.is_checked()

        page.wait_for_timeout(5000)
    finally:
        page.close()
