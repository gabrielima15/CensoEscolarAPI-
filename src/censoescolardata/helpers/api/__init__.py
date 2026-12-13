
from flask_restful import Api

from controllers.IndexController import IndexResource, HealthResource
from controllers.instituicaoEnsinoController import (
    InstituicoesResource,
    InstituicaoResource,
    InstituicaoCursosResource,
    InstituicaoIndicadoresResource,
    MunicipioResumoResource,
)
from controllers.cursosController import CursosResource, CursoResource

api = Api()

api.add_resource(IndexResource, "/")
api.add_resource(HealthResource, "/health")

# RF01 - CRUD Instituições de Ensino
api.add_resource(InstituicoesResource, "/instituicoesensino")
api.add_resource(InstituicaoResource, "/instituicoesensino/<int:id>")

# RF02 - CRUD Cursos e Cursos por Instituição
api.add_resource(CursosResource, "/cursos")
api.add_resource(CursoResource, "/cursos/<int:id>")
api.add_resource(InstituicaoCursosResource, "/instituicoesensino/<int:id>/cursos")

# RF03 - Indicadores de Infraestrutura por UF
api.add_resource(InstituicaoIndicadoresResource, "/instituicoesensino/indicadores")

# RF04 - Resumo de Instituições e Matrículas por Município
api.add_resource(MunicipioResumoResource, "/municipios/<int:id>/resumo")