from flask import render_template
from app.medicos import bp_medicos
from app.models.medico import Medico

@bp_medicos.route('/')
def index():

    medicos = Medico.query.all()

    return render_template(
        'medicos/index.html',
        medicos=medicos
    )
