# model/db_model.py

import os

import pymysql


class DBModel:
    def connect(self):
        # MySQL 연결
        conn = pymysql.connect(
            host=os.environ.get("DB_HOST", "localhost"),
            user=os.environ.get("DB_USER", "root"),
            password=os.environ["DB_PASSWORD"],
            database=os.environ.get("DB_NAME", "hotel_db"),
            charset="utf8mb4"
        )

        return conn