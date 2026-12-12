from marshmallow import Schema, fields, validate


class Curso:
    def __init__(
        self,
        co_entidade,
        no_curso_educ_profissional,
        id_area_curso_profissional=None,
        qt_mat_curso_tec_iftp=0,
        id=None,
    ):
        self.id = id
        self.co_entidade = co_entidade
        self.id_area_curso_profissional = id_area_curso_profissional
        self.no_curso_educ_profissional = no_curso_educ_profissional
        self.qt_mat_curso_tec_iftp = qt_mat_curso_tec_iftp


class CursoSchema(Schema):
    id = fields.Int(dump_only=True)
    co_entidade = fields.Int(required=True)
    id_area_curso_profissional = fields.Int(allow_none=True, load_default=None)
    no_curso_educ_profissional = fields.Str(required=True, validate=validate.Length(min=1))
    qt_mat_curso_tec_iftp = fields.Int(load_default=0)
