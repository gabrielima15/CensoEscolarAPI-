from helpers.database import db
from marshmallow import Schema, fields, validate


class Curso(db.Model):
    __tablename__ = "cursos"

    id = db.Column(db.Integer, primary_key=True)
    co_entidade = db.Column(db.BigInteger, nullable=False)
    id_area_curso_profissional = db.Column(db.Integer, nullable=True)
    no_curso_educ_profissional = db.Column(db.String(255), nullable=False)
    qt_mat_curso_tec_iftp = db.Column(db.Integer, default=0)


class CursoSchema(Schema):
    id = fields.Int(dump_only=True)
    co_entidade = fields.Int(required=True)
    id_area_curso_profissional = fields.Int(allow_none=True, load_default=None)
    no_curso_educ_profissional = fields.Str(required=True, validate=validate.Length(min=1))
    qt_mat_curso_tec_iftp = fields.Int(load_default=0)