from playwright.sync_api import Playwright
class Apiutils:

   orders ={"orders":[{"country":"India","productOrderedId":"68a961459320a140fe1ca57a"}]}

   def auth(self, playwright:Playwright):
      api=  playwright.request.new_context(base_url="https://rahulshettyacademy.com/client/#/auth/login")
      response=api.post("api/ecom/auth/login", data ={"userEmail":"trendsnowofficial@gmail.com","userPassword":"Password@4"},
                     )
      assert response.ok
      print(response.json())
      responseBody  = response.json()
      return responseBody["token"]

   def login_api(self,playwright:Playwright):
       Token=self.auth(playwright)
       api_request =playwright.request.new_context(base_url="https://rahulshettyacademy.com/client/#/auth/login")
       response=api_request.post("api/ecom/order/create-order",data = self.orders
                      ,headers = {"Authorization" : Token,
                      "content-Type" :"application/json"})
       print( response.json())

