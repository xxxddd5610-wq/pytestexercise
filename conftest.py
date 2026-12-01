#夹具
import pytest
import pymysql
import os

from utils.yaml_util import read_yaml
from utils.dbconn_util import conn_db
from api.login_api import LoginApi
from api.form_api import FormApi
from api.user_api import UserApi

CONFIG = read_yaml(os.path.join(os.path.dirname(__file__), "config", "config.yaml"))
base_url = CONFIG['env']['base_url']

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



def load_cases(filename):
    return read_yaml(os.path.join(os.path.dirname(__file__), "data", filename))
