import boto3
from decimal import Decimal
from datetime import datetime
import uuid

# Conexión

dynamodb = boto3.resource('dynamodb', region_name='us-east-1')

tabla_clientes = dynamodb.Table('ClientesHumaya')
tabla_reservaciones = dynamodb.Table('Reservaciones')

# =========================

# 1. REGISTRAR CLIENTE

# =========================

cliente_id = "1"

tabla_clientes.put_item(
Item={
'cliente_id': cliente_id,
'nombre': 'Agustin Alonso',
'tel': '6672093223',
'visitas': Decimal(0),
'platillo_favorito': '',
'ultimo_consumo': '',
'ultima_visita': ''
}
)

print("Cliente registrado")

# =========================

# 2. CREAR RESERVACIÓN

# =========================

reservacion_id = str(uuid.uuid4())

tabla_reservaciones.put_item(
Item={
'reservacion_id': reservacion_id,
'cliente_id': cliente_id,
'fecha_reserva': datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
'numero_personas': Decimal(4),
'estado': 'confirmada'
}
)

print("Reservación creada")

# =========================

# 3. REGISTRAR VISITA

# =========================

platillo = "Ribeye"

tabla_clientes.update_item(
Key={'cliente_id': cliente_id},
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
':fecha': datetime.now().strftime("%Y-%m-%d %H:%M:%S")
}
)

print("Visita registrada")



## SCRIPT PARTA VER TODA LA INFORMACION

import boto3

dynamodb = boto3.resource('dynamodb', region_name='us-east-1')

tabla_clientes = dynamodb.Table('ClientesHumaya')
tabla_reservaciones = dynamodb.Table('Reservaciones')

# =========================

# VER CLIENTES

# =========================

print("=== CLIENTES ===")
response_clientes = tabla_clientes.scan()

if response_clientes['Count'] == 0:
    print("No hay clientes")
else:
    for item in response_clientes['Items']:
        print(item)

# =========================

# VER RESERVACIONES

# =========================

print("\n=== RESERVACIONES ===")
response_reservaciones = tabla_reservaciones.scan()

if response_reservaciones['Count'] == 0:
    print("No hay reservaciones")
else:
    for item in response_reservaciones['Items']:
        print(item)