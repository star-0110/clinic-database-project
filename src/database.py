import pyodbc

def connect_db():
    try:
        conn = pyodbc.connect(
            "DRIVER={ODBC Driver 18 for SQL Server};"
            "SERVER=localhost;"
            "DATABASE=clinic_db;"
            "Trusted_Connection=yes;"
            "TrustServerCertificate=yes;"
        )

        return conn

    except pyodbc.Error as e:
        print("Database connection failed:", e)
        return None