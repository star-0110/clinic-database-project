from database import connect_db

def load():
    db = connect_db()
    cursor = db.cursor()

    cursor.execute("SELECT * FROM appointments")
    rows = cursor.fetchall()

    cursor.close()
    db.close()

    return rows

def create(patient_id, doctor_id, room_id, staff_id, appointment_date, appointment_time):
    db = connect_db()
    cursor = db.cursor()

    query = """
        INSERT INTO appointments
        (PatientID, DoctorID, RoomID, StaffID, AppointmentDate, AppointmentTime)
        VALUES (%s, %s, %s, %s, %s, %s)
    """

    values = (
        patient_id,
        doctor_id,
        room_id,
        staff_id,
        appointment_date,
        appointment_time
    )

    cursor.execute(query, values)
    db.commit()

    cursor.close()
    db.close()