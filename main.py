from fastapi import FastAPI
import psycopg2
import os

app = FastAPI()

# Obtenemos la URL de la base de datos desde las variables de entorno del docker-compose
DATABASE_URL = os.getenv("DATABASE_URL")

@app.get("/")
def home():
    try:
        # Intentamos una conexión rápida para verificar que el DB funciona
        conn = psycopg2.connect(DATABASE_URL)
        cur = conn.cursor()
        cur.execute('SELECT version();')
        db_version = cur.fetchone()
        cur.close()
        conn.close()
        return {"status": "Online", "database": db_version[0]}
    except Exception as e:
        return {"status": "Error", "detail": str(e)}