import json
import logging
import os
import urllib3

logger = logging.getLogger()
logger.setLevel(logging.INFO)

http = urllib3.PoolManager()  # Create a PoolManager instance (for connection pooling)


def lambda_handler(event, context):
    try:
        url = os.environ.get("URL")  # Get the URL from the environment variables

        if not url:
            raise ValueError("URL not provided in the event")

        logger.info(f"Fetching URL: {url}")

        response = http.request(
            "GET", url, redirect=False
        )  # Make the GET request and ignore redirects from HTTP to HTTPS. ONLY USE FOR THIS DEMO!

        logger.info(f"Reponse => {response}")

        return {
            "statusCode": 200,
            "body": json.dumps(
                {
                    "status_code": response.status,  # Access status code through .status
                    "content": response.data.decode(
                        "utf-8"
                    ),  # Decode content from bytes to string
                }
            ),
        }

    except urllib3.exceptions.HTTPError as e:
        logger.error(f"HTTP error fetching URL: {e}")
        return {
            "statusCode": 500,  # Use 500 for server errors
            "body": json.dumps({"error": str(e)}),
        }

    except ValueError as e:  # Catch the missing URL error
        logger.error(str(e))
        return {"statusCode": 400, "body": json.dumps({"error": str(e)})}
    except Exception as e:
        logger.error(f"An unexpected error occurred: {e}")
        return {
            "statusCode": 500,
            "body": json.dumps({"error": "An unexpected error occurred"}),
        }
