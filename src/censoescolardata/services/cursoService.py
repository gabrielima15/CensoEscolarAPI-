from repositorys.cursosRepository import (
    buscar_todos_cursos,
    buscar_cursos_por_co_entidade,
    existe_instituicao_por_co_entidade,
    row_to_curso
)
from models.Cursos import CursoSchema

cursos_schema = CursoSchema(many=True)


def listar_cursos_paginados(page, per_page):
    offset = (page - 1) * per_page

    rows, total_registros = buscar_todos_cursos(per_page, offset)
    total_paginas = (total_registros + per_page - 1) // per_page

    cursos = [row_to_curso(row) for row in rows]

    return {
        "dados": cursos_schema.dump(cursos),
        "paginacao": {
            "pagina_atual": page,
            "itens_por_pagina": per_page,
            "total_registros": total_registros,
            "total_paginas": total_paginas
        }
    }



def listar_cursos_por_co_entidade(co_entidade, page, per_page):
    if not existe_instituicao_por_co_entidade(co_entidade):
        return None

    offset = (page - 1) * per_page

    rows, total_registros = buscar_cursos_por_co_entidade(co_entidade, per_page, offset)
    total_paginas = (total_registros + per_page - 1) // per_page

    cursos = [row_to_curso(row) for row in rows]

    return {
        "dados": cursos_schema.dump(cursos),
        "paginacao": {
            "pagina_atual": page,
            "itens_por_pagina": per_page,
            "total_registros": total_registros,
            "total_paginas": total_paginas
        }
    }