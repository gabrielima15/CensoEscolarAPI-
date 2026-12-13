from repositorys.instituicaoRepository import (
    buscar_todas_instituicao,
    buscar_por_id,
    inserir_instituicao,
    atualizar_instituicao,
    desativar_instituicao,
    consultar_indicadores_por_uf,
    consultar_resumo_por_municipio,
)
from models.instituicaoEnsino import InstituicaoEnsinoSchema
from helpers.logger import logger

instituicaoEnsino_schema = InstituicaoEnsinoSchema()
instituicoesEnsino_schema = InstituicaoEnsinoSchema(many=True)

MAPA_ENTRADA = {
    "internet": "in_internet",
    "biblioteca": "in_biblioteca",
    "laboratorio_informatica": "in_laboratorio_informatica",
    "quadra": "in_quadra",
    "in_quadra_esporte": "in_quadra",
    "in_quadra_esportes": "in_quadra",
    "esgoto": "in_esgoto_existente",
    "in_esgoto": "in_esgoto_existente",
}


def _preparar_payload(data):
    if not isinstance(data, dict):
        return data
    payload = {}
    for chave, valor in data.items():
        chave_alvo = MAPA_ENTRADA.get(chave, chave)
        if chave_alvo != chave:
            logger.debug(f"Campo '{chave}' normalizado para '{chave_alvo}'.")
        if chave_alvo not in payload:
            payload[chave_alvo] = valor
    return payload


def listar_instituicoes_paginadas(page, per_page):
    instituicoes, total_registros, total_paginas = buscar_todas_instituicao(page, per_page)
    logger.info(
        f"Instituições recuperadas: {len(instituicoes)} de {total_registros} (pág. {page}/{total_paginas})."
    )

    return {
        "dados": instituicoesEnsino_schema.dump(instituicoes),
        "paginacao": {
            "pagina_atual": page,
            "itens_por_pagina": per_page,
            "total_registros": total_registros,
            "total_paginas": total_paginas,
        },
    }


def obter_por_id(id):
    instituicao = buscar_por_id(id)
    if not instituicao:
        logger.warning(f"Instituição id={id} não encontrada ou inativa.")
        return None
    return instituicaoEnsino_schema.dump(instituicao)


def criar_instituicao(data):
    validar_dados = instituicaoEnsino_schema.load(_preparar_payload(data))
    nova_instituicao = inserir_instituicao(validar_dados)
    logger.info(
        f"Nova instituição criada: id={nova_instituicao.id_instituicao}, co_entidade={nova_instituicao.co_entidade}."
    )
    return instituicaoEnsino_schema.dump(nova_instituicao)


def atualizar_dados_instituicao(id, data):
    validar_dados = instituicaoEnsino_schema.load(
        _preparar_payload(data),
        partial=True,
    )
    instituicao_atualizada = atualizar_instituicao(id, validar_dados)

    if not instituicao_atualizada:
        logger.warning(f"Falha ao atualizar: instituição id={id} não encontrada ou inativa.")
        return None

    logger.info(f"Instituição id={id} atualizada ({len(validar_dados)} campos processados).")
    return instituicaoEnsino_schema.dump(instituicao_atualizada)


def deletar_instituicao(id):
    removido = desativar_instituicao(id)
    if not removido:
        logger.warning(f"Falha ao desativar: instituição id={id} não encontrada ou já inativa.")
        return False
    logger.info(f"Instituição id={id} marcada como inativa (soft delete).")
    return True


def obter_indicadores_infraestrutura(co_uf):
    resultado = consultar_indicadores_por_uf(co_uf)
    if not resultado or resultado.qt_instituicao_ensino == 0:
        logger.warning(f"Sem dados de infraestrutura para co_uf={co_uf}.")
        return None

    logger.info(
        f"Indicadores calculados para co_uf={co_uf} ({resultado.qt_instituicao_ensino} instituições)."
    )
    return {
        "qt_instituicao_ensino": int(resultado.qt_instituicao_ensino),
        "qt_internet": int(resultado.qt_internet),
        "qt_biblioteca": int(resultado.qt_biblioteca),
        "qt_lab_informatica": int(resultado.qt_lab_informatica),
        "qt_quadra": int(resultado.qt_quadra),
        "qt_acessibilidade": int(resultado.qt_acessibilidade),
        "qt_agua_potavel": int(resultado.qt_agua_potavel),
        "qt_esgoto": int(resultado.qt_esgoto),
    }


def obter_resumo_municipio(co_municipio):
    resultado = consultar_resumo_por_municipio(co_municipio)
    if not resultado or resultado.qt_instituicao_ensino == 0:
        logger.warning(f"Sem instituições ativas para co_municipio={co_municipio}.")
        return None

    logger.info(
        f"Resumo calculado para co_municipio={co_municipio}: {resultado.qt_instituicao_ensino} escolas, {resultado.qt_matricula} matrículas."
    )
    return {
        "qt_instituicao_ensino": int(resultado.qt_instituicao_ensino),
        "qt_matricula": int(resultado.qt_matricula),
    }