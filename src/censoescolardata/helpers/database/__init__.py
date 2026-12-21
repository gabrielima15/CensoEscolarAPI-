from flask import g
from helpers.application import app
from helpers.enviroment import enviroment

import psycopg2
from flask import g

from helpers.application import app
from helpers.enviroment import enviroment


def get_connection():
    conn = getattr(g, '_database', None)
    if conn is None:
        conn = g._database = psycopg2.connect(
            host=enviroment.get("DB_HOST", "localhost"),
            port=enviroment.get("DB_PORT", "5432"),
            dbname=enviroment.get("DB_NAME","banco_postgres"),
            user=enviroment.get("DB_USER", "admin"),
            password=enviroment.get("DB_PASSWORD","12345678"),
        )
    return conn


@app.teardown_appcontext
def close_connection(exception):
    conn = getattr(g, '_database', None)
    if conn is not None:
        conn.close()
