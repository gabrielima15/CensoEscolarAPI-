import json
import psycopg2
from psycopg2.extras import execute_values
from helpers.enviroment import enviroment
try:
    conn = psycopg2.connect(
        host=enviroment.get("DB_HOST", "localhost"),
        port=enviroment.get("DB_PORT", "5433"),
        dbname=enviroment.get("DB_NAME", "banco_postgres"),
        user=enviroment.get("DB_USER", "admin"),
        password=enviroment.get("DB_PASSWORD", "12345678"),
    )

except UnicodeDecodeError as e:
    print("ERRO REAL DO POSTGRES:", e.object.decode("latin1"))
    raise

cur = conn.cursor()

cur.execute("""
    CREATE TABLE IF NOT EXISTS instituicoes_ensino (
        id_instituicao SERIAL PRIMARY KEY,
        co_entidade INTEGER NOT NULL DEFAULT 0,
        no_entidade TEXT NOT NULL DEFAULT '',
        no_uf TEXT NOT NULL DEFAULT '',
        sg_uf TEXT NOT NULL DEFAULT '',
        co_uf INTEGER NOT NULL DEFAULT 0,
        no_municipio TEXT NOT NULL DEFAULT '',
        co_municipio INTEGER NOT NULL DEFAULT 0,
        nu_ano_censo INTEGER NOT NULL DEFAULT 0,
        qt_mat_bas INTEGER DEFAULT 0,
        qt_mat_inf INTEGER DEFAULT 0,
        qt_mat_fund INTEGER DEFAULT 0,
        qt_mat_med INTEGER DEFAULT 0,
        qt_mat_prof INTEGER DEFAULT 0,
        qt_mat_eja INTEGER DEFAULT 0,
        qt_mat_esp INTEGER DEFAULT 0,
        ativo INTEGER DEFAULT 1
    );
""")

with open("../../censo_escolar_2025.json", encoding="utf-8") as censo_escolar:
    dados = json.load(censo_escolar)

colunas = (
    "co_entidade", "no_entidade", "no_uf", "sg_uf", "co_uf",
    "no_municipio", "co_municipio", "nu_ano_censo", "qt_mat_bas", "qt_mat_inf",
    "qt_mat_fund", "qt_mat_med", "qt_mat_prof", "qt_mat_eja", "qt_mat_esp"
)

valores = [tuple(item.get(c, 0) for c in colunas) for item in dados]

execute_values(cur, f"INSERT INTO instituicoes_ensino ({','.join(colunas)}) VALUES %s", valores)
conn.commit()
cur.close()
conn.close()
print(f"{len(valores)} registros inseridos!")
