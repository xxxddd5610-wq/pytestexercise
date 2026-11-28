#通用校验工具

#校验http状态码
def assert_http_status(actual_status, expect_status):
    assert actual_status == expect_status, f"实际HTTP状态码为：{actual_status} " \
                                           f"预期HTTP状态码为：{expect_status}"

#校验业务状态码
def assert_code(actual_code, expect_code):
    assert actual_code == expect_code, f"实际业务状态码为{actual_code} " \
                                       f"预期业务状态码为{expect_code}"

#字段值校验
def has_key_recursive(response, expect_field):
    if isinstance(response, dict):
        if expect_field in response:
            return True

        for value in response.values():
            if has_key_recursive(value, expect_field):
                return True

    return False

def assert_field(response, expect_field):
    assert has_key_recursive(response, expect_field) is True, f"字段{expect_field}不存在"
