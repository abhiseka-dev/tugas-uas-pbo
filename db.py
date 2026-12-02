# database/connection.py
import mysql.connector
from mysql.connector import Error


def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="",          # isi password MySQL kamu jika ada
        database="tugas_uas_pbo",  # ganti sesuai nama database di MySQL
    )