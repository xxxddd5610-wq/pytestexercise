#登录测试
import pytest

from conftest import load_cases
from utils import assert_util

cases = load_cases("login_cases.yaml")

class TestLogin:
    #数据
    @pytest.mark.parametrize("case", cases, ids=[c['desc'] for c in cases])
    def test_login(self, case, login_api):

        #发请求
        response = login_api.login(case)
        #断言
        assert_util.assert_http_status(response.status_code, case['expect_status'])

        res_json = response.json()

        assert_util.assert_code(res_json['code'], case['expect_code'])
