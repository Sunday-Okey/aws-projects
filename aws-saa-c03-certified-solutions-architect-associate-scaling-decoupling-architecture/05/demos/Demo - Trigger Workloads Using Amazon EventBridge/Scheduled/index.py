import boto3
import os
import logging
from datetime import datetime, timezone, timedelta

# Initialize AWS clients
acm_client = boto3.client('acm')
sns_client = boto3.client('sns')

# Get the SNS Topic ARN from environment variables
SNS_TOPIC_ARN = os.getenv("SNS_TOPIC_ARN")

# Set up the logger
logger = logging.getLogger()
logger.setLevel(logging.INFO)  # Set the logging level to INFO

def lambda_handler(event, context):
    try:
        # Ensure the SNS topic ARN is provided
        if not SNS_TOPIC_ARN:
            raise ValueError("SNS_TOPIC_ARN environment variable is not set.")
        
        # Get the current time in UTC
        now = datetime.now(timezone.utc)
        
        # Time limit: current time + 30 days
        limit_date = now + timedelta(days=30)
        
        logger.info(f"Current date: {now}")
        logger.info(f"Checking for certificates expiring before: {limit_date}")
        
        # Fetch all certificates in the same Region
        paginator = acm_client.get_paginator('list_certificates')
        expiring_certs = []
        
        for page in paginator.paginate(CertificateStatuses=['ISSUED']):
            for cert_summary in page['CertificateSummaryList']:
                cert_arn = cert_summary['CertificateArn']
                
                # Log the cert ARN
                logger.info(f"Processing certificate: {cert_arn}")
                
                # Describe certificate to get details
                cert_details = acm_client.describe_certificate(CertificateArn=cert_arn)
                cert_info = cert_details['Certificate']
                
                # Check only imported certificates
                if cert_info.get('Type') == 'IMPORTED':
                    # Extract the expiration date
                    expiry_date = cert_info.get('NotAfter')
                    
                    if expiry_date and expiry_date < limit_date:
                        expiring_certs.append({
                            "CertificateArn": cert_arn,
                            "DomainName": cert_info.get('DomainName'),
                            "ExpirationDate": expiry_date
                        })
        
        # If there are expiring certificates, send an SNS alert
        if expiring_certs:
            message = "The following private ACM certificates are expiring within 30 days:"
            
            for cert in expiring_certs:
                message += (
                    f"\nDomain: {cert['DomainName']}"
                    f"\nCertificate ARN: {cert['CertificateArn']}"
                    f"\nExpiration Date: {cert['ExpirationDate']}\n"
                )
            
            # Publish to SNS
            response = sns_client.publish(
                TopicArn=SNS_TOPIC_ARN,
                Subject=f"Expiring ACM Certificates Alert",
                Message=message
            )
            logger.info(f"Alert sent to SNS. Message ID: {response['MessageId']}")
        else:
            logger.info("No private certificates are expiring within 30 days.")
        
    except Exception as e:
        logger.error(f"An error occurred: {str(e)}")
        raise e
