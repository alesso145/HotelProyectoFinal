#models.py
from . import db

class Usuario(db.Model):
    # Representa a los recepcionistas o administradores del hotel, NO a los huéspedes
    __tablename__ = 'usuarios'

    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(50), nullable=False)
    email = db.Column(db.String(50), unique=True, nullable=False)
    contrasena = db.Column(db.String(50), nullable=False)
    rol = db.Column(db.String(50), nullable=False)
    activo = db.Column(db.Boolean, nullable=False, default=True)

    # Relaciones con otras tablas
    habitaciones_registradas = db.relationship('Habitacion', backref='recepcionista', lazy=True)
    reservas_tramitadas = db.relationship('Reserva', backref='recepcionista', lazy=True)

    def to_dict(self):
        return {
            'id': self.id,
            'nombre': self.nombre,
            'email': self.email,
            'rol': self.rol
        }


class Huesped(db.Model):
    # Aquí van los huéspedes que hacen reservas en el hotel
    __tablename__ = 'huespedes'

    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(50), nullable=False)
    cedula = db.Column(db.String(20), unique=True, nullable=False)
    fecha_registro = db.Column(db.Date, nullable=False)
    email = db.Column(db.String(50), unique=True, nullable=False)
    telefono = db.Column(db.String(20), nullable=False)
    nacionalidad = db.Column(db.String(50), nullable=False)

    # Relaciones con otras tablas
    reservas = db.relationship('Reserva', backref='huesped', lazy=True)

    def to_dict(self):
        return {
            'id': self.id,
            'nombre': self.nombre,
            'cedula': self.cedula,
            'registrado_desde': self.fecha_registro,
            'email': self.email,
            'telefono': self.telefono,
            'nacionalidad': self.nacionalidad
        }


class TipoHabitacion(db.Model):
    # Tabla que contiene los tipos de habitación (simple, doble, suite, etc.)
    __tablename__ = 'tipos_habitacion'

    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(50), nullable=False)
    descripcion = db.Column(db.String(200), nullable=False)
    precio_noche = db.Column(db.Float, nullable=False)

    # Relaciones con otras tablas
    habitaciones = db.relationship('Habitacion', backref='tipo', lazy=True)

    def to_dict(self):
        return {
            'id': self.id,
            'nombre': self.nombre,
            'descripcion': self.descripcion,
            'precio_noche': self.precio_noche
        }


class Habitacion(db.Model):
    # Tabla que contiene las habitaciones del hotel
    __tablename__ = 'habitaciones'

    id = db.Column(db.Integer, primary_key=True)
    numero = db.Column(db.String(10), unique=True, nullable=False)
    piso = db.Column(db.Integer, nullable=False)
    capacidad = db.Column(db.Integer, nullable=False)
    disponible = db.Column(db.Boolean, nullable=False, default=True)

    # Relaciones con otras tablas
    tipo_id = db.Column(db.Integer, db.ForeignKey('tipos_habitacion.id'), nullable=False)
    usuario_id = db.Column(db.Integer, db.ForeignKey('usuarios.id'), nullable=False)
    reservas = db.relationship('Reserva', backref='habitacion', lazy=True)

    def to_dict(self):
        return {
            'id': self.id,
            'numero': self.numero,
            'piso': self.piso,
            'capacidad': self.capacidad,
            'disponible': self.disponible,
            'tipo_id': self.tipo_id
        }


class Reserva(db.Model):
    # Tabla que contiene las reservas del hotel
    __tablename__ = 'reservas'

    id = db.Column(db.Integer, primary_key=True)
    fecha_reserva = db.Column(db.Date, nullable=False)
    fecha_entrada = db.Column(db.Date, nullable=False)
    fecha_salida = db.Column(db.Date, nullable=False)
    fecha_entrega = db.Column(db.Date, nullable=False)
    estado = db.Column(db.String(20), nullable=False)
    total = db.Column(db.Float, nullable=False, default=0.0)

    # Relaciones con otras tablas
    habitacion_id = db.Column(db.Integer, db.ForeignKey('habitaciones.id'), nullable=False)
    huesped_id = db.Column(db.Integer, db.ForeignKey('huespedes.id'), nullable=False)
    usuario_id = db.Column(db.Integer, db.ForeignKey('usuarios.id'), nullable=False)

    def to_dict(self):
        return {
            'id': self.id,
            'fecha_reserva': self.fecha_reserva,
            'fecha_entrada': self.fecha_entrada,
            'fecha_salida': self.fecha_salida,
            'fecha_entrega': self.fecha_entrega,
            'estado': self.estado,
            'total': self.total,
            'habitacion_id': self.habitacion_id,
            'huesped_id': self.huesped_id,
            'usuario_id': self.usuario_id
        }
