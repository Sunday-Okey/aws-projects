#!/bin/bash

# This inserts multiple items into your DynamoDB table by importing a local CSV file
# called orders.csv which needs to be located in the same directory as this script.
# It requires that your AWS CLI default profile credentials are configured.


# Set your table name here
TABLE_NAME="CustomerOrders"

# Path to the CSV file
CSV_FILE="orders.csv"

# Read the CSV file line by line
while IFS=',' read -r orderId customerName orderDate orderTotal items; do
    # Check if line is a header or empty
    if [[ "$orderId" == "OrderId" || -z "$orderId" ]]; then
        continue
    fi

    # Convert items list to a string set JSON format
    items_array=(${items//,/ })
    items_json=$(printf "%s", "${items_array[@]}")
    items_json="[${items_json%,}]"

    # Use AWS CLI to put an item into the DynamoDB table
    aws dynamodb put-item \
        --table-name "$TABLE_NAME" \
        --item '{
            "OrderId": {"N": "'"$orderId"'"},
            "CustomerName": {"S": "'"$customerName"'"},
            "OrderDate": {"S": "'"$orderDate"'"},
            "OrderTotal": {"N": "'"$orderTotal"'"},
            "Items": {"SS": '"$items_json"'}
        }' \

    # Check the exit status of the AWS CLI command
    if [ $? -eq 0 ]; then
        echo "Order placed successfully for Order ID: $orderId"
    else
        echo "Failed to place order for Order ID: $orderId"
    fi

done < "$CSV_FILE"
