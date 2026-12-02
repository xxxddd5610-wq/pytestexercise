#创建组件用例

import pytest

from conftest import load_cases
from utils.item_builder import build_item
from utils import assert_util

cases = load_cases("item_cases.yaml")

class TestItemCreate:
    @pytest.mark.parametrize("case", cases, ids=[c['case_name'] for c in cases])
    def test_item_create(self, case, item_api, get_form_key, db_cur, db_conn):

        item = build_item(case['type_id'], get_form_key, case['overrides'])

        response = item_api.item_create(item)

        #断言http状态码
        assert_util.assert_http_status(response.status_code, 200)

        res_json = response.json()

        #断言code
        assert_util.assert_code(res_json['code'], 200)

        #清理数据
        # sql = "delete from fm_user_form where form_key = %s"
        # db_cur.execute(sql, (get_form_key,))
        # db_conn.commit()

