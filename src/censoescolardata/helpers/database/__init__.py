#import os
#import psycopg
#from flask import g
#from dotenv import load_dotenv
#from flask_sqlalchemy import SQLAlchemy

#load_dotenv()


#def get_connection():
#    conn = getattr(g, '_database', None)
#    if conn is None:
#        # se der error coloque o nome dos dados que precisa
#        # depois do nome da variavel de ambiente.
#        conn = g._database = psycopg.connect(
#        dbname=os.getenv("DB_NAME"),
#        user=os.getenv("DB_USER"),
#        password=os.getenv("DB_PASSWORD"),
#        host=os.getenv("DB_HOST"),
#        port=os.getenv("DB_PORT")
#        )
#    return conn


import os
from dotenv import load_dotenv
from flask_sqlalchemy import SQLAlchemy

load_dotenv()

db = SQLAlchemy()


def init_db(app):
    user = os.getenv("DB_USER")
    password = os.getenv("DB_PASSWORD")
    host = os.getenv("DB_HOST", "localhost")
    port = os.getenv("DB_PORT", "5432")
    dbname = os.getenv("DB_NAME")

    app.config["SQLALCHEMY_DATABASE_URI"] = (
        f"postgresql+psycopg://{user}:{password}@{host}:{port}/{dbname}"
    )
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

    db.init_app(app)