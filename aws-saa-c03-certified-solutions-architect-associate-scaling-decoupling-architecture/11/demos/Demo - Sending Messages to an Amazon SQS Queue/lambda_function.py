import json

def lambda_handler(event, context):
    """
    Lambda function to process messages from an SQS Standard Queue.
    It prints out each message in a human-friendly format.

    Parameters:
        event (dict): The event data passed when the Lambda function is triggered.
        context (LambdaContext): Runtime information provided by AWS Lambda.

    Returns:
        dict: Summary of the processed messages.
    """
    print("Lambda function triggered by SQS Standard Queue.")

    # Loop through each record (message) in the event
    for record in event['Records']:
        # Extract message body
        message_body = record['body']
        
        # Message metadata
        message_id = record['messageId']
        receipt_handle = record['receiptHandle']
        attributes = record.get('attributes', {})
        
        # Print the message details in a human-friendly format
        print("============================")
        print("New Message Received:")
        print("============================")
        print(f"Message ID: {message_id}")
        print(f"Receipt Handle: {receipt_handle}")
        print("Attributes:")
        for key, value in attributes.items():
            print(f"  {key}: {value}")
        print("Body:")
        print(json.dumps(json.loads(message_body), indent=4) if is_json(message_body) else message_body)
        print("============================")

    return {
        "statusCode": 200,
        "body": f"Processed {len(event['Records'])} messages."
    }

def is_json(mystring):
    """
    Utility function to check if a string is JSON.

    Parameters:
        mystring (str): The string to check.
    
    Returns:
        bool: True if the string is JSON, False otherwise.
    """
    try:
        json.loads(mystring)
    except ValueError:
        return False
    return True
