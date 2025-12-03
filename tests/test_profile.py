from playwright.sync_api import expect, sync_playwright

def test_profile_save(playwright):
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()
    page.goto("https://buggy.justtestit.org/")


    page.locator('[placeholder="Login"]').fill("saja")
    page.locator('[name="password"]').fill("S@lma123")
    page.get_by_role("button", name="Login").click()
    page.get_by_role("link", name="Profile").click()
    page.locator('[name="age"]').fill("25")
    page.locator('#hobby').select_option("Reading")
    page.get_by_role("button", name="Save").click()
    
   

   

    #success_message = page.get_by_text("The profile has been saved successful")
    #expect(success_message).to_be_visible(timeout=10000)
    #expect(success_message).to_have_text("The profile has been saved successful")
    #success_message = page.locator("div.result.alert.alert-success")
    #expect(success_message).to_be_visible(timeout=10000)
    #expect(success_message).to_contain_text("The profile has been saved successful")


    browser.close()