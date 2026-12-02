#连接数据库的工具

import pymysql
import os

from utils.yaml_util import read_yaml

CONFIG = read_yaml(os.path.join(os.path.dirname(os.path.dirname(__file__)),"config", "config.yaml"))

def conn_db():
    conn = pymysql.connect(
        host=CONFIG['database']['host'],
        port=CONFIG['database']['port'],
        user=CONFIG['database']['user'],
        password=CONFIG['database']['password'],
        database=CONFIG['database']['database'],
        charset=CONFIG['database']['charset'],
        autocommit=True
    )

    return conn