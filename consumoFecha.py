import boto3
from decimal import Decimal
from datetime import datetime

dynamodb = boto3.resource('dynamodb', region_name='us-east-1')
table = dynamodb.Table('ClientesHumaya')

cliente_id = ''
platillo = ""

fecha = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

response = table.update_item(
    Key={
        'cliente_id': cliente_id
    },
    UpdateExpression="""
        SET visitas = if_not_exists(visitas, :cero) + :inc,
        ultimo_consumo = :platillo,
        ultima_visita = :fecha,
        platillo_favorito = :platillo
    """,
    ExpressionAttributeValues={
        ':inc': Decimal(1),
        ':cero': Decimal(0),
        ':platillo': platillo,
        ':fecha': fecha
    },
    ReturnValues="UPDATED_NEW"
)

print("Visita registrada correctamente")
print(response['Attributes'])