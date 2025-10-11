import json
import boto3
from botocore.exceptions import ClientError

s3 = boto3.client('s3')

def lambda_handler(event, context):
    try:
        # Parse the SNS message
        sns_message = event['Records'][0]['Sns']['Message']
        s3_event = json.loads(sns_message)

        # Extract bucket name and object key
        bucket_name = s3_event['Records'][0]['s3']['bucket']['name']
        object_key = s3_event['Records'][0]['s3']['object']['key']
        object_key = object_key.replace('+', ' ')  # Handle URL-encoded keys

        print(f"Triggered by SNS for bucket: {bucket_name}, object: {object_key}")

        # List object versions to find the delete marker
        response = s3.list_object_versions(Bucket=bucket_name, Prefix=object_key)
        delete_markers = response.get('DeleteMarkers', [])

        for marker in delete_markers:
            if marker['Key'] == object_key and marker['IsLatest']:
                # Found the delete marker (IsLatest=True)
                delete_marker_version_id = marker['VersionId']
                print(f"Found delete marker for object {object_key}, version ID: {delete_marker_version_id}")

                # Remove the delete marker to restore the object
                s3.delete_object(Bucket=bucket_name, Key=object_key, VersionId=delete_marker_version_id)
                print(f"Delete marker removed for object {object_key}, original object restored.")
                return {
                    "statusCode": 200,
                    "body": f"Successfully restored object {object_key} by removing the delete marker."
                }

        # If no delete marker is found
        print(f"No delete marker found for object {object_key}")
        return {
            "statusCode": 404,
            "body": f"No delete marker found for object {object_key}, nothing to restore."
        }

    except ClientError as e:
        print(f"Error restoring object: {e}")
        return {
            "statusCode": 500,
            "body": f"Error restoring object: {str(e)}"
        }
    except Exception as e:
        print(f"Unexpected error: {e}")
        return {
            "statusCode": 500,
            "body": f"Unexpected error: {str(e)}"}