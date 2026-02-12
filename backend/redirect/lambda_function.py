import json
import boto3

dynamodb = boto3.resource('dynamodb')
table = dynamodb.Table('url-shortener')


def lambda_handler(event, context):
    try:
        short_code = event.get('pathParameters', {}).get('code')

        if not short_code:
            return {
                'statusCode': 400,
                'headers': {'Content-Type': 'application/json'},
                'body': json.dumps({'error': 'Short code required'})
            }

        response = table.get_item(Key={'shortCode': short_code})

        if 'Item' not in response:
            return {
                'statusCode': 404,
                'headers': {'Content-Type': 'application/json'},
                'body': json.dumps({'error': 'Short URL not found'})
            }

        long_url = response['Item']['longUrl']

        try:
            table.update_item(
                Key={'shortCode': short_code},
                UpdateExpression='SET clicks = if_not_exists(clicks, :zero) + :inc',
                ExpressionAttributeValues={':inc': 1, ':zero': 0}
            )
        except Exception:
            pass

        return {
            'statusCode': 302,
            'headers': {
                'Location': long_url,
                'Cache-Control': 'no-cache'
            },
            'body': ''
        }

    except Exception:
        return {
            'statusCode': 500,
            'headers': {'Content-Type': 'application/json'},
            'body': json.dumps({'error': 'Internal server error'})
        }