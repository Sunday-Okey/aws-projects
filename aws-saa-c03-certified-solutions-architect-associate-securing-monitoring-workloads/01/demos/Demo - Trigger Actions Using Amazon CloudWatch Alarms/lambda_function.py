import logging
"""
Logger Setup:
A logger is created using logging.getLogger().
The logging level is set to INFO so that informational messages (like the logged event) will be recorded.

Logging the Event:
The event object (which contains the data triggering the Lambda function) is logged using logger.info().

Context Parameter:
The context parameter is included in the Lambda handler to meet AWS Lambda's standard function signature, though it isn't used in this example.

Return:
The Lambda function returns a response object with an HTTP status code of 200 and a simple message indicating the event was logged successfully.
"""


def lambda_handler(event, context):
    # Create a logger
    logger = logging.getLogger()
    # Set the log level
    logger.setLevel(logging.INFO)
    
    # Log the received event
    logger.info("Event: %s", event)
    logger.warning("This is a WARNING message.")
    logger.critical("This is a CRITICAL message.")
    
    # Return a response
    return {
        'statusCode': 200,
        'body': 'Event logged successfully!'
    }
