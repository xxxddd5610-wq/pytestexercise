#表单发布测试

import pytest
from conftest import load_cases
from utils import item_builder, assert_util

cases = load_cases("form_publish_cases.yaml")

class TestFormPublish:
    @pytest.mark.parametrize("case", cases, ids=[c['case_name'] for c in cases])
    def test_form_publish(self, case, form_api, item_api, get_form_key):

        #添加组件
        item = item_builder.build_item(case['type_id'], get_form_key, case['overrides'])
        item_api.item_create(item)

        #发请求
        response = form_api.publish_form(get_form_key)

        #断言
        assert_util.assert_http_status(response.status_code, case['expect_status'])

        res_json = response.json()

        assert_util.assert_code(res_json['code'], case['expect_code'])


