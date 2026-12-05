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
},
    "DATE": {
    "type": "DATE",
    "label": "日期时间",
    "defaultValue": None,
    "required": True,
    "placeholder": "请选择日期时间",
    "regList": [],
    "showLabel": True,
    "span": 24,
    "scheme": {
        "typeId": "DATE",
        "config": {
            "label": "日期时间",
            "tag": "t-date-time",
            "tagIcon": "date",
            "defaultNowTime": False,
            "defaultValue": None,
            "showLabel": True,
            "labelWidth": None,
            "span": 24,
            "required": True,
            "regList": [],
            "changeTag": True
        },
        "placeholder": "请选择日期时间",
        "type": "date",
        "style": {
            "width": "100%"
        },
        "disabled": False,
        "clearable": True,
        "format": "yyyy-MM-dd",
        "value-format": "yyyy-MM-dd",
        "readonly": False
    }
},
    "TEXTAREA": {
        "type": "TEXTAREA",
        "label": "多行文本",
        "required": True,
        "placeholder": "请输入多行文本",
        "regList": [],
        "showLabel": True,
        "span": 24,
        "scheme": {
            "typeId": "TEXTAREA",
            "config": {
                "label": "多行文本",
                "labelWidth": None,
                "showLabel": True,
                "tag": "el-input",
                "tagIcon": "textarea",
                "required": True,
                "span": 24,
                "regList": [],
                "changeTag": True
            },
            "type": "textarea",
            "placeholder": "请输入多行文本",
            "autosize": {
                "minRows": 4,
                "maxRows": 4
            },
            "style": {
                "width": "100%"
            },
            "minlength": None,
            "maxlength": None,
            "show-word-limit": False,
            "readonly": False,
            "disabled": False
        }
    },
    "RATE": {
        "type": "RATE",
        "label": "评分组件",
        "defaultValue": 0,
        "required": True,
        "placeholder": "",
        "regList": [],
        "showLabel": True,
        "span": 24,
        "scheme": {
            "typeId": "RATE",
            "config": {
                "label": "评分组件",
                "tag": "t-rate",
                "tagIcon": "rate",
                "defaultValue": 0,
                "span": 24,
                "showLabel": True,
                "showRegList": False,
                "labelWidth": None,
                "required": True,
                "regList": [],
                "changeTag": True
            },
            "style": {},
            "max": 5,
            "allow-half": False,
            "show-text": False,
            "show-score": False,
            "disabled": False
        }
    },
    "UPLOAD": {
        "type": "UPLOAD",
        "label": "文件上传",
        "defaultValue": None,
        "required": True,
        "placeholder": "",
        "regList": [],
        "showLabel": True,
        "span": 24,
        "scheme": {
            "typeId": "UPLOAD",
            "config": {
                "label": "文件上传",
                "tag": "t-upload",
                "tagIcon": "upload",
                "defaultValue": None,
                "showLabel": True,
                "showRegList": False,
                "labelWidth": None,
                "required": True,
                "span": 24,
                "showTip": False,
                "buttonText": "点击上传",
                "regList": [],
                "changeTag": True,
                "fileSize": 10,
                "sizeUnit": "MB"
            },
            "action": "/form/file/upload/AJ04lULk",
            "disabled": False,
            "accept": "",
            "name": "file",
            "auto-upload": True,
            "list-type": "text",
            "limit": 2,
            "multiple": False
        }
    },
    "IMAGE_UPLOAD": {
        "type": "IMAGE_UPLOAD",
        "label": "图片上传",
        "defaultValue": "[]",
        "required": True,
        "placeholder": "",
        "regList": [],
        "showLabel": True,
        "span": 24,
        "scheme": {
            "typeId": "IMAGE_UPLOAD",
            "config": {
                "label": "图片上传",
                "tag": "t-image-upload",
                "tagIcon": "image-upload",
                "defaultValue": [],
                "showLabel": True,
                "showRegList": False,
                "labelWidth": None,
                "required": True,
                "span": 24,
                "showTip": False,
                "buttonText": "点击上传",
                "regList": [],
                "changeTag": True,
                "fileSize": 10,
                "sizeUnit": "MB"
            },
            "action": "/form/file/upload/AJ04lULk",
            "disabled": False,
            "accept": "image/*",
            "name": "file",
            "auto-upload": True,
            "limit": 2,
            "multiple": False
        }
    },
    "SORT": {
        "type": "SORT",
        "label": "排序题型",
        "defaultValue": "[]",
        "required": True,
        "placeholder": "",
        "regList": [],
        "showLabel": True,
        "span": 24,
        "scheme": {
            "typeId": "SORT",
            "config": {
                "label": "排序题型",
                "tag": "t-sort",
                "tagIcon": "sort",
                "defaultValue": [],
                "span": 24,
                "showLabel": True,
                "showRegList": False,
                "labelWidth": None,
                "required": True,
                "regList": [],
                "changeTag": True
            },
            "sortList": [
                {
                    "value": 1,
                    "label": "排序1"
                },
                {
                    "value": 2,
                    "label": "排序2"
                }
            ],
            "style": {}
        }
    },
    "SLIDER": {
        "type": "SLIDER",
        "label": "滑块组件",
        "defaultValue": 0,
        "required": True,
        "placeholder": "",
        "regList": [],
        "showLabel": True,
        "span": 24,
        "scheme": {
            "typeId": "SLIDER",
            "config": {
                "label": "滑块组件",
                "tag": "t-slider",
                "tagIcon": "slider",
                "defaultValue": 0,
                "span": 24,
                "showLabel": True,
                "showRegList": False,
                "labelWidth": None,
                "required": True,
                "regList": [],
                "changeTag": True
            },
            "style": {},
            "max": 100,
            "min": 0,
            "step": 1
        }
    },
    "SELECT": {
        "type": "SELECT",
        "label": "下拉选择",
        "required": True,
        "placeholder": "请选择下拉选择",
        "regList": [],
        "showLabel": True,
        "span": 24,
        "scheme": {
            "typeId": "SELECT",
            "config": {
                "label": "下拉选择",
                "showLabel": True,
                "labelWidth": None,
                "tag": "t-select",
                "tagIcon": "select",
                "mobileTag": "mobile-t-select",
                "span": 24,
                "required": True,
                "regList": [],
                "changeTag": True,
                "optionsType": 0,
                "dynamicOptions": {
                    "url": "",
                    "dataPath": "",
                    "valueField": "",
                    "labelField": ""
                },
                "options": [
                    {
                        "label": "选项一",
                        "value": 1
                    },
                    {
                        "label": "选项二",
                        "value": 2
                    }
                ]
            },
            "placeholder": "请选择下拉选择",
            "style": {
                "width": "100%"
            },
            "clearable": True,
            "disabled": False,
            "filterable": False,
            "multiple": False
        }
    },
    "CASCADER": {
        "type": "CASCADER",
        "label": "级联选择",
        "defaultValue": "[]",
        "required": True,
        "placeholder": "请选择级联选择",
        "regList": [],
        "showLabel": True,
        "span": 24,
        "scheme": {
            "typeId": "CASCADER",
            "config": {
                "label": "级联选择",
                "url": "",
                "method": "get",
                "dataKey": "list",
                "showLabel": True,
                "labelWidth": None,
                "tag": "t-cascader",
                "tagIcon": "cascader",
                "defaultValue": [],
                "span": 24,
                "required": True,
                "regList": [],
                "changeTag": True,
                "optionsType": 0,
                "dynamicOptions": {
                    "url": "",
                    "dataPath": "",
                    "valueField": "",
                    "labelField": "",
                    "childrenField": ""
                },
                "options": [
                    {
                        "id": 1,
                        "value": 1,
                        "label": "选项1",
                        "children": [
                            {
                                "id": 2,
                                "value": 2,
                                "label": "选项1-1"
                            }
                        ]
                    }
                ]
            },
            "placeholder": "请选择级联选择",
            "style": {
                "width": "100%"
            },
            "props": {
                "props": {
                    "multiple": False,
                    "label": "label",
                    "value": "value",
                    "children": "children"
                }
            },
            "show-all-levels": True,
            "disabled": False,
            "clearable": True,
            "filterable": False,
            "separator": "/"
        }
    },
    "RADIO": {
        "type": "RADIO",
        "label": "单选框组",
        "required": True,
        "placeholder": "",
        "regList": [],
        "showLabel": True,
        "span": 24,
        "scheme": {
            "typeId": "RADIO",
            "config": {
                "label": "单选框组",
                "labelWidth": None,
                "showLabel": True,
                "showRegList": False,
                "tag": "t-radio-group",
                "tagIcon": "radio",
                "changeTag": True,
                "inline": True,
                "span": 24,
                "optionType": "default",
                "regList": [],
                "required": True,
                "border": False,
                "otherRequired": True,
                "showVoteResult": False,
                "optionsType": 0,
                "dynamicOptions": {
                    "url": "",
                    "dataPath": "",
                    "valueField": "",
                    "labelField": ""
                },
                "options": [
                    {
                        "label": "选项一",
                        "value": 1,
                        "quotaSetting": None
                    },
                    {
                        "label": "选项二",
                        "value": 2,
                        "quotaSetting": None
                    }
                ],
                "quotaBlankWarning": "",
                "quotaCycleRule": "fixed",
                "hideQuota": False,
                "hideChoiceWhenQuotaEmpty": False,
                "quotaRecoverable": True
            },
            "style": {},
            "size": "medium",
            "disabled": False
        }
    },
    "CHECKBOX": {
        "type": "CHECKBOX",
        "label": "多选框组",
        "defaultValue": "[]",
        "required": True,
        "placeholder": "",
        "regList": [],
        "showLabel": True,
        "span": 24,
        "scheme": {
            "typeId": "CHECKBOX",
            "config": {
                "label": "多选框组",
                "tag": "t-checkbox-group",
                "tagIcon": "checkbox",
                "defaultValue": [],
                "span": 24,
                "showLabel": True,
                "inline": False,
                "showRegList": True,
                "labelWidth": None,
                "optionType": "default",
                "required": True,
                "regList": [],
                "changeTag": True,
                "border": False,
                "otherRequired": True,
                "showVoteResult": False,
                "optionsType": 0,
                "dynamicOptions": {
                    "url": "",
                    "dataPath": "",
                    "valueField": "",
                    "labelField": ""
                },
                "options": [
                    {
                        "label": "选项一",
                        "value": 1,
                        "quotaSetting": None
                    },
                    {
                        "label": "选项二",
                        "value": 2,
                        "quotaSetting": None
                    }
                ],
                "exclusiveChoiceApiCodes": [],
                "withExclusiveChoice": False,
                "quotaBlankWarning": "",
                "quotaCycleRule": "fixed",
                "hideQuota": False,
                "hideChoiceWhenQuotaEmpty": False,
                "quotaRecoverable": True
            },
            "style": {},
            "size": "medium",
            "min": None,
            "max": None,
            "disabled": False
        }
    },
    "IMAGE_SELECT": {
        "type": "IMAGE_SELECT",
        "label": "图片选择",
        "defaultValue": None,
        "required": True,
        "placeholder": "",
        "regList": [],
        "showLabel": True,
        "span": 24,
        "scheme": {
            "typeId": "IMAGE_SELECT",
            "config": {
                "label": "图片选择",
                "showLabel": True,
                "labelWidth": None,
                "defaultValue": None,
                "showDefaultValue": True,
                "showRequired": True,
                "showClearable": False,
                "showRegList": False,
                "showVoteResult": False,
                "tag": "t-image-select",
                "tagIcon": "image-select",
                "span": 24,
                "required": True,
                "regList": [],
                "changeTag": True,
                "options": [
                    {
                        "label": "选项一",
                        "value": 1
                    }
                ]
            },
            "multiple": False,
            "style": {
                "width": "100%"
            }
        }
    },
    "DIVIDER": {
        "type": "DIVIDER",
        "label": "分割线",
        "defaultValue": "",
        "required": False,
        "placeholder": "",
        "regList": [],
        "showLabel": False,
        "span": 24,
        "displayType": True,
        "scheme": {
            "typeId": "DIVIDER",
            "config": {
                "label": "分割线",
                "defaultValue": "",
                "displayType": True,
                "showLabel": False,
                "showDefaultValue": False,
                "showRequired": False,
                "showClearable": False,
                "showRegList": False,
                "tag": "t-divider",
                "tagIcon": "divider",
                "span": 24,
                "required": False,
                "regList": [],
                "changeTag": False
            },
            "color": "#dcdfe6",
            "content": "",
            "style": {
                "width": "100%"
            }
        }
    },
    "IMAGE": {
        "type": "IMAGE",
        "label": "图片展示",
        "required": False,
        "placeholder": "",
        "regList": [],
        "showLabel": False,
        "span": 24,
        "displayType": True,
        "scheme": {
            "typeId": "IMAGE",
            "config": {
                "label": "图片展示",
                "showLabel": False,
                "displayType": True,
                "labelWidth": None,
                "showDefaultValue": False,
                "showRequired": False,
                "showClearable": False,
                "showRegList": False,
                "tag": "t-image",
                "tagIcon": "image",
                "span": 24,
                "required": False,
                "regList": [],
                "changeTag": True,
                "error": "image"
            },
            "style": {
                "width": "100%"
            },
            "src": "",
            "fit": "contain",
            "alt": ""
        }
    },
    "IMAGE_CAROUSEL": {
        "type": "IMAGE_CAROUSEL",
        "label": "图片轮播",
        "defaultValue": None,
        "required": False,
        "placeholder": "",
        "regList": [],
        "showLabel": False,
        "span": 24,
        "displayType": True,
        "scheme": {
            "typeId": "IMAGE_CAROUSEL",
            "config": {
                "label": "图片轮播",
                "showLabel": False,
                "displayType": True,
                "imageFit": "contain",
                "height": 300,
                "labelWidth": None,
                "defaultValue": None,
                "showDefaultValue": False,
                "showRequired": False,
                "showClearable": False,
                "showRegList": False,
                "tag": "t-image-carousel",
                "tagIcon": "image-carousel",
                "span": 24,
                "required": False,
                "regList": [],
                "changeTag": True,
                "options": [
                    {
                        "label": "文字",
                        "image": ""
                    }
                ]
            },
            "style": {
                "width": "100%"
            }
        }
    },
    "DESC_TEXT": {
        "type": "DESC_TEXT",
        "label": "文字描述",
        "defaultValue": "",
        "required": False,
        "placeholder": "",
        "regList": [],
        "span": 24,
        "displayType": True,
        "scheme": {
            "typeId": "DESC_TEXT",
            "config": {
                "label": "文字描述",
                "defaultValue": "",
                "displayType": True,
                "showDefaultValue": False,
                "showRequired": False,
                "showClearable": False,
                "showRegList": False,
                "tag": "desc-text",
                "tagIcon": "rich-text",
                "span": 24,
                "required": False,
                "regList": [],
                "changeTag": False
            },
            "content": "描述文字",
            "style": {
                "width": "100%"
            }
        }
    },
    "SIGN_PAD": {
        "type": "SIGN_PAD",
        "label": "手写签名",
        "defaultValue": "",
        "required": True,
        "placeholder": "",
        "regList": [],
        "showLabel": True,
        "span": 24,
        "scheme": {
            "typeId": "SIGN_PAD",
            "config": {
                "label": "手写签名",
                "defaultValue": "",
                "showLabel": True,
                "showDefaultValue": True,
                "showRequired": True,
                "showClearable": False,
                "showRegList": False,
                "tag": "sign-pad",
                "mobileTag": "mobile-sign-pad",
                "tagIcon": "sign-pad",
                "span": 24,
                "required": True,
                "regList": [],
                "changeTag": False
            },
            "color": "#000000",
            "style": {
                "width": "100%"
            },
            "action": "/form/file/upload/AJ04lULk",
            "textConfig": {
                "tips": "请在上面区域完成签名 然后点击确\"确认\"按钮",
                "clearBtnText": "清除",
                "confirmBtnText": "确认",
                "backBtnText": "回撤",
                "reSignBtnText": "重签"
            }
        }
    },
    "PROVINCE_CITY": {
        "type": "PROVINCE_CITY",
        "label": "省市联动",
        "required": True,
        "placeholder": "请选择省市县省市联动",
        "regList": [],
        "showLabel": True,
        "span": 24,
        "scheme": {
            "typeId": "PROVINCE_CITY",
            "config": {
                "label": "省市联动",
                "labelWidth": None,
                "showLabel": True,
                "changeTag": False,
                "tag": "province-city",
                "mobileTag": "mobile-province-city",
                "tagIcon": "city",
                "required": True,
                "span": 24,
                "showRegList": False,
                "requireDetailAddr": False,
                "regList": []
            },
            "placeholder": "请选择省市县省市联动",
            "style": {
                "width": "100%"
            }
        }
    },
    "INPUT_MAP": {
        "type": "INPUT_MAP",
        "label": "地理位置",
        "required": True,
        "placeholder": "请选择位置地理位置",
        "regList": [],
        "showLabel": True,
        "span": 24,
        "scheme": {
            "typeId": "INPUT_MAP",
            "config": {
                "label": "地理位置",
                "labelWidth": None,
                "showLabel": True,
                "changeTag": False,
                "mobileTag": "input-map",
                "tag": "input-map",
                "tagIcon": "map",
                "required": True,
                "span": 24,
                "showRegList": False,
                "regList": []
            },
            "placeholder": "请选择位置地理位置",
            "style": {
                "width": "100%"
            },
            "longAndLat": False
        }
    },
    "PHONE_VERIFICATION": {
        "type": "PHONE_VERIFICATION",
        "label": "手机验证",
        "required": True,
        "placeholder": "请完成手机验证",
        "regList": [],
        "showLabel": True,
        "span": 24,
        "scheme": {
            "typeId": "PHONE_VERIFICATION",
            "config": {
                "label": "手机验证",
                "labelWidth": None,
                "showLabel": True,
                "changeTag": False,
                "tag": "phone-verification",
                "tagIcon": "mobile",
                "required": True,
                "span": 24,
                "showRegList": False,
                "regList": []
            },
            "placeholder": "请完成手机验证",
            "style": {
                "width": "100%"
            }
        }
    },
    "SUB_FORM": {
        "type": "SUB_FORM",
        "label": "子表单",
        "defaultValue": "[]",
        "required": True,
        "placeholder": "子表单",
        "regList": [],
        "showLabel": True,
        "span": 24,
        "scheme": {
            "typeId": "SUB_FORM",
            "config": {
                "label": "子表单",
                "labelWidth": None,
                "showLabel": True,
                "changeTag": False,
                "tag": "t-sub-form",
                "mobileTag": "mobile-t-sub-form",
                "tagIcon": "sub-form",
                "defaultValue": [],
                "required": True,
                "span": 24,
                "showRegList": False,
                "regList": []
            },
            "childList": [],
            "placeholder": "子表单",
            "style": {
                "width": "100%"
            }
        }
    },
    "MATRIX_INPUT": {
        "type": "MATRIX_INPUT",
        "label": "矩阵填空",
        "defaultValue": "{\"1\":{\"1\":null,\"2\":null,\"3\":null},\"2\":{\"1\":null,\"2\":null,\"3\":null},\"3\":{\"1\":null,\"2\":null,\"3\":null}}",
        "required": True,
        "placeholder": "矩阵填空",
        "regList": [],
        "showLabel": True,
        "span": 24,
        "scheme": {
            "typeId": "MATRIX_INPUT",
            "config": {
                "label": "矩阵填空",
                "labelWidth": None,
                "showLabel": True,
                "changeTag": False,
                "tag": "matrix-input",
                "mobileTag": "mobile-matrix-input",
                "tagIcon": "Matrix-filling",
                "defaultValue": {
                    "1": {
                        "1": None,
                        "2": None,
                        "3": None
                    },
                    "2": {
                        "1": None,
                        "2": None,
                        "3": None
                    },
                    "3": {
                        "1": None,
                        "2": None,
                        "3": None
                    }
                },
                "required": True,
                "span": 24,
                "showRegList": False,
                "regList": []
            },
            "table": {
                "rows": [
                    {
                        "label": "矩阵行1",
                        "id": 1
                    },
                    {
                        "label": "矩阵行2",
                        "id": 2
                    },
                    {
                        "label": "矩阵行3",
                        "id": 3
                    }
                ],
                "columns": [
                    {
                        "label": "填空1",
                        "id": 1
                    },
                    {
                        "label": "填空2",
                        "id": 2
                    },
                    {
                        "label": "填空3",
                        "id": 3
                    }
                ]
            },
            "placeholder": "矩阵填空",
            "style": {
                "width": "100%"
            }
        }
    },
    "MATRIX_SELECT": {
        "type": "MATRIX_SELECT",
        "label": "矩阵选择",
        "defaultValue": "{}",
        "required": True,
        "placeholder": "矩阵选择",
        "regList": [],
        "showLabel": True,
        "span": 24,
        "scheme": {
            "typeId": "MATRIX_SELECT",
            "config": {
                "label": "矩阵选择",
                "labelWidth": None,
                "showLabel": True,
                "changeTag": False,
                "tag": "matrix-select",
                "mobileTag": "mobile-matrix-select",
                "tagIcon": "multiple-fill-blank",
                "defaultValue": {},
                "required": True,
                "span": 24,
                "showRegList": False,
                "regList": []
            },
            "table": {
                "rows": [
                    {
                        "label": "矩阵行1",
                        "id": 1
                    },
                    {
                        "label": "矩阵行2",
                        "id": 2
                    },
                    {
                        "label": "矩阵行3",
                        "id": 3
                    }
                ],
                "columns": [
                    {
                        "label": "选项1",
                        "id": 1
                    },
                    {
                        "label": "选项2",
                        "id": 2
                    },
                    {
                        "label": "选项3",
                        "id": 3
                    }
                ]
            },
            "multiple": False,
            "placeholder": "矩阵选择",
            "style": {
                "width": "100%"
            }
        }
    },
    "MATRIX_SCALE": {
        "type": "MATRIX_SCALE",
        "label": "矩阵量表",
        "defaultValue": "{\"1\":0,\"2\":0,\"3\":0}",
        "required": True,
        "placeholder": "矩阵量表",
        "regList": [],
        "showLabel": True,
        "span": 24,
        "scheme": {
            "typeId": "MATRIX_SCALE",
            "config": {
                "label": "矩阵量表",
                "labelWidth": None,
                "showLabel": True,
                "changeTag": False,
                "tag": "matrix-scale",
                "mobileTag": "mobile-matrix-scale",
                "tagIcon": "oil-table-chart",
                "defaultValue": {
                    "1": 0,
                    "2": 0,
                    "3": 0
                },
                "required": True,
                "span": 24,
                "showRegList": False,
                "regList": []
            },
            "table": {
                "rows": [
                    {
                        "label": "矩阵行1",
                        "id": 1
                    },
                    {
                        "label": "矩阵行2",
                        "id": 2
                    },
                    {
                        "label": "矩阵行3",
                        "id": 3
                    }
                ],
                "copyWriting": {
                    "max": "非常不满意",
                    "min": "非常满意"
                },
                "level": 5
            },
            "icon": "tduck-star",
            "placeholder": "矩阵量表",
            "style": {
                "width": "100%"
            }
        }
    },
    "PAGINATION": {
        "type": "PAGINATION",
        "label": "分页组件",
        "defaultValue": "分页",
        "required": False,
        "placeholder": "",
        "regList": [],
        "showLabel": False,
        "span": 24,
        "displayType": True,
        "scheme": {
            "typeId": "PAGINATION",
            "config": {
                "label": "分页组件",
                "defaultValue": "分页",
                "displayType": True,
                "showLabel": False,
                "showDefaultValue": False,
                "showRequired": False,
                "showClearable": False,
                "showRegList": False,
                "tag": "form-pagination",
                "tagIcon": "page",
                "span": 24,
                "required": False,
                "regList": [],
                "changeTag": False
            },
            "prev": True,
            "currPage": True,
            "totalPage": True,
            "currPageNum": 1,
            "totalPageNum": 1,
            "btnSize": "default",
            "textConfig": {
                "prevBtnText": "上一页",
                "nextBtnText": "下一页"
            },
            "style": {
                "width": "100%"
            }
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
    },
    "DATE": {
        "label": ["label", "scheme.config.label"],
        "placeholder": ["placeholder", "scheme.placeholder"],
        "required": ["required", "scheme.config.required"],
        "defaultValue": ["defaultValue", "scheme.config.defaultValue"],
        "regList": ["regList", "scheme.config.regList"],
        "showLabel": ["showLabel", "scheme.config.showLabel"],
        "format": ["scheme.format"],
        "value-format": ["scheme.value-format"]
    },
    "TEXTAREA": {
        "label": ["label", "scheme.config.label"],
        "required": ["required", "scheme.config.required"],
        "placeholder": ["placeholder", "scheme.placeholder"],
        "regList": ["regList", "scheme.config.regList"],
        "showLabel": ["showLabel", "scheme.config.showLabel"],
        "autosize": ["scheme.autosize"],
        "minlength": ["scheme.minlength"],
        "maxlength": ["scheme.maxlength"],
        "show-word-limit": ["scheme.show-word-limit"],
        "readonly": ["scheme.readonly"],
        "disabled": ["scheme.disabled"]
    },
    "RATE": {
        "label": ["label", "scheme.config.label"],
        "defaultValue": ["scheme.config.defaultValue"],
        "required": ["required", "scheme.config.required"],
        "placeholder": ["placeholder"],
        "regList": ["regList", "scheme.config.regList"],
        "showLabel": ["showLabel", "scheme.config.showLabel"],
        "max": ["scheme.max"],
        "allow-half": ["scheme.allow-half"],
        "show-text": ["scheme.show-text"],
        "show-score": ["scheme.show-score"],
        "disabled": ["scheme.disabled"]
    },
    "UPLOAD": {
        "label": ["label", "scheme.config.label"],
        "defaultValue": ["scheme.config.defaultValue"],
        "required": ["required", "scheme.config.required"],
        "placeholder": ["placeholder"],
        "regList": ["regList", "scheme.config.regList"],
        "showLabel": ["showLabel", "scheme.config.showLabel"],
        "disabled": ["scheme.disabled"],
        "accept": ["scheme.accept"],
        "name": ["scheme.name"],
        "auto-upload": ["scheme.auto-upload"],
        "list-type": ["scheme.list-type"],
        "limit": ["scheme.limit"],
        "multiple": ["scheme.multiple"],
        "showTip": ["scheme.config.showTip"],
        "buttonText": ["scheme.config.buttonText"],
        "fileSize": ["scheme.config.fileSize"],
        "sizeUnit": ["scheme.config.sizeUnit"]
    },
    "IMAGE_UPLOAD": {
        "label": ["label", "scheme.config.label"],
        "defaultValue": ["scheme.config.defaultValue"],
        "required": ["required", "scheme.config.required"],
        "placeholder": ["placeholder"],
        "regList": ["regList", "scheme.config.regList"],
        "showLabel": ["showLabel", "scheme.config.showLabel"],
        "disabled": ["scheme.disabled"],
        "accept": ["scheme.accept"],
        "name": ["scheme.name"],
        "auto-upload": ["scheme.auto-upload"],
        "limit": ["scheme.limit"],
        "multiple": ["scheme.multiple"],
        "showTip": ["scheme.config.showTip"],
        "buttonText": ["scheme.config.buttonText"],
        "fileSize": ["scheme.config.fileSize"],
        "sizeUnit": ["scheme.config.sizeUnit"]
    },
    "SORT": {
        "label": ["label", "scheme.config.label"],
        "defaultValue": ["scheme.config.defaultValue"],
        "required": ["required", "scheme.config.required"],
        "placeholder": ["placeholder"],
        "regList": ["regList", "scheme.config.regList"],
        "showLabel": ["showLabel", "scheme.config.showLabel"],
        "sortList": ["scheme.sortList"]
    },
    "SLIDER": {
        "label": ["label", "scheme.config.label"],
        "defaultValue": ["scheme.config.defaultValue"],
        "required": ["required", "scheme.config.required"],
        "placeholder": ["placeholder"],
        "regList": ["regList", "scheme.config.regList"],
        "showLabel": ["showLabel", "scheme.config.showLabel"],
        "max": ["scheme.max"],
        "min": ["scheme.min"],
        "step": ["scheme.step"]
    },
    "SELECT": {
        "label": ["label", "scheme.config.label"],
        "required": ["required", "scheme.config.required"],
        "placeholder": ["placeholder", "scheme.placeholder"],
        "regList": ["regList", "scheme.config.regList"],
        "showLabel": ["showLabel", "scheme.config.showLabel"],
        "clearable": ["scheme.clearable"],
        "disabled": ["scheme.disabled"],
        "filterable": ["scheme.filterable"],
        "multiple": ["scheme.multiple"],
        "optionsType": ["scheme.config.optionsType"],
        "dynamicOptions": ["scheme.config.dynamicOptions"],
        "options": ["scheme.config.options"]
    },
    "CASCADER": {
        "label": ["label", "scheme.config.label"],
        "defaultValue": ["scheme.config.defaultValue"],
        "required": ["required", "scheme.config.required"],
        "placeholder": ["placeholder", "scheme.placeholder"],
        "regList": ["regList", "scheme.config.regList"],
        "showLabel": ["showLabel", "scheme.config.showLabel"],
        "props": ["scheme.props"],
        "show-all-levels": ["scheme.show-all-levels"],
        "disabled": ["scheme.disabled"],
        "clearable": ["scheme.clearable"],
        "filterable": ["scheme.filterable"],
        "separator": ["scheme.separator"],
        "url": ["scheme.config.url"],
        "method": ["scheme.config.method"],
        "dataKey": ["scheme.config.dataKey"],
        "optionsType": ["scheme.config.optionsType"],
        "dynamicOptions": ["scheme.config.dynamicOptions"],
        "options": ["scheme.config.options"]
    },
    "RADIO": {
        "label": ["label", "scheme.config.label"],
        "required": ["required", "scheme.config.required"],
        "placeholder": ["placeholder"],
        "regList": ["regList", "scheme.config.regList"],
        "showLabel": ["showLabel", "scheme.config.showLabel"],
        "size": ["scheme.size"],
        "disabled": ["scheme.disabled"],
        "inline": ["scheme.config.inline"],
        "optionType": ["scheme.config.optionType"],
        "border": ["scheme.config.border"],
        "otherRequired": ["scheme.config.otherRequired"],
        "showVoteResult": ["scheme.config.showVoteResult"],
        "optionsType": ["scheme.config.optionsType"],
        "dynamicOptions": ["scheme.config.dynamicOptions"],
        "options": ["scheme.config.options"],
        "quotaBlankWarning": ["scheme.config.quotaBlankWarning"],
        "quotaCycleRule": ["scheme.config.quotaCycleRule"],
        "hideQuota": ["scheme.config.hideQuota"],
        "hideChoiceWhenQuotaEmpty": ["scheme.config.hideChoiceWhenQuotaEmpty"],
        "quotaRecoverable": ["scheme.config.quotaRecoverable"]
    },
    "CHECKBOX": {
        "label": ["label", "scheme.config.label"],
        "defaultValue": ["scheme.config.defaultValue"],
        "required": ["required", "scheme.config.required"],
        "placeholder": ["placeholder"],
        "regList": ["regList", "scheme.config.regList"],
        "showLabel": ["showLabel", "scheme.config.showLabel"],
        "size": ["scheme.size"],
        "min": ["scheme.min"],
        "max": ["scheme.max"],
        "disabled": ["scheme.disabled"],
        "inline": ["scheme.config.inline"],
        "optionType": ["scheme.config.optionType"],
        "border": ["scheme.config.border"],
        "otherRequired": ["scheme.config.otherRequired"],
        "showVoteResult": ["scheme.config.showVoteResult"],
        "optionsType": ["scheme.config.optionsType"],
        "dynamicOptions": ["scheme.config.dynamicOptions"],
        "options": ["scheme.config.options"],
        "exclusiveChoiceApiCodes": ["scheme.config.exclusiveChoiceApiCodes"],
        "withExclusiveChoice": ["scheme.config.withExclusiveChoice"],
        "quotaBlankWarning": ["scheme.config.quotaBlankWarning"],
        "quotaCycleRule": ["scheme.config.quotaCycleRule"],
        "hideQuota": ["scheme.config.hideQuota"],
        "hideChoiceWhenQuotaEmpty": ["scheme.config.hideChoiceWhenQuotaEmpty"],
        "quotaRecoverable": ["scheme.config.quotaRecoverable"]
    },
    "IMAGE_SELECT": {
        "label": ["label", "scheme.config.label"],
        "defaultValue": ["scheme.config.defaultValue"],
        "required": ["required", "scheme.config.required"],
        "placeholder": ["placeholder"],
        "regList": ["regList", "scheme.config.regList"],
        "showLabel": ["showLabel", "scheme.config.showLabel"],
        "multiple": ["scheme.multiple"],
        "showVoteResult": ["scheme.config.showVoteResult"],
        "options": ["scheme.config.options"]
    },
    "DIVIDER": {
        "label": ["label", "scheme.config.label"],
        "defaultValue": ["scheme.config.defaultValue"],
        "required": ["required", "scheme.config.required"],
        "placeholder": ["placeholder"],
        "regList": ["regList", "scheme.config.regList"],
        "showLabel": ["showLabel", "scheme.config.showLabel"],
        "color": ["scheme.color"],
        "content": ["scheme.content"]
    },
    "IMAGE": {
        "label": ["label", "scheme.config.label"],
        "required": ["required", "scheme.config.required"],
        "placeholder": ["placeholder"],
        "regList": ["regList", "scheme.config.regList"],
        "showLabel": ["showLabel", "scheme.config.showLabel"],
        "src": ["scheme.src"],
        "fit": ["scheme.fit"],
        "alt": ["scheme.alt"],
        "error": ["scheme.config.error"]
    },
    "IMAGE_CAROUSEL": {
        "label": ["label", "scheme.config.label"],
        "defaultValue": ["scheme.config.defaultValue"],
        "required": ["required", "scheme.config.required"],
        "placeholder": ["placeholder"],
        "regList": ["regList", "scheme.config.regList"],
        "showLabel": ["showLabel", "scheme.config.showLabel"],
        "imageFit": ["scheme.config.imageFit"],
        "height": ["scheme.config.height"],
        "options": ["scheme.config.options"]
    },
    "DESC_TEXT": {
        "label": ["label", "scheme.config.label"],
        "defaultValue": ["scheme.config.defaultValue"],
        "required": ["required", "scheme.config.required"],
        "placeholder": ["placeholder"],
        "regList": ["regList", "scheme.config.regList"],
        "content": ["scheme.content"]
    },
    "SIGN_PAD": {
        "label": ["label", "scheme.config.label"],
        "defaultValue": ["scheme.config.defaultValue"],
        "required": ["required", "scheme.config.required"],
        "placeholder": ["placeholder"],
        "regList": ["regList", "scheme.config.regList"],
        "showLabel": ["showLabel", "scheme.config.showLabel"],
        "color": ["scheme.color"],
        "textConfig": ["scheme.textConfig"]
    },
    "PROVINCE_CITY": {
        "label": ["label", "scheme.config.label"],
        "required": ["required", "scheme.config.required"],
        "placeholder": ["placeholder", "scheme.placeholder"],
        "regList": ["regList", "scheme.config.regList"],
        "showLabel": ["showLabel", "scheme.config.showLabel"],
        "requireDetailAddr": ["scheme.config.requireDetailAddr"]
    },
    "INPUT_MAP": {
        "label": ["label", "scheme.config.label"],
        "required": ["required", "scheme.config.required"],
        "placeholder": ["placeholder", "scheme.placeholder"],
        "regList": ["regList", "scheme.config.regList"],
        "showLabel": ["showLabel", "scheme.config.showLabel"],
        "longAndLat": ["scheme.longAndLat"]
    },
    "PHONE_VERIFICATION": {
        "label": ["label", "scheme.config.label"],
        "required": ["required", "scheme.config.required"],
        "placeholder": ["placeholder", "scheme.placeholder"],
        "regList": ["regList", "scheme.config.regList"],
        "showLabel": ["showLabel", "scheme.config.showLabel"]
    },
    "SUB_FORM": {
        "label": ["label", "scheme.config.label"],
        "defaultValue": ["scheme.config.defaultValue"],
        "required": ["required", "scheme.config.required"],
        "placeholder": ["placeholder", "scheme.placeholder"],
        "regList": ["regList", "scheme.config.regList"],
        "showLabel": ["showLabel", "scheme.config.showLabel"],
        "childList": ["scheme.childList"]
    },
    "MATRIX_INPUT": {
        "label": ["label", "scheme.config.label"],
        "defaultValue": ["scheme.config.defaultValue"],
        "required": ["required", "scheme.config.required"],
        "placeholder": ["placeholder", "scheme.placeholder"],
        "regList": ["regList", "scheme.config.regList"],
        "showLabel": ["showLabel", "scheme.config.showLabel"],
        "table": ["scheme.table"]
    },
    "MATRIX_SELECT": {
        "label": ["label", "scheme.config.label"],
        "defaultValue": ["scheme.config.defaultValue"],
        "required": ["required", "scheme.config.required"],
        "placeholder": ["placeholder", "scheme.placeholder"],
        "regList": ["regList", "scheme.config.regList"],
        "showLabel": ["showLabel", "scheme.config.showLabel"],
        "table": ["scheme.table"],
        "multiple": ["scheme.multiple"]
    },
    "MATRIX_SCALE": {
        "label": ["label", "scheme.config.label"],
        "defaultValue": ["scheme.config.defaultValue"],
        "required": ["required", "scheme.config.required"],
        "placeholder": ["placeholder", "scheme.placeholder"],
        "regList": ["regList", "scheme.config.regList"],
        "showLabel": ["showLabel", "scheme.config.showLabel"],
        "table": ["scheme.table"],
        "icon": ["scheme.icon"]
    },
    "PAGINATION": {
        "label": ["label", "scheme.config.label"],
        "defaultValue": ["scheme.config.defaultValue"],
        "required": ["required", "scheme.config.required"],
        "placeholder": ["placeholder"],
        "regList": ["regList", "scheme.config.regList"],
        "showLabel": ["showLabel", "scheme.config.showLabel"],
        "prev": ["scheme.prev"],
        "currPage": ["scheme.currPage"],
        "totalPage": ["scheme.totalPage"],
        "currPageNum": ["scheme.currPageNum"],
        "totalPageNum": ["scheme.totalPageNum"],
        "btnSize": ["scheme.btnSize"],
        "textConfig": ["scheme.textConfig"]
    }
}
