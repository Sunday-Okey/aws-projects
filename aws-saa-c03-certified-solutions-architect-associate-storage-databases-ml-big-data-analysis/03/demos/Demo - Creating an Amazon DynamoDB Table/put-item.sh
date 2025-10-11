#!/bin/bash

# This inserts a single item into your DynamoDB table.
# It requires that your AWS CLI default profile credentials are configured.

# Set your table name here
TABLE_NAME="CustomerOrders"

# Example customer order data - modify these variables as needed
ORDER_ID="fc03c8ca-a5fe-4825-9e7a-0d5bd853bb7b"
CUSTOMER_NAME="John Doe"
ORDER_DATE="2023-10-18"
ORDER_TOTAL="199.99"

# Define the items in a set
ITEMS=("PS5" "XBOX" "Controller")

# Convert the array to a format suitable for the AWS CLI (JSON string set)
ITEMS_JSON=$(printf '"%s",' "${ITEMS[@]}")
ITEMS_JSON="[${ITEMS_JSON%,}]"

# Use AWS CLI to put an item into the DynamoDB table
aws dynamodb put-item \
    --table-name "$TABLE_NAME" \
    --item '{
        "OrderId": {"S": "'"$ORDER_ID"'"},
        "CustomerName": {"S": "'"$CUSTOMER_NAME"'"},
        "OrderDate": {"S": "'"$ORDER_DATE"'"},
        "OrderTotal": {"N": "'"$ORDER_TOTAL"'"},
        "Items": {"SS": '"$ITEMS_JSON"'}
    }' \
    --return-consumed-capacity TOTAL

# Check the exit status of the AWS CLI command
if [ $? -eq 0 ]; then
    echo "Order placed successfully for Order ID: $ORDER_ID"
else
    echo "Failed to place order for Order ID: $ORDER_ID"
fi
