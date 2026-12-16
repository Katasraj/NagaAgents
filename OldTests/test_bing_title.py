from playwright.sync_api import sync_playwright


def test_navigate_to_www_bing_com_and_verify_title():
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch()
        try:
            page = browser.new_page()
            page.goto("https://www.bing.com")

            assert page.title() == "Search - Microsoft Bing"
        finally:
            browser.close()
