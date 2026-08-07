from flask_app import app
from flask import render_template, redirect, request, session
from flask_app.models.evento import Evento
from flask_bcrypt import Bcrypt

@app.route('/nuevo_evento')
def nuevo():
    return render_template('nuevo_evento.html')

@app.route('/nuevo_evento', methods = ['POST'])
def nuevo_evento():
    if 'usuario_id' not in session:
        return redirect('/')
    if not Evento.validar_evento(request.form):
        return redirect('/nuevo_evento')
    datos = {
        'nombre': request.form['nombre'],
        'ubicacion': request.form['ubicacion'],
        'fecha_evento': request.form['fecha_evento'],
        'detalle': request.form['detalle'],
        'usuarios_id': session['usuario_id']
    }
    Evento.save(datos)
    return redirect('/dashboard')

@app.route('/ver_evento/<int:id>')
def ver_evento(id):
    if 'usuario_id' not in session:
        return redirect('/')
    evento = Evento.get_by_id_with_details({'id': id})
    return render_template('ver_evento.html', evento = evento)

@app.route('/borrar_evento/<int:id>')
def borrar_evento(id):
    if 'usuario_id' not in session:
        return redirect('/')
    evento = Evento.get_by_id_with_details({'id': id})
    if evento and evento.usuarios_id == session['usuario_id']:
        Evento.delete({'id': id})
    return redirect('/dashboard')

@app.route('/editar_evento/<int:id>')
def editar_evento(id):
    if 'usuario_id' not in session:
        return redirect('/')
    evento = Evento.get_by_id_with_details({'id': id})
    if evento.usuarios_id != session['usuario_id']:
        return redirect('/dashboard')
    return render_template('editar_evento.html', evento = evento)

@app.route('/actualizar_evento/<int:id>', methods=['POST'])
def actualizar_evento(id):
    if 'usuario_id' not in session:
        return redirect('/')
    if not Evento.validar_evento(request.form):
        return redirect(f'/editar_evento/{id}')
    datos = {
        'nombre': request.form['nombre'],
        'ubicacion': request.form['ubicacion'],
        'fecha_evento': request.form['fecha_evento'],
        'detalle': request.form['detalle'],
        'id': id
    }
    Evento.update(datos)
    return redirect('/dashboard')