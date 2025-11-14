import json

import boto3

sf = boto3.client("stepfunctions")


def lambda_handler(event, context):
    qs = event.get("queryStringParameters", {})
    token = qs.get("token")
    answer = qs.get("answer", -1)

    if not token:
        return {
            "statusCode": 400,
            "headers": {"Content-Type": "text/plain"},
            "body": "Missing 'token' query parameter",
        }

    sf.send_task_success(
        taskToken=token,
        output=json.dumps(
            {
                "result": "ok",
                "answer": int(answer),
                "message": "Callback from API Gateway",
            }
        ),
    )

    return {"statusCode": 200, "headers": {"Content-Type": "text/plain"}, "body": "OK"}
