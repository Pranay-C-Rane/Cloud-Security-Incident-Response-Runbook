# Automated Playbook 1: S3 Public Access Remediation

## 1. Objective

This playbook defines an automated response mechanism for detecting and remediating publicly accessible Amazon S3 buckets.

The objective is to prevent unauthorized access to S3 resources by applying secure bucket configurations.

## 2. Incident Trigger

The playbook is triggered when suspicious AWS API activity indicates that an S3 bucket's public access configuration or bucket policy has been modified.

Relevant CloudTrail API events include:

- PutBucketPolicy
- PutBucketAcl
- PutPublicAccessBlock

## 3. Detection Process

1. AWS CloudTrail records S3 API activity.
2. Amazon EventBridge monitors relevant API events.
3. EventBridge invokes the S3 remediation Lambda function.
4. Lambda extracts the affected bucket name.
5. Lambda checks the bucket's public access configuration.

## 4. Automated Remediation

The Lambda function performs the following actions:

1. Identify the affected S3 bucket.
2. Enable all four S3 Block Public Access settings.
3. Retrieve the current bucket policy.
4. Identify public access policy statements.
5. Remove unauthorized public policy statements when applicable.
6. Verify the updated configuration.
7. Publish a remediation notification through Amazon SNS.

## 5. Security Controls

The automated remediation process uses:

- S3 Block Public Access.
- Bucket policy inspection.
- AWS IAM least-privilege permissions.
- CloudTrail activity monitoring.
- Amazon SNS notifications.

## 6. Expected Outcome

After successful remediation:

- Public access is blocked.
- Unauthorized public bucket policies are removed where applicable.
- Authorized application access is reviewed.
- Security notifications are generated.
- Remediation activity is recorded.

## 7. Failure Handling

If remediation fails:

1. Record the Lambda error.
2. Send an incident notification if possible.
3. Preserve the relevant CloudTrail events.
4. Escalate the incident to the security team.
5. Follow the manual S3 intervention guide.

## 8. Validation

The playbook is considered successful when:

- S3 Block Public Access settings are enabled.
- Unauthorized public policy statements are removed.
- The final bucket configuration is verified.
- The remediation result is recorded.

## 9. Conclusion

This automated playbook reduces the time required to respond to public S3 bucket exposure and helps maintain secure cloud storage configurations.