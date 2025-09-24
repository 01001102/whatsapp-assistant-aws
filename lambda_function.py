import json
import boto3
import os

bedrock = boto3.client('bedrock-runtime')
dynamodb = boto3.resource('dynamodb')
table = dynamodb.Table(os.environ['DYNAMODB_TABLE'])

def lambda_handler(event, context):
    if event['httpMethod'] == 'GET':
        return verify_webhook(event)
    
    body = json.loads(event['body'])
    if 'entry' in body:
        for entry in body['entry']:
            for change in entry['changes']:
                if change['field'] == 'messages':
                    process_message(change['value'])
    
    return {'statusCode': 200, 'body': 'OK'}

def verify_webhook(event):
    params = event.get('queryStringParameters', {})
    if (params.get('hub.mode') == 'subscribe' and 
        params.get('hub.verify_token') == os.environ.get('WHATSAPP_VERIFY_TOKEN')):
        return {'statusCode': 200, 'body': params.get('hub.challenge')}
    return {'statusCode': 403, 'body': 'Forbidden'}

def process_message(data):
    if 'messages' not in data:
        return
    
    for msg in data['messages']:
        if msg['type'] == 'text':
            text = msg['text']['body']
            response = get_ai_response(text)
            print(f"IA: {response}")
            # Aqui você implementaria o envio via WhatsApp API

def get_ai_response(text):
    try:
        response = bedrock.invoke_model(
            modelId='anthropic.claude-3-sonnet-20240229-v1:0',
            body=json.dumps({
                'anthropic_version': 'bedrock-2023-05-31',
                'max_tokens': 500,
                'messages': [{'role': 'user', 'content': f'Responda em português: {text}'}]
            })
        )
        result = json.loads(response['body'].read())
        return result['content'][0]['text']
    except:
        return "Desculpe, erro no processamento."