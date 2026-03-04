#importar 
#flask: para crear la aplicación web.
#request: para acceder a los datos enviados en las peticiones http.
#jsonify: para convertir respuestas en formato JSON.
from flask import Flask, request, jsonify
#se usará para generar un número de póliza basado en la hora actual
import time
#Creamos la aplicación flask
app = Flask(__name__)
# Definimos una ruta "/emitir" que acepta solo peticiones post
@app.route("/emitir", methods=["POST"])
# Define la función que se ejecutará cuando se reciba una petición POST en la ruta /emitir
def emitir():
    # Obtenemos el json enviado en la petición
    data = request.json
    # Creamos un diccionario que representa la póliza emitida
    poliza = {
        "numero": int(time.time()),
        "cliente": data["nombre"],
        "producto": data["producto"],
        "estado": "emitida"
    }
     # Mostramos en consola la póliza generada para verificar en el log
    print(" Póliza generada:", poliza)
    # Devolvemos la póliza como respuesta en formato json
    return jsonify(poliza)
# Si ejecutamos este archivo directamente :
if __name__ == "__main__":
    # Levantamos el servidor flask en el puerto 5000
    # 'debug=true' permite recargar automáticamente al hacer cambios
    app.run(port=5000, debug=True)
