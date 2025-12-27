# login into the website
import json
import time

import pytest
from playwright.sync_api import Playwright, expect

from Framework.API import API


#data ={"userEmail":"trendsnowofficial@gmail.com","userPassword":"Password@4"}
# Json files -> Utils
with open('../data/credentials.json') as f:
    test_data = json.load(f)
    print(test_data)
    user_credentials_list = test_data['user_credentials']

@pytest.mark.parametrize('user_credentials',user_credentials_list)
def test_login_function(playwright:Playwright,user_credentials):
    browser= playwright.chromium.launch(headless=False)
    context=browser.new_context()
    page=context.new_page()

    api_utilis=  API()
    orderId=api_utilis.create_order(playwright,user_credentials)


    # Login

    page.goto("https://rahulshettyacademy.com/client")
    page.locator("#userEmail").fill(user_credentials["user_Email"])
    page.locator("#userPassword").fill(user_credentials["user_Password"])
    page.locator("#login").click()
    #expect(page.get_by_text("Automation")).to_be_visible()
    page.get_by_role("button",name=" ORDERS").click()


    # order history page - product id
    row =page.locator("tr").filter(has_text=orderId)
    row.get_by_role("button",name="View").click()
    expect(page.locator(".email-preheader")).to_have_text("Thank you for Shopping With Us")

    time.sleep(5)
