#habitacion_repository.py
from database import db
from database.models import Habitacion


def guardar_habitacion(habitacion):

    db.session.add(habitacion)
    db.session.commit()
    return habitacion
