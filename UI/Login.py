import time

from playwright.sync_api import Page, Playwright

from API.util import Apiutils


def test_login(playwright:Playwright):
    browser=  playwright.chromium.launch(headless=False)
    context=browser.new_context()
    page=context.new_page()

    api_type=Apiutils()
    order_id=api_type.login_api(playwright)

    page.goto("https://rahulshettyacademy.com/client/#/auth/login")
    page.locator("#userEmail").fill("trendsnowofficial@gmail.com")
    page.locator("#userPassword").fill("Password@4")
    page.locator("#login").click()
    page.get_by_role("button" ,name="ORDERS").click()
    row =page.locator("tr").filter(has_text=order_id)
    row.get_by_role("button",name="View").click()

    time.sleep(5)