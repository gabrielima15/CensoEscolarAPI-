from helpers.database import db
from marshmallow import Schema, fields, validate


class InstituicaoEnsino(db.Model):
    __tablename__ = "instituicoes_ensino"

    id_instituicao = db.Column(db.Integer, primary_key=True)
    co_entidade = db.Column(db.Integer, nullable=False, default=0)
    no_entidade = db.Column(db.Text, nullable=False, default="")
    no_uf = db.Column(db.Text, nullable=False, default="")
    sg_uf = db.Column(db.Text, nullable=False, default="")
    co_uf = db.Column(db.Integer, nullable=False, default=0)
    no_municipio = db.Column(db.Text, nullable=False, default="")
    co_municipio = db.Column(db.Integer, nullable=False, default=0)
    nu_ano_censo = db.Column(db.Integer, nullable=False, default=0)

    qt_mat_bas = db.Column(db.Integer, default=0)
    qt_mat_inf = db.Column(db.Integer, default=0)
    qt_mat_fund = db.Column(db.Integer, default=0)
    qt_mat_med = db.Column(db.Integer, default=0)
    qt_mat_prof = db.Column(db.Integer, default=0)
    qt_mat_eja = db.Column(db.Integer, default=0)
    qt_mat_esp = db.Column(db.Integer, default=0)

    in_internet = db.Column(db.Integer, default=0)
    in_biblioteca = db.Column(db.Integer, default=0)
    in_laboratorio_informatica = db.Column(db.Integer, default=0)
    in_quadra = db.Column(db.Integer, default=0)
    acessibilidade = db.Column(db.Integer, default=0)
    agua_potavel = db.Column(db.Integer, default=0)
    in_esgoto_existente = db.Column(db.Integer, default=0)

    ativo = db.Column(db.Integer, default=1)

    def to_dict(self):
        return {
            "id": self.id_instituicao,
            "co_entidade": self.co_entidade,
            "no_entidade": self.no_entidade,
            "no_uf": self.no_uf,
            "sg_uf": self.sg_uf,
            "co_uf": self.co_uf,
            "no_municipio": self.no_municipio,
            "co_municipio": self.co_municipio,
            "nu_ano_censo": self.nu_ano_censo,
            "qt_mat_bas": self.qt_mat_bas,
            "qt_mat_inf": self.qt_mat_inf,
            "qt_mat_fund": self.qt_mat_fund,
            "qt_mat_med": self.qt_mat_med,
            "qt_mat_prof": self.qt_mat_prof,
            "qt_mat_eja": self.qt_mat_eja,
            "qt_mat_esp": self.qt_mat_esp,
            "in_internet": self.in_internet,
            "in_biblioteca": self.in_biblioteca,
            "in_laboratorio_informatica": self.in_laboratorio_informatica,
            "in_quadra": self.in_quadra,
            "acessibilidade": self.acessibilidade,
            "agua_potavel": self.agua_potavel,
            "in_esgoto_existente": self.in_esgoto_existente,
            "ativo": self.ativo,
        }


class InstituicaoEnsinoSchema(Schema):
    id = fields.Int(attribute="id_instituicao", dump_only=True)

    co_entidade = fields.Int(
        required=True,
        validate=validate.Range(min=1, max=9999999999),
    )
    no_entidade = fields.Str(
        required=True,
        validate=validate.Length(min=1, max=100),
    )
    no_uf = fields.Str(
        required=True,
        validate=validate.Length(min=1, max=50),
    )
    sg_uf = fields.Str(
        required=True,
        validate=validate.Length(min=1, max=2),
    )
    co_uf = fields.Int(
        required=True,
        validate=validate.Range(min=1, max=99),
    )
    no_municipio = fields.Str(
        required=True,
        validate=validate.Length(min=1, max=100),
    )
    co_municipio = fields.Int(
        required=True,
        validate=validate.Range(min=1, max=9999999999),
    )
    nu_ano_censo = fields.Int(
        required=True,
        validate=validate.Range(min=1000, max=9999),
    )

    qt_mat_bas = fields.Int(load_default=0, validate=validate.Range(min=0))
    qt_mat_inf = fields.Int(load_default=0, validate=validate.Range(min=0))
    qt_mat_fund = fields.Int(load_default=0, validate=validate.Range(min=0))
    qt_mat_med = fields.Int(load_default=0, validate=validate.Range(min=0))
    qt_mat_prof = fields.Int(load_default=0, validate=validate.Range(min=0))
    qt_mat_eja = fields.Int(load_default=0, validate=validate.Range(min=0))
    qt_mat_esp = fields.Int(load_default=0, validate=validate.Range(min=0))

    in_internet = fields.Int(load_default=0, validate=validate.Range(min=0))
    in_biblioteca = fields.Int(load_default=0, validate=validate.Range(min=0))
    in_laboratorio_informatica = fields.Int(load_default=0, validate=validate.Range(min=0))
    in_quadra = fields.Int(load_default=0, validate=validate.Range(min=0))
    acessibilidade = fields.Int(load_default=0, validate=validate.Range(min=0))
    agua_potavel = fields.Int(load_default=0, validate=validate.Range(min=0))
    in_esgoto_existente = fields.Int(load_default=0, validate=validate.Range(min=0))
    ativo = fields.Int(load_default=1, validate=validate.Range(min=0))