from flask_restful import Resource, abort

from helpers.logger import logger
from services.instituicaoService import obter_resumo_municipio


class MunicipioResumoResource(Resource):
    def get(self, id):
        resumo = obter_resumo_municipio(id)
        if not resumo:
            mensagem = f"Nenhuma instituição encontrada para o município {id}"
            logger.warning(f"HTTP 404: {mensagem}")
            abort(404, error=mensagem)

        logger.info(f"Resumo consultado para co_municipio={id}.")
        return resumo, 200