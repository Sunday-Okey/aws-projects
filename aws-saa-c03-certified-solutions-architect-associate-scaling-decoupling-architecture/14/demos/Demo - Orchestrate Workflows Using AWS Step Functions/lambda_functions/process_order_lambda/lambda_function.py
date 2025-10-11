import json

def lambda_handler(event, context):
    # Process the order (e.g., save to a database, trigger other workflows, etc.)
    print(f"Processing order: {json.dumps(event)}")
    return {"status": "Order Lambda has processed this order successfully"}
