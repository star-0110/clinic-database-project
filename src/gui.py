import tkinter as tk
from tkinter import ttk, messagebox
from tkcalendar import DateEntry
import appointment

root = tk.Tk()
root.title("Clinic Management System")
root.geometry("900x800")

mainFrame = tk.Frame(root, padx=20, pady=20)
mainFrame.pack(fill="both", expand=True)

titleLabel = tk.Label(
    mainFrame,
    text="Clinc Management System",
    font=("Arial", 20, "bold")
)
titleLabel.pack(pady=10)

# functions #

def add_appointment():
    appointment.create(
        patientEntry.get(),
        doctorEntry.get(),
        roomEntry.get(),
        staffEntry.get(),
        dateEntry.get_date(),
        timeEntry.get() + ":00"
    )
    
    refresh_appointments()
    clear_fields()

    messagebox.showinfo(
                    "Success",
                    "Appointment created successfully.") 

def delete_appointment():
    selected = appointmentTable.selection()

    if not selected:
        messagebox.showwarning(
            "Warning",
            "Please select an appointment to delete."
        )
        return

    values = appointmentTable.item(selected[0], "values")

    appointment_id = values[0]

    confirm = messagebox.askyesno(
        "Confirm Delete",
        "Are you sure you want to delete this appointment?"
    )

    if confirm:
        try:
            appointment.delete(appointment_id)

            refresh_appointments()
            clear_fields()

            messagebox.showinfo(
                "Success",
                "Appointment deleted successfully."
            )

        except Exception as e:
            messagebox.showerror(
                "Error",
                f"Could not delete appointment.\n{e}"
            )

def update_appointment():
    selected = appointmentTable.selection()

    if not selected:
        messagebox.showwarning(
            "Warning",
            "Please select an appointment to update."
        )
        return

    if not timeEntry.get():
        messagebox.showwarning(
            "Warning",
            "Please choose a time."
        )
        return

    values = appointmentTable.item(selected[0], "values")
    appointment_id = values[0]

    try:
        appointment.update(
            appointment_id,
            patientEntry.get(),
            doctorEntry.get(),
            roomEntry.get(),
            staffEntry.get(),
            dateEntry.get_date(),
            timeEntry.get() + ":00"
        )

        refresh_appointments()
        clear_fields()

        messagebox.showinfo(
            "Success",
            "Appointment updated successfully."
        )

    except Exception as e:
        messagebox.showerror(
            "Error",
            f"Could not update appointment.\n{e}"
        )

def refresh_appointments():
    for row in appointmentTable.get_children():
        appointmentTable.delete(row)

    rows = appointment.load()

    for row in rows:
        row = list(row)

        row[5] = row[5].strftime("%Y-%m-%d") if row[5] else ""
        row[6] = row[6].strftime("%H:%M") if row[6] else ""

        appointmentTable.insert("", "end", values=row)

def select_appointment(event):
    selected = appointmentTable.selection()

    if selected:
        values = appointmentTable.item(selected[0], "values")

        patientEntry.delete(0, tk.END)
        patientEntry.insert(0, values[1])

        doctorEntry.delete(0, tk.END)
        doctorEntry.insert(0, values[2])

        roomEntry.delete(0, tk.END)
        roomEntry.insert(0, values[3])

        staffEntry.delete(0, tk.END)
        staffEntry.insert(0, values[4])

        dateEntry.set_date(values[5])
        timeEntry.set(values[6])

def clear_fields():
    patientEntry.delete(0, tk.END)
    doctorEntry.delete(0, tk.END)
    roomEntry.delete(0, tk.END)
    staffEntry.delete(0, tk.END)

    dateEntry.set_date(dateEntry._date)
    timeEntry.set("")

# form elements #

formFrame = tk.LabelFrame(
    mainFrame,
    text="Appointment Details",
    padx=15,
    pady=15
)
formFrame.pack(fill="x", pady=10)

patientLabel = tk.Label(formFrame, text="Patient ID")
patientLabel.grid(row=0, column=0, padx=10, pady=5)

patientEntry = tk.Entry(formFrame)
patientEntry.grid(row=0, column=1, padx=10, pady=5)

doctorLabel = tk.Label(formFrame, text="Doctor ID:")
doctorLabel.grid(row=1, column=0, padx=10, pady=5)

doctorEntry = tk.Entry(formFrame)
doctorEntry.grid(row=1, column=1, padx=10, pady=5)

roomLabel = tk.Label(formFrame, text="Room ID:")
roomLabel.grid(row=2, column=0, padx=10, pady=5)

roomEntry = tk.Entry(formFrame)
roomEntry.grid(row=2, column=1, padx=10, pady=5)

staffLabel = tk.Label(formFrame, text="Staff ID:")
staffLabel.grid(row=3, column=0, padx=10, pady=5)

staffEntry = tk.Entry(formFrame)
staffEntry.grid(row=3, column=1, padx=10, pady=5)

dateLabel = tk.Label(formFrame, text="Appointment Date:")
dateLabel.grid(row=4, column=0, padx=10, pady=5)

dateEntry = DateEntry(formFrame, date_pattern="yyyy-mm-dd")
dateEntry.grid(row=4, column=1, padx=10, pady=5)

timeLabel = tk.Label(formFrame, text="Appointment Time:")
timeLabel.grid(row=5, column=0, padx=10, pady=5)

timeEntry = ttk.Combobox(
    formFrame,
    values=["09:00", "09:30", "10:00", "10:30", "11:00"],
    state="readonly"
)
timeEntry.grid(row=5, column=1, padx=10, pady=5)

# crud buttons #

buttonFrame = tk.Frame(mainFrame)
buttonFrame.pack(pady=10)

addButton = tk.Button(
    buttonFrame,
    text="Add",
    width=15,
    command=add_appointment
)
addButton.pack(side="left", padx=5)

updateButton = tk.Button(
    buttonFrame,
    text="Update",
    width=15,
    command=update_appointment
)
updateButton.pack(side="left", padx=5)

deleteButton = tk.Button(
    buttonFrame,
    text="Delete",
    width=15,
    command=delete_appointment
)
deleteButton.pack(side="left", padx=5)

clearButton = tk.Button(
    buttonFrame,
    text="Clear",
    width=15,
    command=clear_fields
)
clearButton.pack(side="left", padx=5)

# table #

tableFrame = tk.LabelFrame(
    mainFrame,
    text="Appointments",
    padx=10,
    pady=10
)
tableFrame.pack(fill="both", expand=True, pady=10)

columns = (
    "AppointmentID",
    "PatientID",
    "DoctorID",
    "RoomID",
    "StaffID",
    "AppointmentDate",
    "AppointmentTime"
)

appointmentTable = ttk.Treeview(
    tableFrame,
    columns=columns,
    show="headings"
)

scrollbar = ttk.Scrollbar(
    tableFrame,
    orient="vertical",
    command=appointmentTable.yview
)
appointmentTable.configure(yscrollcommand=scrollbar.set)

appointmentTable.pack(side="left", fill="both", expand=True)
scrollbar.pack(side="right", fill="y")

for col in columns:
    appointmentTable.heading(col, text=col)
    appointmentTable.column(col, width=120, anchor="center")

appointmentTable.bind("<<TreeviewSelect>>", select_appointment)
refresh_appointments()

def run():
    root.mainloop()
