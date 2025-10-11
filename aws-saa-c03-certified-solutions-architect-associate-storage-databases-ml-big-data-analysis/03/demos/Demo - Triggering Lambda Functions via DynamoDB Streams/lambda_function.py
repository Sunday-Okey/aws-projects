import os
import json
import boto3
from datetime import datetime

# Initialize the DynamoDB client
dynamodb = boto3.resource("dynamodb")

# Table name is read from the environment variable
TARGET_TABLE_NAME = os.environ["TARGET_TABLE_NAME"]
target_table = dynamodb.Table(TARGET_TABLE_NAME)


def lambda_handler(event, context):
    print(f"Here is the event: {event}")

    for record in event["Records"]:
        # Check if the event is a modification or removal
        if record["eventName"] in ["MODIFY", "REMOVE"]:
            # Get the old image (state before the change)
            old_image = record["dynamodb"].get("OldImage")

            if old_image:
                # Convert DynamoDB JSON format to a standard JSON/dictionary
                deserialized_old_image = {
                    k: list(v.values())[0] for k, v in old_image.items()
                }

                # Add current date and time attribute
                deserialized_old_image["RecordedAt"] = datetime.utcnow().isoformat()

                # Write the old image to the target DynamoDB table
                try:
                    target_table.put_item(Item=deserialized_old_image)
                    print(
                        f"Successfully wrote old image to {TARGET_TABLE_NAME}: {json.dumps(deserialized_old_image)}"
                    )
                except Exception as e:
                    print(f"Failed to write old image to {TARGET_TABLE_NAME}: {e}")

        # Log the new image for insertions or modifications
        if record["eventName"] in ["INSERT", "MODIFY"]:
            new_image = record["dynamodb"].get("NewImage")

            if new_image:
                # Log the new image details
                deserialized_new_image = {
                    k: list(v.values())[0] for k, v in new_image.items()
                }
                print(f"New image logged: {json.dumps(deserialized_new_image)}")

    return "Stream processing complete"
