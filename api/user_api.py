#取token

import os

from api.base_api import BaseApi
from utils.yaml_util import read_yaml

CONFIG = read_yaml(os.path.join(os.path.dirname(os.path.dirname(__file__)), "config", "config.yaml"))

class UserApi(BaseApi):
    def get_token(self):

        data = {
            "account": CONFIG['env']['account'],
            "password": CONFIG['env']['password']
        }

        return self.post("/login/account", json=data)