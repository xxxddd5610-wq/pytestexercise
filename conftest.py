#夹具
import pytest
import pymysql
import os

from utils.yaml_util import read_yaml
from utils.dbconn_util import conn_db
from api.login_api import LoginApi
from api.form_api import FormApi
from api.user_api import UserApi
from api.item_api import ItemApi

CONFIG = read_yaml(os.path.join(os.path.dirname(__file__), "config", "config.yaml"))
base_url = CONFIG['env']['base_url']

#权限夹具
@pytest.fixture(scope="session")
def login_api():
    login_api = LoginApi(base_url)
    return login_api

@pytest.fixture(scope="session")
def token():
    user_api = UserApi(base_url)
    response = user_api.get_token()
    token = response.json()['data']['token']
    return token

#表单夹具
@pytest.fixture(scope="session")
def form_api(token):
    form_api = FormApi(base_url)
    form_api.set_token(token)
    return form_api

@pytest.fixture(scope="session")
def delete_api(token):
    delete_api = FormApi(base_url)
    delete_api.set_token(token)
    return delete_api

@pytest.fixture(scope="session")
def check_form_api(token):
    check_api = FormApi(base_url)
    check_api.set_token(token)
    return check_api


#组件夹具
@pytest.fixture(scope="session")
def item_api(token):
    item_api = ItemApi(base_url)
    item_api.set_token(token)
    return item_api

@pytest.fixture(scope="session")
def get_form_key(form_api):
    data = {
        "description": "这是一个自动化测试组件添加和配置的表单",
        "name": "自动化组件添加和配置表单",
        "type": 0,
        "folderId": 0
    }
    formKey = form_api.create_form(data).json()['data']['formKey']

    return formKey



#数据库连接/关闭夹具
@pytest.fixture(scope="session")
def db_conn():
    conn = conn_db()
    yield conn
    conn.close()

@pytest.fixture(scope="function")
def db_cur(db_conn):
    cursor = db_conn.cursor(cursor=pymysql.cursors.DictCursor)
    yield cursor
    cursor.close()

@pytest.fixture(autouse=False)
def auto_clean_form(delete_api, db_cur, db_conn):
    form_key_list = []
    def register_key(fk):
        form_key_list.append(fk)
    yield register_key

    for fk in form_key_list:
        delete_api.delete_form(fk)
        sql = "delete from fm_user_form where form_key = %s"
        db_cur.execute(sql, (fk,))
        db_conn.commit()

#yaml文件读取夹具
def load_cases(filename):
    return read_yaml(os.path.join(os.path.dirname(__file__), "data", filename))
