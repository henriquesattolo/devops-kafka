# devops-kafka 📨

Mensageria com Apache Kafka — producer e consumer em Python.

## Stack

- **Apache Kafka** — plataforma de mensageria
- **Zookeeper** — coordenação do cluster Kafka
- **kafka-python** — cliente Python para Kafka
- **Docker Compose** — orquestra os serviços

## Como executar

```bash
# Subir Kafka e Zookeeper
docker-compose up -d

# Terminal 1 - Consumer (aguarda mensagens)
python3 consumer.py

# Terminal 2 - Producer (envia mensagens)
python3 producer.py
```

## Fluxo
O producer envia eventos de pagamento simulando uma fintech.
O consumer processa cada mensagem em tempo real.

## Caso de uso real

Em fintechs como a Matera, Kafka é usado para:
- Processar transações financeiras em alta escala
- Garantir que nenhum evento seja perdido
- Comunicação assíncrona entre microserviços

## Autor

**Henrique Sattolo** — github.com/henriquesattolo
