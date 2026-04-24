from kafka import KafkaProducer
import json
import time

producer = KafkaProducer(
    bootstrap_servers=['localhost:9092'],
    value_serializer=lambda v: json.dumps(v).encode('utf-8')
)

print("Producer iniciado. Enviando mensagens...")

for i in range(5):
    message = {
        "id": i,
        "evento": "pagamento",
        "valor": (i + 1) * 100.0,
        "status": "processando",
        "timestamp": time.time()
    }
    producer.send('transacoes', value=message)
    print(f"Mensagem enviada: {message}")
    time.sleep(1)

producer.flush()
print("Todas as mensagens enviadas!")
