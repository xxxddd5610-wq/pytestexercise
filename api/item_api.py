#组件相关请求

from api.base_api import BaseApi


class ItemApi(BaseApi):
    def item_create(self, item):

        return self.post("/user/form/item/create", json=item)

