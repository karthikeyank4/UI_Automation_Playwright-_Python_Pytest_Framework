import time

from playwright.sync_api import Page, expect


def test_anotherlocator(page:Page):
    # Placeholder Locator
    # page.goto("https://rahulshettyacademy.com/AutomationPractice/")
    # expect(page.get_by_placeholder("Hide/Show Example")).to_be_visible()
    # page.get_by_role("button",name ="Hide").click()
    # expect(page.get_by_placeholder("Hide/Show Example")).to_be_hidden()
    #
    # # Alert
    # page.get_by_role("button",name ="Confirm").click()
    # page.on("dialog" ,lambda dialog: dialog.accept())
    # #iframe concept
    # pageFrame = page.frame_locator("#courses-iframe")
    # pageFrame.get_by_role("link",name="Learning paths").click()

    #webtable .
    # page.goto("https://rahulshettyacademy.com/seleniumPractise/#/offers")
    # for index in range(page.locator("th")):
    #     if page.locator("th").nth(index).filter(has_text="price").count>=0:
    #         pagerowcolumn=index
    #         print(f"the value of the column{pagerowcolumn}")
    #         break
    # ricerow = page.locator("tr").filter(has_text="rice")
    # expect(ricerow.locator("td").nth(pagerowcolumn)).to_have_text("37")


    # Mouse Hover
    page.goto("https://rahulshettyacademy.com/AutomationPractice/")
    page.locator("#mousehover").hover()
    page.get_by_role("link",name= "top").click()
    time.sleep(5)







