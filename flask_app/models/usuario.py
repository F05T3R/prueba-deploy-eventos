from flask_app.config.mysqlconnection import connectToMySQL
from flask import flash
import re

class Usuario:
    def __init__(self, data):
        self.id = data['id']
        self.nombre = data['nombre']
        self.apellido = data['apellido']
        self.email = data['email']
        self.contrasena = data['contrasena']
        self.created_at = data['created_at']
        self.updated_at = data['updated_at']

    @classmethod
    def save(cls, data):
        query = "INSERT INTO usuarios (nombre, apellido, email, contrasena, created_at, updated_at) VALUES (%(nombre)s, %(apellido)s, %(email)s, %(contrasena)s, NOW(), NOW());"
        return connectToMySQL('esquema_eventos').query_db(query, data)

    @classmethod
    def get_all(cls):
        query = "SELECT * FROM usuarios;"
        resultados = connectToMySQL('esquema_eventos').query_db(query)
        usuarios = []
        for usuario in resultados:
            usuarios.append(cls(usuario))
        return usuarios

    @classmethod
    def get_by_email(cls, data):
        query = "SELECT * FROM usuarios WHERE email = %(email)s;"
        resultados = connectToMySQL('esquema_eventos').query_db(query, data)
        if len(resultados) < 1:
            return False
        return cls(resultados[0])

    @classmethod
    def get_by_id(cls, data):
        query = "SELECT * FROM usuarios WHERE id = %(id)s;"
        resultados = connectToMySQL('esquema_eventos').query_db(query, data)
        return cls(resultados[0])

    @staticmethod
    def validar_registro(usuario):
        patron_letras = re.compile(r'^[^\\W\\d_]+$')
        patron_email = re.compile(r'^[\w\.-]+@[\w\.-]+\.\w+$')
        es_valido = True
        if(len(usuario['nombre'].strip())) < 2 or not patron_letras.match(usuario['nombre']):
           flash('El nombre debe ser solo letras y tener al menos 2 caracteres para registrarse', 'registro')
           es_valido = False
        if(len(usuario['apellido'].strip())) < 2 or not patron_letras.match(usuario['apellido']):
            flash('El apellido debe ser solo letras y tener al menos 2 caracteres para registrarse', 'registro')
            es_valido = False
        if usuario['contrasena'] != usuario['contrasena2']:
            flash('Las contraseñas ingresadas no coinciden', 'registro')
            es_valido = False
        if (len(usuario['email'].strip())) == 0 or not patron_email.match(usuario['email']):
            flash('El formato de correo no es válido o está vacio','registro')
            es_valido = False
        if (len(usuario['contrasena'].strip())) < 8:
            flash('La contraseña debe tener al menos 8 carácteres', 'registro')
            es_valido = False
        if Usuario.get_by_email({'email': usuario['email']}):
            flash('El correo que quieres registrar, ya tiene un usuario vinculado. Intente otro email', 'registro')
            es_valido = False
        if not bool(re.search(r"\d", usuario['contrasena'])):
            flash('La contraseña debe tener al menos un número', 'registro')
            es_valido = False
        if not bool(re.search(r'[A-Z]', usuario['contrasena'])):
            flash('La contraseña debe tener al menos una mayúscula', 'registro')
            es_valido = False
        return es_valido