# login into the website
import time

from playwright.sync_api import Playwright, expect

from Framework.API import API


#data ={"userEmail":"trendsnowofficial@gmail.com","userPassword":"Password@4"}

def test_login_function(playwright:Playwright):
    browser= playwright.chromium.launch(headless=False)
    context=browser.new_context()
    page=context.new_page()

    api_utilis=  API()
    orderId=api_utilis.create_order(playwright)

    # Login

    page.goto("https://rahulshettyacademy.com/client")
    page.locator("#userEmail").fill("trendsnowofficial@gmail.com")
    page.locator("#userPassword").fill("Password@4")
    page.locator("#login").click()
    #expect(page.get_by_text("Automation")).to_be_visible()
    page.get_by_role("button",name=" ORDERS").click()


    # order history page - product id
    row =page.locator("tr").filter(has_text=orderId)
    row.get_by_role("button",name="View").click()
    expect(page.locator(".email-preheader")).to_have_text("Thank you for Shopping With Us")

    time.sleep(5)
