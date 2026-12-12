from models.Cursos import Curso
from helpers.database import get_connection

COLUNAS_CURSO = """
    c.id,
    c.co_entidade,
    c.id_area_curso_profissional,
    c.no_curso_educ_profissional,
    c.qt_mat_curso_tec_iftp
"""


def row_to_curso(row):
    return Curso(
        id=row[0],
        co_entidade=row[1],
        id_area_curso_profissional=row[2],
        no_curso_educ_profissional=row[3],
        qt_mat_curso_tec_iftp=row[4]
    )


def existe_instituicao_por_co_entidade(co_entidade):
    conn = get_connection()
    with conn.cursor() as cursor:
        cursor.execute(
            "SELECT 1 FROM instituicoes_ensino WHERE co_entidade = %s AND ativo = 1 LIMIT 1",
            (co_entidade,)
        )
        return cursor.fetchone() is not None


def buscar_todos_cursos(per_page, offset):
    conn = get_connection()
    with conn.cursor() as cursor:
        cursor.execute(
            f"""
            SELECT {COLUNAS_CURSO}
            FROM cursos c
            ORDER BY c.id ASC
            LIMIT %s OFFSET %s
            """,
            (per_page, offset)
        )
        rows = cursor.fetchall()

        cursor.execute("SELECT COUNT(*) FROM cursos")
        total_registros = cursor.fetchone()[0]

    return rows, total_registros


def buscar_curso_por_id(id):
    conn = get_connection()
    with conn.cursor() as cursor:
        cursor.execute(
            f"SELECT {COLUNAS_CURSO} FROM cursos c WHERE c.id = %s",
            (id,)
        )
        return cursor.fetchone()


def buscar_cursos_por_co_entidade(co_entidade, per_page, offset):
    conn = get_connection()
    with conn.cursor() as cursor:
        cursor.execute(
            f"""
            SELECT {COLUNAS_CURSO}
            FROM cursos c
            WHERE c.co_entidade = %s
            ORDER BY c.no_curso_educ_profissional ASC
            LIMIT %s OFFSET %s
            """,
            (co_entidade, per_page, offset)
        )
        rows = cursor.fetchall()

        cursor.execute(
            "SELECT COUNT(*) FROM cursos WHERE co_entidade = %s",
            (co_entidade,)
        )
        total_registros = cursor.fetchone()[0]

    return rows, total_registros


def inserir_curso(dados):
    conn = get_connection()
    try:
        with conn.cursor() as cursor:
            cursor.execute("""
                INSERT INTO cursos (
                    co_entidade, id_area_curso_profissional,
                    no_curso_educ_profissional, qt_mat_curso_tec_iftp
                )
                VALUES (%s, %s, %s, %s)
                RETURNING id;
            """, (
                dados['co_entidade'],
                dados.get('id_area_curso_profissional'),
                dados['no_curso_educ_profissional'],
                dados.get('qt_mat_curso_tec_iftp', 0)
            ))
            novo_id = cursor.fetchone()[0]
        conn.commit()
        return novo_id
    except Exception:
        conn.rollback()
        raise


def atualizar_curso(id, dados):
    conn = get_connection()
    try:
        with conn.cursor() as cursor:
            cursor.execute("""
                UPDATE cursos
                SET co_entidade = %s,
                    id_area_curso_profissional = %s,
                    no_curso_educ_profissional = %s,
                    qt_mat_curso_tec_iftp = %s
                WHERE id = %s
            """, (
                dados['co_entidade'],
                dados.get('id_area_curso_profissional'),
                dados['no_curso_educ_profissional'],
                dados.get('qt_mat_curso_tec_iftp', 0),
                id
            ))

            linhas_afetadas = cursor.rowcount
        conn.commit()
        return linhas_afetadas
    except Exception:
        conn.rollback()
        raise