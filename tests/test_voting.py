from playwright.sync_api import expect
from playwright.sync_api import sync_playwright



def test_newpage(playwright):
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()
    page.goto("https://buggy.justtestit.org/")
    page.wait_for_timeout(1000)

    # Check on register
    page.locator('[placeholder="Login"]').fill("saalmak")
    page.locator('[name="password"]').fill("S@lma12345")
    page.wait_for_timeout(2000)
    page.get_by_role("button", name="Login").click()
    page.wait_for_timeout(5000)
    popularmodelcard = page.locator('img[src="/img/cars/Diablo.jpg"]')
    popularmodelcard.click()
    page.wait_for_timeout(10000)
    
    #locate votes count before voting
    votes_locator = page.locator("h4:has-text('Votes:') strong")
    
    before_votes = int(votes_locator.inner_text())
    print("Votes before:", before_votes)

    page.get_by_role("textbox", name="comment").fill("good car")
    page.get_by_role("button", name="Vote!").click()
    
    
    page.wait_for_timeout(20000)
    expect(page.get_by_text("Thank you for your vote!")).to_be_visible()
    
    after_votes = int(votes_locator.inner_text())
    print("Votes after:", after_votes)
    after_votes = int(votes_locator.inner_text())
    assert after_votes == before_votes + 1, f"Expected {before_votes+1}, got {after_votes}"

    page.wait_for_timeout(10000)
    browser.close()