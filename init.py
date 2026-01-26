from app import app, db, Medico, Paciente

with app.app_context():
    # Borrar todas las tablas (opcional)
    db.drop_all()
    print("Tablas eliminadas (si existían).")

    # Crear todas las tablas
    db.create_all()
    print("Tablas creadas correctamente.")

    # Crear médicos de prueba
    m1 = Medico(dni="12345678A", nombre="Dr. Juan", especialidad="Cardiología", telefono="600111222", email="juan@clinica.com")
    m2 = Medico(dni="87654321B", nombre="Dra. Marta", especialidad="Pediatría", telefono="600333444", email="marta@clinica.com")
    db.session.add_all([m1, m2])
    db.session.commit()
    print(f"Médicos creados: {m1.nombre}, {m2.nombre}")

    # Crear pacientes de prueba
    p1 = Paciente(historia_clinica="HC001", nombre="Luis Pérez", edad=30, telefono="600555666", medico_id=m1.id, estado_salud=3)
    p2 = Paciente(historia_clinica="HC002", nombre="Ana Gómez", edad=25, telefono="600777888", medico_id=m2.id, estado_salud=4)
    db.session.add_all([p1, p2])
    db.session.commit()
    print(f"Pacientes creados: {p1.nombre}, {p2.nombre}")

    print("Base de datos inicializada con éxito ✅")

