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

    #查询
    def check_form(self, name):
        params = {
            "name": name,
            "folderId": 0
        }
        return self.get("/user/form/page", params=params)

    #删除
    def delete_form(self, formKey):
        data = {
            "formKey": formKey
        }
        return self.post("/user/form/logic/delete", json=data)

    def publish_form(self, formKey):
        data = {
            "formKey": formKey
        }
        return self.post("/user/form/publish", json=data)