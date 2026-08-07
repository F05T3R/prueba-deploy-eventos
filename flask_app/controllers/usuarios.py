from flask_app import app
from flask import render_template, redirect, request, session, flash
from flask_app.models.usuario import Usuario
from flask_app.models.evento import Evento
from flask_bcrypt import Bcrypt

bcrypt = Bcrypt(app)

@app.route('/')
def index():
    usuarios = Usuario.get_all()
    return render_template('index.html')

@app.route('/registro_exitoso')
def registro_exitoso():
    return render_template('registro_exitoso.html')

@app.route('/registrar', methods=['POST'])
def crear():
    datos = {
        "nombre": request.form['nombre'],
        "apellido": request.form['apellido'],
        "email": request.form['email'],
        "contrasena": request.form['contrasena'],
        "contrasena2": request.form['contrasena2']
    }
    if not Usuario.validar_registro(datos):
        return redirect('/')
    contrasena_hash = bcrypt.generate_password_hash(request.form['contrasena'])
    datos['contrasena'] = contrasena_hash
    Usuario.save(datos)
    return redirect('/registro_exitoso')

@app.route('/dashboard')
def dashboard():
    if 'usuario_id' not in session:
        print("No hay usuario logeado, no se puede mostrar el dashboard")
        return redirect('/')
    usuario = Usuario.get_by_id({'id': session['usuario_id']})
    evento = Evento.get_all_valid_trips()
    return render_template('dashboard.html', usuarios = usuario, eventos = evento)

@app.route('/iniciar_sesion', methods=['POST'])
def iniciar_sesion():
    usuario = Usuario.get_by_email({'email': request.form['email']})
    if not usuario:
        flash('E-mail no registrado', 'inicio_sesion')
        return redirect('/')
    if not bcrypt.check_password_hash(usuario.contrasena, request.form['contrasena']):
        flash('Contraseña incorrecta', 'inicio_sesion')
        return redirect('/')
    session['usuario_id'] = usuario.id 
    session['usuario_nombre'] = usuario.nombre 
    return redirect('/dashboard')

@app.route('/cerrar_sesion')
def cerrar_sesion():
    session.clear()
    return redirect('/')