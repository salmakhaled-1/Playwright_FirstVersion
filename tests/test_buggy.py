from playwright.sync_api import expect
from playwright.sync_api import sync_playwright


def test_newpage(playwright):
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()
    page.goto("https://buggy.justtestit.org/")
    page.wait_for_timeout(1000)

    # Check on register
    page.get_by_role("link", name="Register").click()
    page.wait_for_timeout(5000)
    page.locator("#username").fill("saalmak")
    page.locator("#firstName").fill("jana")
    page.locator("#lastName").fill("ahmed")
    page.locator("#password").fill("S@lma1234567")
    page.locator("#confirmPassword").fill("S@lma1234567")
    page.wait_for_timeout(3000)
    page.locator("button.btn.btn-default[type='submit']").click()
    page.wait_for_timeout(3000)
    expect(page.get_by_text("Registration is successful")).to_be_visible()


    # Fill email field
    #page.get_by_placeholder("Please enter email or mobile number").fill("salmakhaledk2002@gmail.com")
   # Click submit button
   # page.get_by_role("button", name="Continue").click()

    browser.close()