

# Importa la biblioteca boto3 para interactuar con servicios de aws 
import boto3
# Importa la biblioteca json para convertir datos entre diccionarios y cadenas json
import json

# Crea un cliente de SQS apuntando a un endpoint local (como LocalStack)
sqs = boto3.client("sqs", endpoint_url="http://localhost:4566", region_name="us-east-1")

# Define la url de la cola SQS donde se enviarán los mensajes
queue_url = "http://localhost:4566/000000000000/poliza-queue"

# Define una función para evaluar al cliente
def evaluar_cliente(cliente):
     # Si el riesgo del cliente es bajo, se aprueba la suscripción
    if cliente["riesgo"] == "bajo":
        # Se crea un mensaje con los datos del cliente
        mensaje = {
            "clienteId": cliente["id"],
            "nombre": cliente["nombre"],
            "producto": "Seguro de vida"
        }
        # Se envía el mensaje a la cola SQS en formato json
        sqs.send_message(QueueUrl=queue_url, MessageBody=json.dumps(mensaje))
         # Se imprime un mensaje indicando que el cliente fue aprobado
        print(" Cliente aprobado, mensaje enviado a SQS")
    else:
         # Si el riesgo es alto, se rechaza al cliente
        print(" Cliente rechazado por riesgo alto")

# Ejemplo  Bloque principal que se ejecuta si el script se corre directamente
if __name__ == "__main__":
    # Se evalúa un cliente de ejemplo con riesgo bajo
    evaluar_cliente({"id": 1, "nombre": "Juan Pérez", "riesgo": "bajo"})
