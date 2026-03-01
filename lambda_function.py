import json

def lambda_handler(event, context):
    # event['queryStringParameters'] will be a dictionary of whatever is in the URL
    query_params = event.get('queryStringParameters')
    
    # If the URL has ?name=Weddy, then name becomes "Weddy"
    # If there is no name in the URL, it defaults to "World"
    name = "World"
    if query_params and 'name' in query_params:
        name = query_params['name']

    return {
        'statusCode': 200,
        'body': json.dumps({'message': f"Hello {name} from Serverless!"})
    }