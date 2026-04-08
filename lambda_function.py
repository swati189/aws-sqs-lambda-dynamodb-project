import json
import boto3

dynamodb = boto3.resource('dynamodb')
table = dynamodb.Table('FileProcessingData')

def lambda_handler(event, context):
    for record in event['Records']:
        body = json.loads(record['body'])
        
        table.put_item(Item={
            'fileName': body['fileName'],
            'status': body['status']
        })
    
    return {'statusCode': 200}