from flask import request
from flask_restful import Resource, abort, reqparse
from marshmallow import ValidationError

from helpers.logger import logger
from services.cursoService import (
    listar_cursos_paginados,
    obter_curso_por_id,
    criar_curso,
    atualizar_dados_curso,
    remover_curso,
)

paginacao_parser = reqparse.RequestParser()
paginacao_parser.add_argument("page", type=int, default=1, location="args")
paginacao_parser.add_argument("per_page", type=int, default=10, location="args")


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
            abortar_com_log(404, "Curso não encontrado")
        logger.info(f"{acao} com sucesso.")
        return resultado, status
    except ValidationError as e:
        abortar_com_log(400, e.messages)


class CursosResource(Resource):
    def get(self):
        page, per_page = extrair_paginacao()
        logger.info(f"Listando Cursos - pág. {page} ({per_page} itens)")
        return listar_cursos_paginados(page, per_page), 200

    def post(self):
        data = request.get_json(silent=True) or {}
        return executar_com_validacao(criar_curso, "Curso cadastrado", data, status=201)


class CursoResource(Resource):
    def get(self, id):
        curso = obter_curso_por_id(id)
        if not curso:
            abortar_com_log(404, f"Curso id={id} não encontrado")
        logger.info(f"Curso id={id} consultado.")
        return curso, 200

    def put(self, id):
        data = request.get_json(silent=True) or {}
        return executar_com_validacao(atualizar_dados_curso, f"Curso id={id} atualizado", id, data)

    def delete(self, id):
        if not remover_curso(id):
            abortar_com_log(404, f"Curso id={id} não encontrado ou já deletado")
        logger.info(f"Curso id={id} deletado.")
        return {"message": "Curso deletado com sucesso"}, 200