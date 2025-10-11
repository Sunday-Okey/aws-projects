import json

def lambda_handler(event, context):
    # Check if couponCode exists and apply a 10% discount
    if "couponCode" in event:
        if event["couponCode"] == "DISCOUNT10":
            event["price"] = round(event["price"] * 0.9, 2)  # Apply 10% discount
        elif event["couponCode"] == "DISCOUNT20":
            event["price"] = round(event["price"] * 0.8, 2)  # Apply 20% discount
        elif event["couponCode"] == "DISCOUNT30":
            event["price"] = round(event["price"] * 0.7, 2)  # Apply 30% discount
        else:
            event["update"] = "No matching coupon code"
    return event
