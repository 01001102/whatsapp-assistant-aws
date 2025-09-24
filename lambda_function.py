import json
import boto3
import os
from datetime import datetime

# Clientes AWS
bedrock = boto3.client('bedrock-runtime')
dynamodb = boto3.resource('dynamodb')
table = dynamodb.Table(os.environ['DYNAMODB_TABLE'])

def lambda_handler(event, context):
    """Handler principal da função Lambda"""
    try:
        if event['httpMethod'] == 'GET':
            return verify_webhook(event)
        
        if event['httpMethod'] == 'POST':
            return process_webhook(event)
            
    except Exception as e:
        print(f"Erro: {str(e)}")
        return {
            'statusCode': 500,
            'body': json.dumps({'error': 'Erro interno do servidor'})
        }

def verify_webhook(event):
    """Verifica webhook do WhatsApp"""
    params = event.get('queryStringParameters') or {}
    
    mode = params.get('hub.mode')
    token = params.get('hub.verify_token')
    challenge = params.get('hub.challenge')
    
    verify_token = os.environ.get('WHATSAPP_VERIFY_TOKEN')
    
    if mode == 'subscribe' and token == verify_token:
        print("Webhook verificado com sucesso")
        return {
            'statusCode': 200,
            'body': challenge
        }
    
    print("Falha na verificação do webhook")
    return {
        'statusCode': 403,
        'body': 'Forbidden'
    }

def process_webhook(event):
    """Processa mensagens do webhook"""
    try:
        body = json.loads(event['body'])
        
        if 'entry' not in body:
            return {'statusCode': 200, 'body': 'OK'}
        
        for entry in body['entry']:
            for change in entry.get('changes', []):
                if change.get('field') == 'messages':
                    process_messages(change['value'])
        
        return {'statusCode': 200, 'body': 'OK'}
        
    except Exception as e:
        print(f"Erro processando webhook: {str(e)}")
        return {'statusCode': 200, 'body': 'OK'}

def process_messages(data):
    """Processa mensagens individuais"""
    if 'messages' not in data:
        return
    
    for message in data['messages']:
        try:
            message_id = message['id']
            phone = message['from']
            
            # Salvar mensagem no DynamoDB
            save_message(message_id, phone, message)
            
            # Processar por tipo
            if message['type'] == 'text':
                text = message['text']['body']
                response = get_ai_response(text)
                print(f"Resposta IA para {phone}: {response}")
                # Aqui você implementaria o envio via WhatsApp API
                
        except Exception as e:
            print(f"Erro processando mensagem: {str(e)}")

def save_message(message_id, phone, message_data):
    """Salva mensagem no DynamoDB"""
    try:
        table.put_item(
            Item={
                'message_id': message_id,
                'phone': phone,
                'timestamp': datetime.now().isoformat(),
                'message_data': message_data
            }
        )
        print(f"Mensagem {message_id} salva no DynamoDB")
    except Exception as e:
        print(f"Erro salvando no DynamoDB: {str(e)}")

def get_ai_response(text):
    """Gera resposta usando Amazon Bedrock"""
    try:
        response = bedrock.invoke_model(
            modelId='anthropic.claude-3-sonnet-20240229-v1:0',
            body=json.dumps({
                'anthropic_version': 'bedrock-2023-05-31',
                'max_tokens': 500,
                'messages': [{
                    'role': 'user',
                    'content': f'Responda em português brasileiro de forma amigável: {text}'
                }]
            })
        )
        
        result = json.loads(response['body'].read())
        return result['content'][0]['text']
        
    except Exception as e:
        print(f"Erro no Bedrock: {str(e)}")
        return "Desculpe, não consegui processar sua mensagem no momento. Tente novamente mais tarde."