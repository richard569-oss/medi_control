from flask import render_template, request, redirect, url_for
from app.citas import bp_citas
from app.models.cita import Cita
from app.extensions import db

@bp_citas.route('/')
def index():

    citas = Cita.query.all()

    return render_template(
        'citas/index.html',
        citas=citas
    )

@bp_citas.route('/crear', methods=['GET', 'POST'])
def crear():

    if request.method == 'POST':

        nueva = Cita(
            fecha=request.form['fecha'],
            hora=request.form['hora'],
            medico_id=request.form['medico_id'],
            paciente_id=request.form['paciente_id']
        )

        db.session.add(nueva)
        db.session.commit()

        return redirect(url_for('citas.index'))

    return render_template('citas/crear.html')

@bp_citas.route('/editar/<int:id>', methods=['GET', 'POST'])
def editar(id):

    cita = Cita.query.get_or_404(id)

    if request.method == 'POST':

        cita.fecha = request.form['fecha']
        cita.hora = request.form['hora']
        cita.medico_id = request.form['medico_id']
        cita.paciente_id = request.form['paciente_id']

        db.session.commit()

        return redirect(url_for('citas.index'))

    return render_template(
        'citas/editar.html',
        cita=cita
    )

@bp_citas.route('/eliminar/<int:id>')
def eliminar(id):

    cita = Cita.query.get_or_404(id)

    db.session.delete(cita)
    db.session.commit()

    return redirect(url_for('citas.index'))