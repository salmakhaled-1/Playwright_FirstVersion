import re
from playwright.sync_api import Playwright, sync_playwright, expect


def run(playwright: Playwright) -> None:
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()
    page.goto("https://buggy.justtestit.org/")
    page.get_by_role("textbox", name="Login").click()
    page.get_by_role("textbox", name="Login").fill("sodo")
    page.locator("input[name=\"password\"]").click()
    page.locator("input[name=\"password\"]").fill("Pass@12345")
    page.get_by_role("button", name="Login").click()

    # ---------------------
    context.close()
    browser.close()


with sync_playwright() as playwright:
    run(playwright)
    
    
#----------------------

import re
from playwright.sync_api import Playwright, sync_playwright, expect


def run(playwright: Playwright) -> None:
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()
    page.goto("https://buggy.justtestit.org/")
    page.get_by_role("textbox", name="Login").click()
    page.get_by_role("textbox", name="Login").fill("sodo")
    page.locator("input[name=\"password\"]").click()
    page.locator("input[name=\"password\"]").press("CapsLock")
    page.locator("input[name=\"password\"]").fill("P")
    page.locator("input[name=\"password\"]").press("CapsLock")
    page.locator("input[name=\"password\"]").fill("Pass@12345")
    page.get_by_role("button", name="Login").click()
    page.get_by_role("link", name="Profile").click()
    page.get_by_role("combobox", name="Gender").click()
    page.get_by_role("combobox", name="Gender").fill("Female")
    page.get_by_role("textbox", name="Age").click()
    page.get_by_role("textbox", name="Age").fill("22")
    page.get_by_label("Hobby").select_option("Reading")
    page.get_by_role("button", name="Save").click()

    # ---------------------
    context.close()
    browser.close()


with sync_playwright() as playwright:
    run(playwright)    