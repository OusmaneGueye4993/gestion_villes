import pymysql

# Configuration MySQL
DB_CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": "NouveauMotDePasse123!",
    "database": "mini_projet_db",
    "cursorclass": pymysql.cursors.DictCursor
}


def get_db_connection():
    return pymysql.connect(**DB_CONFIG)