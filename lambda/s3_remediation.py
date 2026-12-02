
import json
import os
import boto3
from botocore.exceptions import ClientError


s3 = boto3.client("s3")


def is_public_statement(statement):
    """Check whether a bucket policy statement uses a wildcard principal."""

    principal = statement.get("Principal")

    if principal == "*":
        return True

    if isinstance(principal, dict):
        aws_principal = principal.get("AWS")

        if aws_principal == "*":
            return True

        if isinstance(aws_principal, list) and "*" in aws_principal:
            return True

    return False


def remediate_s3_bucket(bucket_name):
    """Enable S3 public access protection and remove public policy statements."""

    target_bucket = os.environ.get("TARGET_BUCKET_NAME")

    if not target_bucket:
        raise ValueError("TARGET_BUCKET_NAME environment variable is missing")

    if bucket_name != target_bucket:
        raise ValueError("Bucket is not the designated remediation target")

    # Enable all four S3 Block Public Access settings.
    s3.put_public_access_block(
        Bucket=bucket_name,
        PublicAccessBlockConfiguration={
            "BlockPublicAcls": True,
            "IgnorePublicAcls": True,
            "BlockPublicPolicy": True,
            "RestrictPublicBuckets": True
        }
    )

    print(f"Public access protection enabled for {bucket_name}")

    # Retrieve and inspect the bucket policy.
    try:
        response = s3.get_bucket_policy(Bucket=bucket_name)
        policy = json.loads(response["Policy"])

        original_statements = policy.get("Statement", [])

        if isinstance(original_statements, dict):
            original_statements = [original_statements]

        safe_statements = [
            statement
            for statement in original_statements
            if not is_public_statement(statement)
        ]

        removed_count = len(original_statements) - len(safe_statements)

        if removed_count:
            if safe_statements:
                policy["Statement"] = safe_statements

                s3.put_bucket_policy(
                    Bucket=bucket_name,
                    Policy=json.dumps(policy)
                )
            else:
                s3.delete_bucket_policy(Bucket=bucket_name)

            print(f"Removed {removed_count} public policy statement(s)")
        else:
            print("No wildcard public policy statements found")

    except ClientError as error:
        error_code = error.response.get("Error", {}).get("Code")

        if error_code in ("NoSuchBucketPolicy", "NoSuchPolicy"):
            print("Bucket has no existing policy")
        else:
            raise

    return {
        "status": "success",
        "bucket": bucket_name,
        "public_access_block": "enabled"
    }


def lambda_handler(event, context):

    detail = event.get("detail", {})
    request_parameters = detail.get("requestParameters", {})

    bucket_name = request_parameters.get("bucketName")

    if not bucket_name:
        print("No bucket name found in the event")
        return {
            "status": "skipped",
            "message": "Bucket name not found"
        }

    result = remediate_s3_bucket(bucket_name)

    return result
