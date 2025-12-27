# we have to launch the chrome engine and launch the url .
import time
from tkinter.constants import PAGES

from playwright.sync_api import Page, expect, Playwright


def test_launch_the_Browser(playwright):
    browser =playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()
    page.goto("https://www.w3schools.com/")

def test_shortcut(page:Page):
    page.goto("https://www.w3schools.com/")

def test_login(playwright):
    browser = playwright.chromium.launch(headless=False)
    context =browser.new_context()
    page = context.new_page()
    page.goto("https://rahulshettyacademy.com/loginpagePractise/")
    page.get_by_label("Username:").fill("karthikeyan k")
    page.get_by_label("Password:").fill("learning")
    page.get_by_role("combobox").select_option("teach")
    time.sleep(5)

def test_loginshortcut(page:Page):
    page.goto("https://rahulshettyacademy.com/loginpagePractise/")
    page.get_by_label("Username:").fill("rahulshettyacademy")
    page.get_by_label("Password:").fill("learning")
    page.get_by_role("combobox").select_option("teach")
    page.get_by_role("link",name ="terms and conditions")
    page.locator("#terms").check()
    page.get_by_role("button",name="Sign In").click()
    time.sleep(10)

def test_incorrect_credentials(playwright):
    browser=  playwright.chromium.launch(headless=False)
    context= browser.new_context()
    page=  context.new_page()
    page.goto("https://rahulshettyacademy.com/loginpagePractise/")
    page.get_by_label("Username:").fill("rahulshettyacademy")
    page.get_by_label("Password:").fill("dummybaba")
    page.get_by_role("combobox").select_option("teach")
    page.get_by_role("link", name="terms and conditions")
    page.locator("#terms").check()
    page.get_by_role("button", name="Sign In").click()
    expect(page.get_by_text("Incorrect username/password.")).to_be_visible()

def test_firefoxbrowser(playwright:Playwright):
    browser= playwright.firefox.launch(headless=False)
    context=browser.new_context()
    page = context.new_page()
    page.goto("https://rahulshettyacademy.com/loginpagePractise/")
    page.get_by_label("Username:").fill("rahulshettyacademy")
    page.get_by_label("Password:").fill("dummybaba")
    page.get_by_role("combobox").select_option("teach")
    page.get_by_role("link", name="terms and conditions")
    page.locator("#terms").check()
    page.get_by_role("button", name="Sign In").click()
    expect(page.get_by_text("Incorrect username/password.")).to_be_visible()

