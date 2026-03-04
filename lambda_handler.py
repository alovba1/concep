

# Importa la biblioteca boto3 para interactuar con servicios de aws como por ejemplo sqs
import boto3
# Importa la biblioteca json para manejar datos en formato json
import json
# Importa la biblioteca requests para hacer peticiones http como llamar a otros microservicios
import requests

# Crea un cliente de sqs apuntando a un endpoint local por ejemplo, usando Localstack
sqs = boto3.client("sqs", endpoint_url="http://localhost:4566", region_name="us-east-1")
# Define la url de la cola sqs desde la que se recibirán los mensajes
queue_url = "http://localhost:4566/000000000000/poliza-queue"
# Define la función principal que simula el comportamiento de una función Lambda
def handler():
    # Recibe hasta 5 mensajes de la cola, esperando hasta 2 segundos si no hay mensajes disponibles
    mensajes = sqs.receive_message(QueueUrl=queue_url, MaxNumberOfMessages=5, WaitTimeSeconds=2)
     # Verifica si se recibieron mensajes
    if "Messages" in mensajes:
            # Itera sobre cada mensaje recibido
        for msg in mensajes["Messages"]:
             # Convierte el cuerpo del mensaje que está en formato json a un diccionario de python
            data = json.loads(msg["Body"])
            print(" Lambda recibió:", data)
            
            # Llamada al microservicio de Emisión
             # Realiza una petición post al microservicio de emisión, enviando los datos del cliente
            r = requests.post("http://localhost:5000/emitir", json=data)
            #Imprime la respuesta que devuelve el microservicio de emisión
            print(" Respuesta de Emisión:", r.json())
            
            # Borrar mensaje de la cola
            sqs.delete_message(QueueUrl=queue_url, ReceiptHandle=msg["ReceiptHandle"])

#Esta línea asegura que la función handler() se ejecute solo si el script se corre directamente
if __name__ == "__main__":
    handler()
