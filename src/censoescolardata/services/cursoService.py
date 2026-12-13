from marshmallow import ValidationError
from repositorys.cursosRepository import (
    buscar_todos_cursos,
    buscar_curso_por_id,
    buscar_cursos_por_co_entidade,
    existe_instituicao_por_co_entidade,
    inserir_curso,
    atualizar_curso,
    deletar_curso,
)
from models.Cursos import CursoSchema

curso_schema = CursoSchema()
cursos_schema = CursoSchema(many=True)


def listar_cursos_paginados(page, per_page):
    cursos, total_registros, total_paginas = buscar_todos_cursos(page, per_page)

    return {
        "dados": cursos_schema.dump(cursos),
        "paginacao": {
            "pagina_atual": page,
            "itens_por_pagina": per_page,
            "total_registros": total_registros,
            "total_paginas": total_paginas,
        },
    }


def listar_cursos_por_co_entidade(co_entidade, page, per_page):
    if not existe_instituicao_por_co_entidade(co_entidade):
        return None

    cursos, total_registros, total_paginas = buscar_cursos_por_co_entidade(
        co_entidade, page, per_page
    )

    return {
        "dados": cursos_schema.dump(cursos),
        "paginacao": {
            "pagina_atual": page,
            "itens_por_pagina": per_page,
            "total_registros": total_registros,
            "total_paginas": total_paginas,
        },
    }


def obter_curso_por_id(id):
    curso = buscar_curso_por_id(id)
    if not curso:
        return None
    return curso_schema.dump(curso)


def criar_curso(data):
    validar_dados = curso_schema.load(data)
    if not existe_instituicao_por_co_entidade(validar_dados["co_entidade"]):
        raise ValidationError({"co_entidade": ["Instituição de ensino não encontrada ou inativa."]})

    novo_curso = inserir_curso(validar_dados)
    return curso_schema.dump(novo_curso)


def atualizar_dados_curso(id, data):
    validar_dados = curso_schema.load(data)
    if not existe_instituicao_por_co_entidade(validar_dados["co_entidade"]):
        raise ValidationError({"co_entidade": ["Instituição de ensino não encontrada ou inativa."]})

    curso_atualizado = atualizar_curso(id, validar_dados)
    if not curso_atualizado:
        return None

    return curso_schema.dump(curso_atualizado)


def remover_curso(id):
    return deletar_curso(id)