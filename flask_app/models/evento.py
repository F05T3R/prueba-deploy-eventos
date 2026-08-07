from flask_app.config.mysqlconnection import connectToMySQL
from flask import flash
from datetime import datetime, date

class Evento:
    def __init__(self, data):
        self.id = data['id']
        self.nombre = data['nombre']
        self.ubicacion = data['ubicacion']
        self.fecha_evento = data['fecha_evento']
        self.detalle = data['detalle']
        self.usuarios_id = data['usuarios_id']
        self.created_at = data['created_at']
        self.updated_at = data['updated_at']
        self.usuarios_nombre = data.get('usuarios_nombre', '')

    @classmethod
    def save(cls, data):
        query = "INSERT INTO eventos (nombre, ubicacion, fecha_evento, detalle, usuarios_id, created_at, updated_at) VALUES (%(nombre)s, %(ubicacion)s, %(fecha_evento)s, %(detalle)s, %(usuarios_id)s, NOW(), NOW());"
        return connectToMySQL('esquema_eventos').query_db(query, data)

    @classmethod
    def get_all_valid_trips(cls):
        query = "SELECT eventos.*, CONCAT(usuarios.nombre, ' ', usuarios.apellido) AS usuarios_nombre FROM eventos JOIN usuarios ON eventos.usuarios_id = usuarios.id WHERE eventos.fecha_evento >= CURDATE() ORDER BY eventos.fecha_evento ASC;"
        resultados = connectToMySQL('esquema_eventos').query_db(query)
        eventos = []
        if resultados:
            for evento in resultados:
                eventos.append(cls(evento))
        return eventos

    @classmethod
    def get_by_id_with_details(cls, data):
        query = "SELECT eventos.*, CONCAT(usuarios.nombre, ' ', usuarios.apellido) AS usuarios_nombre FROM eventos JOIN usuarios ON eventos.usuarios_id = usuarios.id WHERE eventos.id = %(id)s;"
        resultados = connectToMySQL('esquema_eventos').query_db(query, data)
        if not resultados:
            return None
        evento = cls(resultados[0])
        return evento

    @classmethod
    def update(cls, data):
        query = "UPDATE eventos SET nombre = %(nombre)s, ubicacion = %(ubicacion)s, fecha_evento = %(fecha_evento)s, detalle = %(detalle)s, updated_at = NOW() WHERE id = %(id)s;"
        return connectToMySQL('esquema_eventos').query_db(query, data)

    @classmethod
    def delete(cls, data):
        query = "DELETE FROM eventos WHERE id = %(id)s;"
        return connectToMySQL('esquema_eventos').query_db(query, data)

    @staticmethod
    def validar_evento(evento):
        es_valido = True
        if(len(evento['nombre'].strip())) < 3:
            flash('El nombre del evento debe tener al menos 3 caracteres para crearse', 'evento')
            es_valido = False
        if(len(evento['ubicacion'].strip())) < 3:
            flash('La ubicación del evento debe tener al menos 3 caracteres para crearse', 'evento')
            es_valido = False
        if(len(evento['detalle'].strip())) < 3:
            flash('El detalle del evento debe tener al menos 3 caracteres para crearse', 'evento')
            es_valido = False
        if not evento['fecha_evento']:
            flash('Debe seleccionar una fecha para el evento', 'evento')
            es_valido = False
        try:
            fecha_programada = datetime.strptime(evento['fecha_evento'], '%Y-%m-%d').date()
            hoy = date.today()
            if fecha_programada < hoy:
                flash('La fecha del evento no puede ser una fecha del pasado', 'evento')
                es_valido = False
        except ValueError:
            flash('Formato de fecha invalido', 'evento')
            es_valido = False
        return es_valido