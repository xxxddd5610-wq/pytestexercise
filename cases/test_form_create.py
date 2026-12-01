#创建表单测试

import pytest
import time

from utils import assert_util
from conftest import load_cases

#数据
cases = load_cases("form_create_cases.yaml")

class TestFormCreate:
    #参数化
    @pytest.mark.parametrize("case", cases, ids=[c['desc'] for c in cases])
    def test_form_create(self, case, form_api, db_cur, db_conn, delete_api, check_form_api):

        #发请求
        response = form_api.create_form(case)
        #断言http状态码
        assert_util.assert_http_status(response.status_code, case['expect_status'])

        res_json = response.json()
        #断言业务code
        assert_util.assert_code(res_json['code'], case['expect_code'])
        #断言字段field
        assert_util.assert_field(res_json, case['expect_field'])

        SUCCESS_CODE = 200
        if res_json['code'] == SUCCESS_CODE:
            #确认落库（查询接口方法-添加的表单能够直接被查到）

            name = res_json['data']['name']
            res = check_form_api.check_form(name)

            formKey = res_json['data']['formKey']

            assert res.json()['data']['records'][0]['formKey'] == formKey, f"表单:{name} 落库失败"
            #数据清理
            #先调删除接口再删数据库

            delete_api.delete_form(formKey)

            sql = "delete from fm_user_form where is_deleted = 1"
            db_cur.execute(sql)
            db_conn.commit()
