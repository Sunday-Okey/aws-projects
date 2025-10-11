import boto3
import logging

# Initialize AWS client
ec2_client = boto3.client('ec2')

# Set up the logger
logger = logging.getLogger()
logger.setLevel(logging.INFO)  # Set the logging level to INFO


def lambda_handler(event, context):
    try:
        # Extract instance ID from the event
        detail = event.get("detail", {})
        instance_id = detail.get("instance-id")
        
        if not instance_id:
            raise ValueError("No instance-id found in the event.")
        
        logger.info(f"Instance ID extracted: {instance_id}")
        
        # Check the instance state to ensure it's stopped
        describe_response = ec2_client.describe_instances(InstanceIds=[instance_id])
        instance_state = describe_response['Reservations'][0]['Instances'][0]['State']['Name']
        
        logger.info(f"Current instance state: {instance_state}")
        
        if instance_state == 'stopped':
            # Restart the instance
            logger.info(f"Starting instance {instance_id}...")
            start_response = ec2_client.start_instances(InstanceIds=[instance_id])
            logger.info(f"Start response: {start_response}")
        else:
            logger.info(f"Instance {instance_id} is not in 'stopped' state. No action taken.")
            
    except Exception as e:
        logger.info(f"An error occurred: {str(e)}")
        raise e
