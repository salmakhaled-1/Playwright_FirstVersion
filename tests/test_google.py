import re
from playwright.sync_api import sync_playwright, expect

def test_noon_search(playwright):
        browser = playwright.chromium.launch(headless=False)
        page = browser.new_page()
        page.goto("https://www.noon.com/egypt-en/?msockid=1a09129d971667fb180004e296f5669d")
        page.wait_for_timeout(1000)

        # Search for "cup"
        try:
            search_box = page.get_by_role("textbox")
            search_box.fill("cup")
            page.keyboard.press("Enter")
        except Exception as e:
            print("Search box not found:", e)

        page.wait_for_timeout(2000)
        page.screenshot(path="search_results.png", full_page=True)
        browser.close()

test_noon_search()


