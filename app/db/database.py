import mysql.connector

def get_db_connection():
    return mysql.connector.connect(
        host="localhost",
        user="clinica_user",
        password="1234",
        database="expediente_db",
        auth_plugin="mysql_native_password"
    )
