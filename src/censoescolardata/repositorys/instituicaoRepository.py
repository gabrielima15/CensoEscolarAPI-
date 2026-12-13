from sqlalchemy import func
from helpers.database import db
from helpers.logger import logger
from models.instituicaoEnsino import InstituicaoEnsino

ALIASES_CAMPOS = {
    "internet": "in_internet",
    "biblioteca": "in_biblioteca",
    "laboratorio_informatica": "in_laboratorio_informatica",
    "in_laboratorio_informatica": "in_laboratorio_informatica",
    "quadra": "in_quadra",
    "in_quadra_esporte": "in_quadra",
    "in_quadra_esportes": "in_quadra",
    "esgoto": "in_esgoto_existente",
    "in_esgoto": "in_esgoto_existente",
}

CAMPOS_PERMITIDOS = {
    "co_entidade",
    "no_entidade",
    "no_uf",
    "sg_uf",
    "co_uf",
    "no_municipio",
    "co_municipio",
    "nu_ano_censo",
    "qt_mat_bas",
    "qt_mat_inf",
    "qt_mat_fund",
    "qt_mat_med",
    "qt_mat_prof",
    "qt_mat_eja",
    "qt_mat_esp",
    "in_internet",
    "in_biblioteca",
    "in_laboratorio_informatica",
    "in_quadra",
    "acessibilidade",
    "agua_potavel",
    "in_esgoto_existente",
    "ativo",
}


def _normalizar_dados(dados):
    normalizado = {}
    for chave, valor in dados.items():
        campo = ALIASES_CAMPOS.get(chave, chave)
        if campo in CAMPOS_PERMITIDOS and campo not in normalizado:
            normalizado[campo] = valor
    return normalizado


def buscar_todas_instituicao(page, per_page):
    paginacao = (
        db.session.query(InstituicaoEnsino)
        .filter(InstituicaoEnsino.ativo == 1)
        .order_by(InstituicaoEnsino.id_instituicao.asc())
        .paginate(page=page, per_page=per_page, error_out=False)
    )
    return paginacao.items, paginacao.total, paginacao.pages


def buscar_por_id(id):
    return (
        db.session.query(InstituicaoEnsino)
        .filter(
            InstituicaoEnsino.id_instituicao == id,
            InstituicaoEnsino.ativo == 1,
        )
        .first()
    )


def buscar_por_co_entidade(co_entidade):
    return (
        db.session.query(InstituicaoEnsino)
        .filter(
            InstituicaoEnsino.co_entidade == co_entidade,
            InstituicaoEnsino.ativo == 1,
        )
        .first()
    )


def inserir_instituicao(dados):
    try:
        dados_limpos = _normalizar_dados(dados)
        nova_instituicao = InstituicaoEnsino(**dados_limpos)
        db.session.add(nova_instituicao)
        db.session.commit()
        return nova_instituicao
    except Exception as e:
        db.session.rollback()
        logger.error(f"Erro ao inserir instituição no banco: {e}", exc_info=True)
        raise


def atualizar_instituicao(id, dados):
    instituicao = buscar_por_id(id)
    if not instituicao:
        return None

    try:
        dados_limpos = _normalizar_dados(dados)
        for campo, valor in dados_limpos.items():
            setattr(instituicao, campo, valor)
        db.session.commit()
        return instituicao
    except Exception as e:
        db.session.rollback()
        logger.error(f"Erro ao atualizar instituição id={id}: {e}", exc_info=True)
        raise


def desativar_instituicao(id):
    instituicao = buscar_por_id(id)
    if not instituicao:
        return False

    try:
        instituicao.ativo = 0
        db.session.commit()
        return True
    except Exception as e:
        db.session.rollback()
        logger.error(f"Erro ao desativar instituição id={id}: {e}", exc_info=True)
        raise


def consultar_indicadores_por_uf(co_uf):
    return (
        db.session.query(
            func.count(InstituicaoEnsino.id_instituicao).label("qt_instituicao_ensino"),
            func.coalesce(func.sum(InstituicaoEnsino.in_internet), 0).label("qt_internet"),
            func.coalesce(func.sum(InstituicaoEnsino.in_biblioteca), 0).label("qt_biblioteca"),
            func.coalesce(func.sum(InstituicaoEnsino.in_laboratorio_informatica), 0).label("qt_lab_informatica"),
            func.coalesce(func.sum(InstituicaoEnsino.in_quadra), 0).label("qt_quadra"),
            func.coalesce(func.sum(InstituicaoEnsino.acessibilidade), 0).label("qt_acessibilidade"),
            func.coalesce(func.sum(InstituicaoEnsino.agua_potavel), 0).label("qt_agua_potavel"),
            func.coalesce(func.sum(InstituicaoEnsino.in_esgoto_existente), 0).label("qt_esgoto"),
        )
        .filter(
            InstituicaoEnsino.co_uf == co_uf,
            InstituicaoEnsino.ativo == 1,
        )
        .first()
    )


def consultar_resumo_por_municipio(co_municipio):
    return (
        db.session.query(
            func.count(InstituicaoEnsino.id_instituicao).label("qt_instituicao_ensino"),
            func.coalesce(func.sum(InstituicaoEnsino.qt_mat_bas), 0).label("qt_matricula"),
        )
        .filter(
            InstituicaoEnsino.co_municipio == co_municipio,
            InstituicaoEnsino.ativo == 1,
        )
        .first()
    )