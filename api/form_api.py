#表单请求

from api.base_api import BaseApi

class FormApi(BaseApi):
    def create_form(self, case):

        data = {
            "description": case['description'],
            "name": case['name'],
            "type": case['type'],
            "folderId": case['folderId']
        }

        return self.post("/user/form/create", json=data)

    def check_form(self):
        return self.get("/user/form/page")