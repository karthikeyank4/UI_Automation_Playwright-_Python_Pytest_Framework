import time
from playwright.sync_api import Page, expect


def test_uivalidations(page:Page):
    page.goto("https://rahulshettyacademy.com/loginpagePractise/")
    page.get_by_label("Username:").fill("rahulshettyacademy")
    page.get_by_label("Password:").fill("learning")
    page.get_by_role("combobox").select_option("teach")
    page.get_by_role("link", name="terms and conditions")
    page.locator("#terms").check()
    page.get_by_role("button", name="Sign In").click()
    iphoneproduct= page.locator("app-card").filter(has_text="iphone X")
    iphoneproduct.get_by_role("button").click()
    nokiaproduct=page.locator("app-card").filter(has_text="Nokia Edge")
    nokiaproduct.get_by_role("button").click()
    page.get_by_text("Checkout").click()
    expect(page.locator(".media-body")).to_have_count(2)
    time.sleep(5)

def test_childscreen(page:Page):
    page.goto("https://rahulshettyacademy.com/loginpagePractise/")
    with page.expect_popup() as newpageinfo:
         page.locator(".blinkingText").click()
         childpage = newpageinfo.value
         text =  childpage.locator(".red").text_content()
         print(text)
         words =  text.split("at") #Please email us at mentor@rahulshettyacademy.com with below template to receive response
 #Please email us
#mentor@rahulshettyacademy.com
        # print(split_value[1])
         email=words[1].strip().split(" ")[0]
         print(email)
         assert email =="mentor@rahulshettyacademy.com"
