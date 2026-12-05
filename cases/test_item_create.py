#创建组件用例

import pytest

from conftest import load_cases
from utils.item_builder import build_item
from utils import assert_util

cases = load_cases("item_create_cases.yaml")

class TestItemCreate:
    @pytest.mark.parametrize("case", cases, ids=[c['case_name'] for c in cases])
    def test_item_create(self, case, item_api, get_form_key, auto_clean_form):

        item = build_item(case['type_id'], get_form_key, case['overrides'])

        response = item_api.item_create(item)

        #断言http状态码
        assert_util.assert_http_status(response.status_code, 200)

        res_json = response.json()

        #断言code
        assert_util.assert_code(res_json['code'], 200)

        #断言字段存在
        SUCCESS_CODE = 200
        if SUCCESS_CODE == res_json['code']:
            assert "itemDataId" in res_json['data'], f"字段itemDataId不存在"

        #清理数据
        auto_clean_form(get_form_key)


