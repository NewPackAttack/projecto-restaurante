import boto3

dynamodb = boto3.resource('dynamodb', region_name='us-east-1')
table = dynamodb.Table('Reservaciones')

response = table.scan()

if response['Count'] == 0:
    print("No hay reservaciones")
else:
    print(f"Hay {response['Count']} reservaciones:")
for item in response['Items']:
    print(item)