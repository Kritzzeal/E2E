import os
import json
import boto3
from botocore.exceptions import ClientError

dynamodb = boto3.resource('dynamodb')
table_name = os.environ.get('TABLE_NAME')
table = dynamodb.Table(table_name)

def handler(event, context):
    action = event.get('action')
    item_id = event.get('item_id')

    # BUG TO FIX: In the TS version, the code handled 'data'.
    # In this Python version, I 'forgot' to extract the data payload for the insert.
    extra_data = event.get('data', {})
    if action == 'fetch':
        response = table.get_item(Key={'id': item_id})
        if 'Item' not in response:
            return {
            'statusCode': 404,
            'body': json.dumps({'message': 'Error: Item not found', 'itemId': item_id})
            }
        return {
            'statusCode': 200,
            'body': json.dumps({'message': 'ok - item found', 'data': response['Item']})
        }

    elif action == 'insert':
            # BUG: This currently only inserts the ID and ignores other data fields
            item={'id': item_id,**extra_data}
            table.put_item(Item=item)
            return {
        'statusCode': 200,
        'body': json.dumps({'message': 'ok - item inserted', 'itemId': item_id})
    }

    return {
        'statusCode': 400,
        'body': json.dumps({'message': 'Error: Action not supported'})
    }