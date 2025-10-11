import boto3
from botocore.exceptions import ClientError
import http.client
import json
import os
import logging

# Creating logger
logger = logging.getLogger(__name__)

# Setting the threshold of logger to INFO
logger.setLevel(logging.INFO)

def lambda_handler(event, context):
    logger.info(f"Event => {event}")

    try:
        # Get a random quote from the internet
        conn = http.client.HTTPSConnection("zenquotes.io")
        conn.request("GET", "/api/random")
        response = conn.getresponse()

        if response.status == 200:
            data = json.loads(response.read().decode())
            quote = data[0]["q"]
            author = data[0]["a"]

            # Return the quote in the response
            return {"quote": quote, "author": author}
        else:
            # Handle any potential errors
            return {"body": f"Failed to fetch a quote. Error code: {response.status}"}

    except:
        return("An exception occurred")