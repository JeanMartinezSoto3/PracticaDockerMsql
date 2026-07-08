from flask import Flask
import mysql.connector
import os

app = Flask(__name__)


@app.route("/")
def inicio():
    try:
        conexion = mysql.connector.connect(
            host=os.getenv("DB_HOST"),
            user=os.getenv("DB_USER"),
            password=os.getenv("DB_PASSWORD"),
            database=os.getenv("DB_NAME")
        )

        cursor = conexion.cursor()
        cursor.execute("SELECT DATABASE()")
        base_datos = cursor.fetchone()[0]

        cursor.close()
        conexion.close()

        return f"""
        <h1>Hola mundo desde Flask y Docker</h1>
        <p>Conexión exitosa a MySQL.</p>
        <p>Base de datos conectada: <strong>{base_datos}</strong></p>
        """

    except mysql.connector.Error as error:
        return f"""
        <h1>Hola mundo desde Flask</h1>
        <p>Error al conectar con MySQL:</p>
        <p>{error}</p>
        """


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)