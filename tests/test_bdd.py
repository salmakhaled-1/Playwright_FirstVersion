from playwright.sync_api import given

#there must be a feature file that connects this file 

@given("a user visits the login page")
def step_impl(context):
    context.browser.visit("/login")
    
    