# Proyecto: Sistema de Gestión de Hotel con Flask y PostgreSQL

---

## Descripción General

Este proyecto tiene como finalidad el desarrollo de competencias en el uso del microframework Flask de Python, abordando su implementación desde fundamentos hasta la construcción de una aplicación web completa. Se integra un backend basado en Flask con una base de datos PostgreSQL, permitiendo comprender el ciclo completo de desarrollo de aplicaciones web modernas.

---

## Objetivos

- Desarrollar habilidades en el uso de Flask desde nivel básico hasta intermedio
- Diseñar e implementar una API REST funcional
- Integrar bases de datos PostgreSQL en aplicaciones web
- Aplicar buenas prácticas en arquitectura backend

---

## Tecnologías Utilizadas

| Tecnología     | Descripción                          |
|----------------|--------------------------------------|
| Python + Flask | Backend microframework               |
| PostgreSQL     | Sistema de base de datos relacional  |
| SQLAlchemy     | ORM para manejo de base de datos     |
| REST API       | Comunicación cliente-servidor        |

---

## Arquitectura del Proyecto

```
ProyectoHotel/
├── app.py                          # Punto de entrada de la aplicación
├── .env                            # Variables de entorno (credenciales BD)
├── database/
│   ├── __init__.py                 # Inicialización de SQLAlchemy
│   └── models.py                   # Modelos: Usuario, Huesped, TipoHabitacion, Habitacion, Reserva
├── repositories/
│   ├── habitacion_repository.py    # Acceso a datos de habitaciones
│   └── usuario_repository.py
├── services/
│   ├── habitacion_service.py       # Lógica de negocio de habitaciones
│   ├── reserva_service.py
│   └── usuario_service.py
└── routes/
    ├── habitacion_routes.py        # Endpoints de habitaciones
    ├── reserva_routes.py
    └── usuario_routes.py
```

---

## Modelos de Base de Datos

- **usuarios** — Recepcionistas y administradores del sistema
- **huespedes** — Personas que realizan reservas en el hotel
- **tipos_habitacion** — Categorías de habitación (simple, doble, suite, etc.)
- **habitaciones** — Habitaciones disponibles del hotel
- **reservas** — Reservas con fechas de entrada, salida y estado
