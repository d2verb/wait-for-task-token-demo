import json


def lambda_handler(event, context):
    token = event.get("token")

    if not token:
        raise Exception("Missing 'token' in event object")

    return {
        "token": token,
        "message": "Choose a number and call the api to send it to us",
    }
