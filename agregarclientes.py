import boto3
from decimal import Decimal

dynamodb = boto3.resource('dynamodb', region_name='us-east-1')
table = dynamodb.Table('ClientesHumaya')

cliente = {
    'cliente_id': '',  # cambia el ID para cada cliente
    'nombre': '',
    'tel': '',
    'visitas': Decimal(0),
    'platillo_favorito': '',
    'ultimo_consumo': '',
    'ultima_visita': ''
}

table.put_item(Item=cliente)

print("Cliente registrado correctamente")