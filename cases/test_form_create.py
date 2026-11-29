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
    def test_form_create(self, case, form_api, db_cur, db_conn):

        #发请求
        response = form_api.create_form(case)
        #断言http状态码
        assert_util.assert_http_status(response.status_code, case['expect_status'])

        res_json = response.json()
        #断言业务code
        assert_util.assert_code(res_json['code'], case['expect_code'])
        #断言字段field
        assert_util.assert_field(res_json, case['expect_field'])


        # SUCCESS_CODE = 200
        # #确认落库(数据库方法)
        # if res_json['code'] == SUCCESS_CODE:
        #     target_key = res_json['data']['formKey']
        #     sql = "SELECT form_key FROM fm_user_form WHERE form_key = %s"
        #     start = time.time()
        #     row = None
        #     while time.time() - start < 5:
        #         db_conn.commit()
        #         db_cur.execute(sql, (target_key,))
        #         row = db_cur.fetchone()
        #         if row:
        #             break
        #         time.sleep(0.3)
        #
        #     assert row is not None, f"落库失败，未查到表单名：{res_json['data']['formKey']}"
        #     assert row['form_key'] == res_json['data']['formKey']

        #确认落库（查询接口方法-添加的表单能够直接被查到）