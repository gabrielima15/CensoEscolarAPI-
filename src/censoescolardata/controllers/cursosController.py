from flask_restful import Resource, reqparse
from services.cursoService import listar_cursos_paginados

paginacao_parser = reqparse.RequestParser()
paginacao_parser.add_argument("page", type=int, default=1)
paginacao_parser.add_argument("per_page", type=int, default=10)



class CursosResource(Resource):
    def get(self):
        args = paginacao_parser.parse_args()
        page, per_page = args["page"], args["per_page"]

        if page < 1 or per_page < 1 or per_page > 100:
            return {"error": "page deve ser >= 1 e per_page entre 1 e 100"}, 400

        return listar_cursos_paginados(page, per_page), 200