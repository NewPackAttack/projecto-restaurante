import boto3
from datetime import datetime
from decimal import Decimal
import uuid

dynamodb = boto3.resource('dynamodb', region_name='us-east-1')
table = dynamodb.Table('Reservaciones')

reservacion_id = str(uuid.uuid4())  # ID único automático
cliente_id = "2"

fecha_reserva = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
numero_personas = Decimal(4)
estado = "confirmada"

table.put_item(
    Item={
        'reservacion_id': reservacion_id,
        'cliente_id': cliente_id,
        'fecha_reserva': fecha_reserva,
        'numero_personas': numero_personas,
        'estado': estado
    }
)

print("Reservación creada correctamente")
print("ID:", reservacion_id)