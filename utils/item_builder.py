#utils/item_builder.py
'''
form item 组件请求体构建器
字段分层依据：模板默认值/ 框架生成ID / 可覆盖字段业务
'''

import copy
import time

from data.item_templates import TEMPLATES, SYNC_MAPS

def build_item(type_id, form_key, overrides) -> dict:
    item = copy.deepcopy(TEMPLATES[type_id])
    t = int(time.time() * 1000)
    item_id = type_id.lower() + str(t)
    item['formItemId'] = item_id
    item['scheme']['formId'] = item_id
    item['scheme']['vModel'] = item_id
    item['scheme']['config']['renderKey'] = item_id + str(t)

    for key, value in overrides.items():
        for path in SYNC_MAPS[type_id][key]:
            keys = path.split(".")
            node = item
            for k in keys[:-1]:
               node = node[k]
            node[keys[-1]] = value

    item['formKey'] = form_key
    return item
