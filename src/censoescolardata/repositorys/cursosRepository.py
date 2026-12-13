from helpers.database import db
from helpers.logger import logger
from models.Cursos import Curso
from models.instituicaoEnsino import InstituicaoEnsino


def existe_instituicao_por_co_entidade(co_entidade):
    return (
        db.session.query(InstituicaoEnsino.id_instituicao)
        .filter(InstituicaoEnsino.co_entidade == co_entidade, InstituicaoEnsino.ativo == 1)
        .first()
        is not None
    )


def buscar_todos_cursos(page, per_page):
    paginacao = (
        db.session.query(Curso)
        .order_by(Curso.id.asc())
        .paginate(page=page, per_page=per_page, error_out=False)
    )
    return paginacao.items, paginacao.total, paginacao.pages


def buscar_curso_por_id(id):
    return db.session.query(Curso).filter(Curso.id == id).first()


def buscar_cursos_por_co_entidade(co_entidade, page, per_page):
    paginacao = (
        db.session.query(Curso)
        .filter(Curso.co_entidade == co_entidade)
        .order_by(Curso.no_curso_educ_profissional.asc())
        .paginate(page=page, per_page=per_page, error_out=False)
    )
    return paginacao.items, paginacao.total, paginacao.pages


def inserir_curso(dados):
    try:
        novo_curso = Curso(**dados)
        db.session.add(novo_curso)
        db.session.commit()
        return novo_curso
    except Exception as e:
        db.session.rollback()
        logger.error(f"Erro ao inserir curso no banco: {e}", exc_info=True)
        raise


def atualizar_curso(id, dados):
    curso = buscar_curso_por_id(id)
    if not curso:
        return None

    try:
        for campo, valor in dados.items():
            setattr(curso, campo, valor)
        db.session.commit()
        return curso
    except Exception as e:
        db.session.rollback()
        logger.error(f"Erro ao atualizar curso id={id}: {e}", exc_info=True)
        raise


def deletar_curso(id):
    curso = buscar_curso_por_id(id)
    if not curso:
        return False

    try:
        db.session.delete(curso)
        db.session.commit()
        return True
    except Exception as e:
        db.session.rollback()
        logger.error(f"Erro ao deletar curso id={id}: {e}", exc_info=True)
        raise