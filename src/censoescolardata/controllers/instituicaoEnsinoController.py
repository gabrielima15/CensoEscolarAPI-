from flask import request
from flask_restful import Resource, reqparse
from marshmallow import ValidationError

from services.instituicaoService import (
    listar_instituicoes_paginadas,
    obter_por_id,
    criar_instituicao,
    atualizar_dados_instituicao,
    deletar_instituicao,
)

from helpers.logger import logger
from services.cursoService import listar_cursos_por_co_entidade

paginacao_parser = reqparse.RequestParser()
paginacao_parser.add_argument("page", type=int, default=1, location="args")
paginacao_parser.add_argument("per_page", type=int, default=10, location="args")

class InstituicoesResource(Resource):
    def get(self):
        args = paginacao_parser.parse_args()
        page, per_page = args["page"], args["per_page"]

        if page < 1 or per_page < 1 or per_page > 100:
            return {"error": "page deve ser >= 1 e per_page entre 1 e 100"}, 400

        logger.info(
        f"Listando as Instituições de Ensino - página {page} com {per_page} registros")
        return listar_instituicoes_paginadas(page, per_page), 200

    def post(self):
        data = request.get_json(silent=True) or {}
        try:
            return criar_instituicao(data), 201
        except ValidationError as e:
            return {"error": e.messages}, 400


class InstituicaoResource(Resource):
    def get(self, id):
        instituicao = obter_por_id(id)
        if not instituicao:
            return {"error": "Instituição de ensino não encontrada"}, 404
        logger.info(f"dados {instituicao} carregados pelo {id}.")
        return instituicao, 200

    def put(self, id):
        data = request.get_json(silent=True) or {}
        try:
            resultado = atualizar_dados_instituicao(id, data)
            if not resultado:
                return {"error": "Instituição de ensino não encontrada ou inativa"}, 404
            return resultado, 200
        except ValidationError as e:
            return {"error": e.messages}, 400

    def delete(self, id):
        if not deletar_instituicao(id):
            return {"error": "Instituição de ensino não encontrada ou já deletada"}, 404
        return {"message": "Instituição de ensino deletada com sucesso"}, 200


class InstituicaoCursosResource(Resource):
    def get(self, id):
        args = paginacao_parser.parse_args()
        page, per_page = args["page"], args["per_page"]

        if page < 1 or per_page < 1 or per_page > 100:
            return {"error": "page deve ser >= 1 e per_page entre 1 e 100"}, 400

        resposta = listar_cursos_por_co_entidade(id, page, per_page)
        if resposta is None:
            return {"error": "Instituição de ensino não encontrada"}, 404

        return resposta, 200
