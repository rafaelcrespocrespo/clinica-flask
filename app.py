from flask import Flask, render_template, request, redirect, url_for, flash
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.exc import IntegrityError
import os

# ------------------------------------------------------
# Configuración de la app y base de datos
# ------------------------------------------------------
app = Flask(__name__)
basedir = os.path.abspath(os.path.dirname(__file__))  # Directorio del proyecto
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:////sqlite3-db/clinica.db'
app.config['SECRET_KEY'] = '1234'
db = SQLAlchemy(app)
# ----------------------------------------------------------------------
# MODELOS
# ----------------------------------------------------------------------

class Medico(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    dni = db.Column(db.String(12), unique=True, nullable=False)
    nombre = db.Column(db.String(80), nullable=False)
    especialidad = db.Column(db.String(80))
    telefono = db.Column(db.String(20))
    email = db.Column(db.String(120))

    pacientes = db.relationship("Paciente", backref="medico", lazy=True)

class Paciente(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    historia_clinica = db.Column(db.String(20), unique=True, nullable=False)
    nombre = db.Column(db.String(80), nullable=False)
    edad = db.Column(db.Integer)
    telefono = db.Column(db.String(20))
    medico_id = db.Column(db.Integer, db.ForeignKey('medico.id'), nullable=True)
    estado_salud = db.Column(db.Integer)
with app.app_context():
    db.create_all()

# ----------------------------------------------------------------------
# RUTAS PACIENTES
# ----------------------------------------------------------------------

@app.route("/")
def index():
    pacientes = Paciente.query.all()
    return render_template("pacientes_list.html", pacientes=pacientes)

@app.route("/pacientes/<int:id>")
def paciente_detail(id):
    p = Paciente.query.get_or_404(id)
    return render_template("pacientes_detail.html", paciente=p)

@app.route("/pacientes/add/", methods=["GET", "POST"])
def paciente_add():
    medicos = Medico.query.all()
    if request.method == "POST":
        try:
            estado = request.form.get("estado_salud")

            nuevo = Paciente(
                historia_clinica=request.form["historia_clinica"],
                nombre=request.form["nombre"],
                edad=request.form["edad"],
                telefono=request.form["telefono"],
                medico_id=request.form.get("medico_id") or None,
                estado_salud=int(estado) if estado else None
            )

            db.session.add(nuevo)
            db.session.commit()
            flash("Paciente añadido correctamente", "success")
            return redirect(url_for("index"))

        except IntegrityError:
            db.session.rollback()
            flash("Error: la historia clínica ya existe", "danger")

    return render_template("pacientes_form.html", medicos=medicos)

@app.route("/pacientes/edit/<int:id>", methods=["GET", "POST"])
def paciente_edit(id):
    p = Paciente.query.get_or_404(id)
    medicos = Medico.query.all()

    if request.method == "POST":
        try:
            p.historia_clinica = request.form["historia_clinica"]
            p.nombre = request.form["nombre"]
            p.edad = request.form["edad"]
            p.telefono = request.form["telefono"]
            p.medico_id = request.form.get("medico_id") or None
            estado = request.form.get("estado_salud")
            p.estado_salud = int(estado) if estado else None

            db.session.commit()
            flash("Paciente modificado correctamente", "success")
            return redirect(url_for("index"))
        except IntegrityError:
            db.session.rollback()
            flash("Error: la historia clínica ya existe", "danger")

    return render_template("pacientes_form.html", paciente=p, medicos=medicos)

@app.route("/pacientes/delete/<int:id>")
def paciente_delete(id):
    p = Paciente.query.get_or_404(id)

    db.session.delete(p)
    db.session.commit()
    flash("Paciente eliminado", "success")
    return redirect(url_for("index"))

# ----------------------------------------------------------------------
# RUTAS MÉDICOS
# ----------------------------------------------------------------------

@app.route("/medicos")
def medicos_list():
    medicos = Medico.query.all()
    return render_template("medicos_list.html", medicos=medicos)

@app.route("/medicos/<int:id>")
def medicos_detail(id):
    m = Medico.query.get_or_404(id)
    return render_template("medicos_detail.html", medico=m)

@app.route("/medicos/add", methods=["GET", "POST"])
def medicos_add():
    if request.method == "POST":
        try:
            nuevo = Medico(
                dni=request.form["dni"],
                nombre=request.form["nombre"],
                especialidad=request.form["especialidad"],
                telefono=request.form["telefono"],
                email=request.form["email"],
            )
            db.session.add(nuevo)
            db.session.commit()
            flash("Médico añadido correctamente", "success")
            return redirect(url_for("medicos_list"))
        except IntegrityError:
            db.session.rollback()
            flash("Error: el DNI ya existe", "danger")

    return render_template("medicos_form.html")

@app.route("/medicos/edit/<int:id>", methods=["GET", "POST"])
def medicos_edit(id):
    m = Medico.query.get_or_404(id)

    if request.method == "POST":
        try:
            m.dni = request.form["dni"]
            m.nombre = request.form["nombre"]
            m.especialidad = request.form["especialidad"]
            m.telefono = request.form["telefono"]
            m.email = request.form["email"]

            db.session.commit()
            flash("Médico modificado correctamente", "success")
            return redirect(url_for("medicos_list"))
        except IntegrityError:
            db.session.rollback()
            flash("Error: el DNI ya existe", "danger")

    return render_template("medicos_form.html", medico=m)

@app.route("/medicos/delete/<int:id>")
def medicos_delete(id):
    m = Medico.query.get_or_404(id)

    if len(m.pacientes) > 0:
        flash("No se puede eliminar: tiene pacientes asignados", "danger")
        return redirect(url_for("medicos_list"))

    db.session.delete(m)
    db.session.commit()
    flash("Médico eliminado", "success")
    return redirect(url_for("medicos_list"))

# ----------------------------------------------------------------------

if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0")
