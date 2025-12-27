from playwright.sync_api import Page, Playwright, expect

from Framework.API import API


def test_network(page:Page):
    page.goto("https://rahulshettyacademy.com/client")
    page.locator("#userEmail").fill("trendsnowofficial@gmail.com")
    page.locator("#userPassword").fill("Password@4")
    page.locator("#login").click()
    page.get_by_role("button", name=" ORDERS").click()

def test_cookies(playwright:Playwright):
    api_utilis = API()
    get_token = api_utilis.get_Token(playwright)
    browser= playwright.chromium.launch(headless=False)
    context=browser.new_context()
    page=context.new_page()
    page.add_init_script(f"""localStorage.setItem('token','{get_token}')""")
    page.goto("https://rahulshettyacademy.com/client")
    page.get_by_role("button", name=" ORDERS").click()
    expect(page.get_by_text(" You have No Orders to show at this time.")).to_be_visible()

