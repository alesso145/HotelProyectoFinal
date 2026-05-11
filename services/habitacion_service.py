#habitacion_service.py

from repositories import habitacion_repository
from database.models import Habitacion

def crear_habitacion(data):

    try:

        if data.get('capacidad', 0) <= 0:
            return {
                "exito": False,
                "error": "La capacidad debe ser mayor a 0"
            }

        nueva_habitacion = Habitacion(
            numero=data['numero'],
            piso=data['piso'],
            capacidad=data['capacidad'],
            disponible=data.get('disponible', True),
            tipo_id=data['tipo_id'],
            usuario_id=data['usuario_id']
        )

        habitacion_repository.guardar_habitacion(nueva_habitacion)

        return {
            "exito": True,
            "habitacion": nueva_habitacion
        }

    except Exception as e:

        return {
            "exito": False,
            "error": str(e)
        }
