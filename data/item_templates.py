TEMPLATES = {
    "INPUT": {
    "type": "INPUT",
    "label": "单行文本",
    "required": True,
    "placeholder": "请输入单行文本",
    "regList": [],
    "showLabel": True,
    "span": 24,
    "scheme": {
        "typeId": "INPUT",
        "config": {
            "label": "单行文本",
            "labelWidth": None,
            "showLabel": True,
            "changeTag": True,
            "tag": "t-input",
            "tagIcon": "input",
            "required": True,
            "span": 24,
            "regList": [],
            "prepend": "",
            "append": "",
            "dataType": {
                "type": "",
                "message": ""
            }
        },
        "placeholder": "请输入单行文本",
        "style": {
            "width": "100%"
        },
        "clearable": True,
        "prefix-icon": "",
        "suffix-icon": "",
        "minlength": None,
        "maxlength": None,
        "show-word-limit": False,
        "readonly": False,
        "disabled": False,
        "notRepeat": False
    }
},
    "NUMBER": {
    "type": "NUMBER",
    "label": "数字组件",
    "required": True,
    "placeholder": "请输入数字组件",
    "regList": [],
    "showLabel": True,
    "span": 24,
    "scheme": {
        "typeId": "NUMBER",
        "config": {
            "label": "数字组件",
            "labelWidth": None,
            "showLabel": True,
            "changeTag": True,
            "tag": "t-number",
            "tagIcon": "number",
            "required": True,
            "span": 24,
            "regList": []
        },
        "placeholder": "请输入数字组件",
        "style": {
            "width": "100%"
        },
        "min": None,
        "max": 100000000,
        "step": 1,
        "precision": None,
        "disabled": False
    }
}
}


SYNC_MAPS = {
    "INPUT": {
        "label": ["label", "scheme.config.label"],
         "placeholder": ["placeholder", "scheme.placeholder"],
         "required": ["required", "scheme.config.required"],
         "regList": ["regList", "scheme.config.regList"],
         "defaultValue": ["defaultValue", "scheme.config.defaultValue"],
         "minlength": ["scheme.minlength"],
         "maxlength": ["scheme.maxlength"],
         "readonly": ["scheme.readonly"],
         "disabled": ["scheme.disabled"],
         "clearable": ["scheme.clearable"],
         "prefix-icon": ["scheme.prefix-icon"],
         "suffix-icon": ["scheme.suffix-icon"],
         "show-word-limit": ["scheme.show-word-limit"],
         "notRepeat": ["scheme.notRepeat"],
         "dataType": ["scheme.config.dataType"]
    },
    "NUMBER": {
        "label": ["label", "scheme.config.label"],
        "placeholder": ["placeholder", "scheme.placeholder"],
        "required": ["required", "scheme.config.required"],
        "regList": ["regList", "scheme.config.regList"],
        "showLabel": ["showLabel", "scheme.config.showLabel"],
        "defaultValue": ["defaultValue", "scheme.config.defaultValue"],
        "hideType": ["hideType", "scheme.config.hideType"],
        "min": ["scheme.min"],
        "max": ["scheme.max"],
        "step": ["scheme.step"],
        "precision": ["scheme.precision"]
    }
}