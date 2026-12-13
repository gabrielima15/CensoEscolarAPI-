from flask import request
from flask_restful import Resource, abort, reqparse
from marshmallow import ValidationError

from helpers.logger import logger
from services.instituicaoService import (
    listar_instituicoes_paginadas,
    obter_por_id,
    criar_instituicao,
    atualizar_dados_instituicao,
    deletar_instituicao,
    obter_indicadores_infraestrutura,
    obter_resumo_municipio,
)
from services.cursoService import listar_cursos_por_co_entidade

paginacao_parser = reqparse.RequestParser()
paginacao_parser.add_argument("page", type=int, default=1, location="args")
paginacao_parser.add_argument("per_page", type=int, default=10, location="args")

indicadores_parser = reqparse.RequestParser()
indicadores_parser.add_argument("co_uf", type=int, required=True, location="args")


def abortar_com_log(status, mensagem):
    logger.warning(f"HTTP {status}: {mensagem}")
    abort(status, error=mensagem)


def extrair_paginacao():
    args = paginacao_parser.parse_args()
    page, per_page = args["page"], args["per_page"]
    if page < 1 or not (1 <= per_page <= 100):
        abortar_com_log(400, "page deve ser >= 1 e per_page entre 1 e 100")
    return page, per_page


def executar_com_validacao(funcao, acao, *args, status=200):
    try:
        resultado = funcao(*args)
        if resultado is None:
            abortar_com_log(404, "Instituição de ensino não encontrada")
        logger.info(f"{acao} com sucesso.")
        return resultado, status
    except ValidationError as e:
        abortar_com_log(400, e.messages)


class InstituicoesResource(Resource):
    def get(self):
        page, per_page = extrair_paginacao()
        logger.info(f"Listando Instituições - pág. {page} ({per_page} itens)")
        return listar_instituicoes_paginadas(page, per_page), 200

    def post(self):
        data = request.get_json(silent=True) or {}
        return executar_com_validacao(criar_instituicao, "Instituição cadastrada", data, status=201)


class InstituicaoResource(Resource):
    def get(self, id):
        instituicao = obter_por_id(id)
        if not instituicao:
            abortar_com_log(404, f"Instituição id={id} não encontrada")
        logger.info(f"Instituição id={id} consultada.")
        return instituicao, 200

    def put(self, id):
        data = request.get_json(silent=True) or {}
        return executar_com_validacao(
            atualizar_dados_instituicao, f"Instituição id={id} atualizada", id, data
        )

    def delete(self, id):
        if not deletar_instituicao(id):
            abortar_com_log(404, f"Instituição id={id} não encontrada ou já deletada")
        logger.info(f"Instituição id={id} desativada.")
        return {"message": "Instituição de ensino deletada com sucesso"}, 200


class InstituicaoCursosResource(Resource):
    def get(self, id):
        page, per_page = extrair_paginacao()
        resposta = listar_cursos_por_co_entidade(id, page, per_page)
        if resposta is None:
            abortar_com_log(404, f"Instituição co_entidade={id} não encontrada")
        logger.info(f"Cursos da instituição co_entidade={id} listados (pág. {page}).")
        return resposta, 200


class InstituicaoIndicadoresResource(Resource):
    def get(self):
        co_uf = indicadores_parser.parse_args()["co_uf"]
        indicadores = obter_indicadores_infraestrutura(co_uf)
        if not indicadores:
            abortar_com_log(404, f"Nenhuma instituição encontrada para o co_uf {co_uf}")
        logger.info(f"Indicadores de infraestrutura consultados para co_uf={co_uf}.")
        return indicadores, 200


class MunicipioResumoResource(Resource):
    def get(self, id):
        resumo = obter_resumo_municipio(id)
        if not resumo:
            abortar_com_log(404, f"Nenhuma instituição encontrada para o município {id}")
        logger.info(f"Resumo consultado para co_municipio={id}.")
        return resumo, 200