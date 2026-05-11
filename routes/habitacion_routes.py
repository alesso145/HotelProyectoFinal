#habitacion_routes.py

from flask import Blueprint, jsonify, request
from services import habitacion_service

# Creacion de un blueprint
habitaciones_bp = Blueprint('habitaciones', __name__)

# CRUD de habitaciones

# Crear una habitacion
@habitaciones_bp.route('/habitaciones', methods=['POST'])
def crear_habitacion():

    data = request.get_json()

    resultado = habitacion_service.crear_habitacion(data)

    if resultado['exito']:
        return jsonify({
            "mensaje": "Habitacion creada correctamente",
            "habitacion": resultado['habitacion'].to_dict()
        }), 201
    else:
        return jsonify({
            "mensaje": "Error al crear la habitacion",
            "error": resultado['error']
        }), 500
