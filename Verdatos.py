import boto3

dynamodb = boto3.resource('dynamodb', region_name='us-east-1')
table = dynamodb.Table('ClientesHumaya')

cliente_id = '2'  # cambia el ID que quieras consultar

response = table.get_item(
Key={'cliente_id': cliente_id}
)

if 'Item' in response:
    print("Datos del cliente:")
    print(response['Item'])
else:
    print("Cliente no encontrado")