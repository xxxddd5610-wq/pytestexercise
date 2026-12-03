#创建表单测试

import pytest

from utils import assert_util
from conftest import load_cases

#数据
cases = load_cases("form_create_cases.yaml")

class TestFormCreate:
    #参数化
    @pytest.mark.parametrize("case", cases, ids=[c['case_name'] for c in cases])
    def test_form_create(self, case, form_api, check_form_api, auto_clean_form):

        #发请求
        response = form_api.create_form(case)

        res_json = response.json()

        #断言http状态码
        assert_util.assert_http_status(response.status_code, case['expect_status'])

        #断言业务code
        assert_util.assert_code(res_json['code'], case['expect_code'])

        #提取formkey
        formkey = None
        if res_json:
            data = res_json.get("data")
            if isinstance(data, dict):
                formkey = res_json.get("data", {}).get("formKey")
                auto_clean_form(formkey)

        SUCCESS_CODE = 200
        if res_json and res_json['code'] == SUCCESS_CODE:

            # 断言字段field
            assert_util.assert_field(res_json, case['expect_field'])

            #确认落库（接口详情方法-添加的表单能够直接被找到）
            detail_res = check_form_api.check_form(formkey)

            assert detail_res.json()['data']['formKey'] == formkey, f"表单:{formkey} 落库失败"



