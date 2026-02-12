import json
import boto3
import secrets
import string
from datetime import datetime
from urllib.parse import urlparse

dynamodb = boto3.resource('dynamodb')
table = dynamodb.Table('url-shortener')


def generate_short_code(length=6):
    alphabet = string.ascii_letters + string.digits
    return ''.join(secrets.choice(alphabet) for _ in range(length))


def is_valid_url(url):
    try:
        result = urlparse(url)
        return all([result.scheme, result.netloc]) and result.scheme in ['http', 'https']
    except Exception:
        return False


def lambda_handler(event, context):
    headers = {
        'Content-Type': 'application/json',
        'Access-Control-Allow-Origin': '*',
        'Access-Control-Allow-Headers': 'Content-Type',
        'Access-Control-Allow-Methods': 'POST,OPTIONS'
    }

    try:
        body = json.loads(event.get('body', '{}'))
        long_url = body.get('url')

        if not long_url:
            return {
                'statusCode': 400,
                'headers': headers,
                'body': json.dumps({'error': 'URL is required'})
            }

        if not is_valid_url(long_url):
            return {
                'statusCode': 400,
                'headers': headers,
                'body': json.dumps({'error': 'Invalid URL format'})
            }

        for _ in range(5):
            short_code = generate_short_code()
            response = table.get_item(Key={'shortCode': short_code})
            if 'Item' not in response:
                break
        else:
            return {
                'statusCode': 500,
                'headers': headers,
                'body': json.dumps({'error': 'Failed to generate code'})
            }

        table.put_item(
            Item={
                'shortCode': short_code,
                'longUrl': long_url,
                'createdAt': datetime.utcnow().isoformat(),
                'clicks': 0
            }
        )

        return {
            'statusCode': 200,
            'headers': headers,
            'body': json.dumps({
                'shortUrl': short_code,
                'code': short_code,
                'longUrl': long_url
            })
        }

    except Exception:
        return {
            'statusCode': 500,
            'headers': headers,
            'body': json.dumps({'error': 'Internal server error'})
        }