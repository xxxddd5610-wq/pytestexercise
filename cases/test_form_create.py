#创建表单测试

import pytest

from utils import assert_util
from conftest import load_cases

#数据
cases = load_cases("form_create_cases.yaml")

class TestFormCreate:
    #参数化
    @pytest.mark.parametrize("case", cases, ids=[c['desc'] for c in cases])
    def test_form_create(self, case, form_api):

        #发请求
        response = form_api.create_form(case)

        #断言
        #http
        assert_util.assert_http_status(response.status_code, case['expect_status'])

        res_json = response.json()

        #code
        assert_util.assert_code(res_json['code'], case['expect_code'])

        #field
        assert_util.assert_field(res_json, case['expect_field'])