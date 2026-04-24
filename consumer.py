from kafka import KafkaConsumer
import json

consumer = KafkaConsumer(
    'transacoes',
    bootstrap_servers=['localhost:9092'],
    auto_offset_reset='earliest',
    value_deserializer=lambda v: json.loads(v.decode('utf-8'))
)

print("Consumer iniciado. Aguardando mensagens...")

for message in consumer:
    dados = message.value
    print(f"Mensagem recebida - ID: {dados['id']} | Evento: {dados['evento']} | Valor: R${dados['valor']}")
