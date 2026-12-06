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
        VALUES (?, ?, ?, ?, ?, ?)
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

def delete(appointment_id):
    db = connect_db()
    cursor = db.cursor()

    cursor.execute("""
        DELETE FROM Prescriptions
        WHERE RecordID IN (SELECT RecordID FROM MedicalRecords WHERE AppointmentID = ?)
    """, (appointment_id,))
    cursor.execute("DELETE FROM MedicalRecords WHERE AppointmentID = ?", (appointment_id,))
    cursor.execute("DELETE FROM Invoices WHERE AppointmentID = ?", (appointment_id,))
    cursor.execute("DELETE FROM Appointments WHERE AppointmentID = ?", (appointment_id,))
    db.commit()

    cursor.close()
    db.close()

def update(appointment_id, patient_id, doctor_id, room_id, staff_id, appointment_date, appointment_time):
    db = connect_db()
    cursor = db.cursor()

    query = """
        UPDATE appointments
        SET PatientID = ?,
            DoctorID = ?,
            RoomID = ?,
            StaffID = ?,
            AppointmentDate = ?,
            AppointmentTime = ?
        WHERE AppointmentID = ?
    """

    values = (
        patient_id,
        doctor_id,
        room_id,
        staff_id,
        appointment_date,
        appointment_time,
        appointment_id
    )

    cursor.execute(query, values)
    db.commit()

    cursor.close()
    db.close()
