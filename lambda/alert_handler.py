
import json
import os
import boto3


sns = boto3.client("sns")


def lambda_handler(event, context):

    topic_arn = os.environ.get("SNS_TOPIC_ARN")

    if not topic_arn:
        raise ValueError("SNS_TOPIC_ARN environment variable is missing")

    detail = event.get("detail", {})

    alert = {
        "incident_type": "Suspicious AWS API Activity",
        "event_source": detail.get("eventSource", "Unknown"),
        "event_name": detail.get("eventName", "Unknown"),
        "user_identity": detail.get("userIdentity", {}),
        "event_time": detail.get("eventTime", "Unknown"),
        "region": event.get("region", "Unknown"),
        "account": event.get("account", "Unknown"),
        "resources": event.get("resources", [])
    }

    message = json.dumps(alert, indent=2, default=str)

    response = sns.publish(
        TopicArn=topic_arn,
        Subject="AWS Security Incident Alert",
        Message=message
    )

    print("Security alert published successfully")
    print("SNS Message ID:", response.get("MessageId"))

    return {
        "statusCode": 200,
        "body": json.dumps({
            "message": "Security alert published",
            "message_id": response.get("MessageId")
        })
    }
