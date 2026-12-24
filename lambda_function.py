import json
from decimal import Decimal
import boto3

table = boto3.resource('dynamodb').Table('users')

def reply(status, body):
    return {
        'statusCode': status,
        'headers': {
            'Content-Type': 'application/json',
            'Access-Control-Allow-Origin': '*'
        },
        'body': json.dumps(body, default=str)
    }

def lambda_handler(event, context):
    method = event.get('httpMethod')
    if method not in ('GET', 'POST', 'PUT', 'DELETE'):
        return reply(400, 'Unsupported method')

    if method in ('GET', 'DELETE'):
        data = event.get('queryStringParameters') or {}
    else:
        try:
            data = json.loads(event.get('body') or '{}', parse_float=Decimal)
        except json.JSONDecodeError:
            return reply(400, 'Invalid JSON')

    user_id = data.get('id')
    if not user_id:
        return reply(400, 'id is required')

    if method == 'POST':
        table.put_item(Item=data)
        return reply(200, 'User created')

    if method == 'GET':
        item = table.get_item(Key={'id': user_id}).get('Item')
        if not item:
            return reply(404, 'User not found')
        return reply(200, item)

    if method == 'PUT':
        if 'info' not in data:
            return reply(400, 'info is required')
        table.update_item(
            Key={'id': user_id},
            UpdateExpression='SET info = :i',
            ExpressionAttributeValues={':i': data['info']}
        )
        return reply(200, 'User updated')

    table.delete_item(Key={'id': user_id})
    return reply(200, 'User deleted')
