from playwright.sync_api import sync_playwright
from playwright.sync_api import Playwright

def test_newpage(playwright):
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()
    page.goto("https://www.noon.com/egypt-en/")
    page.wait_for_timeout(1000)

    # Click login button in header
    page.get_by_role("button", name="Log in").click()
    page.wait_for_timeout(5000)
    
    # Fill email field
    page.get_by_placeholder("Please enter email or mobile number").fill("salmakhaledk2002@gmail.com")
   # Click submit button
    page.get_by_role("button", name="Continue").click()

    browser.close()

#to work with firefox browser

def test_newpage(playwright:Playwright):
    browser = playwright.firefox.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()
    page.goto("https://www.noon.com/egypt-en/")
    page.wait_for_timeout(1000)

    # Click login button in header
    page.get_by_role("button", name="Log in").click()
    page.wait_for_timeout(5000)
    
    # Fill email field
    page.get_by_placeholder("Please enter email or mobile number").fill("salmakhaledk2002@gmail.com")
   # Click submit button
    page.get_by_role("button", name="Continue").click()

    browser.close()



#def test_noonpage(page: Page):
  #  page.goto("https://www.noon.com/egypt-en/")
  #  page.wait_for_timeout(1000)
  #  page.get_by_role("button", name="Login").click()

