from playwright.sync_api import Playwright

order_payload ={"orders":[{"country":"India","productOrderedId":"68a961459320a140fe1ca57a"}]}

class API:

    def get_Token(self,playwright:Playwright,user_credentials):
        user_email =user_credentials["user_Email"]
        user_password =user_credentials["user_Password"]
        api_newcontext=playwright.request.new_context(base_url="https://rahulshettyacademy.com")
        response = api_newcontext.post("/api/ecom/auth/login",data={"user_Email":user_email ,"user_Password": user_password })
        assert response.ok
        print(response.json())
        Response_body= response.json()
        return Response_body["token"]

    def create_order(self,playwright:Playwright,user_credentials):
          token= self.get_Token(playwright,user_credentials)
          api_newcontext=playwright.request.new_context(base_url="https://rahulshettyacademy.com")
          response =api_newcontext.post("api/ecom/order/create-order",data=order_payload,
                              headers={"Authorization": token, "Content-Type": "application/json"})
          print(response.json())
          response_body= response.json()
          order_Id=response_body["orders"][0]
          return order_Id
