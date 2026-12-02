# Manual Cloud Security Incident Intervention Guide

## 1. Purpose

This guide provides manual intervention procedures for AWS security incidents when automated detection or remediation mechanisms fail, produce unexpected results, or require human approval.

The primary scenarios covered are:

- Publicly exposed Amazon S3 buckets.
- Overly permissive EC2 security groups.
- AWS Lambda execution failures.
- Security alert delivery failures.

## 2. General Manual Response Procedure

When automated incident response fails:

1. Acknowledge the security alert.
2. Identify the affected AWS account and resource.
3. Record the incident timestamp.
4. Review CloudTrail logs and available monitoring information.
5. Assess the potential security impact.
6. Apply the appropriate containment procedure.
7. Preserve investigation evidence.
8. Validate the remediation.
9. Document the outcome.

## 3. Scenario 1: Public S3 Bucket Exposure

### Step 1: Identify the Affected Bucket

1. Sign in to the AWS Management Console.
2. Open Amazon S3.
3. Locate the affected bucket.
4. Record its name and AWS region.
5. Review its permissions and access configuration.

### Step 2: Enable Block Public Access

1. Open the affected bucket.
2. Navigate to the Permissions tab.
3. Locate Block public access (bucket settings).
4. Select Edit.
5. Enable all four Block Public Access settings.
6. Save the changes.

### Step 3: Review Bucket Policy

1. Navigate to Bucket policy.
2. Identify unnecessary public access permissions.
3. Remove unauthorized policy statements.
4. Save the updated policy.
5. Verify that legitimate application access remains functional.

### Step 4: Investigate the Incident

1. Open AWS CloudTrail.
2. Search for PutBucketPolicy events.
3. Review PutPublicAccessBlock events.
4. Identify the IAM identity responsible.
5. Determine when the configuration changed.
6. Investigate evidence of possible unauthorized access.

### Step 5: Validate Security

Confirm that:

- Public access is blocked.
- Unauthorized bucket policies are removed.
- Authorized application access works.
- Relevant logs are preserved.

## 4. Scenario 2: Overly Permissive Security Group

### Step 1: Identify the Security Group

1. Open the AWS Management Console.
2. Navigate to EC2.
3. Select Security Groups.
4. Locate the affected security group.
5. Review its inbound and outbound rules.

### Step 2: Restrict Inbound Access

1. Open the affected security group.
2. Select Edit inbound rules.
3. Identify unnecessary unrestricted rules.
4. Remove unauthorized rules.
5. Restrict administrative access to approved IP addresses.
6. Save the updated configuration.

### Step 3: Investigate the Configuration Change

1. Open AWS CloudTrail.
2. Search for AuthorizeSecurityGroupIngress events.
3. Search for ModifySecurityGroupRules events when applicable.
4. Identify the responsible IAM identity.
5. Review the change timestamp.
6. Determine whether unauthorized access occurred.

### Step 4: Validate Security

Confirm that:

- Unnecessary unrestricted inbound rules are removed.
- Required application ports remain available.
- Administrative access is restricted.
- Application connectivity is working correctly.

## 5. Scenario 3: AWS Lambda Remediation Failure

If a Lambda function fails to execute successfully:

1. Open the AWS Lambda console.
2. Select the failed function.
3. Navigate to the Monitor tab.
4. Open CloudWatch Logs.
5. Identify the error message.
6. Check the Lambda execution role permissions.
7. Verify environment variables and event input.
8. Correct the identified issue.
9. Re-test the function in a controlled environment.
10. Perform manual remediation if the incident remains unresolved.

## 6. Scenario 4: SNS Alert Delivery Failure

If security notifications are not delivered:

1. Open the Amazon SNS console.
2. Select the security notification topic.
3. Review its subscriptions.
4. Verify that the subscription is confirmed.
5. Check the topic access policy.
6. Review the publishing Lambda function logs.
7. Verify that the Lambda execution role has permission to publish to the topic.
8. Send a controlled test notification.
9. Confirm successful delivery.

## 7. Escalation Procedure

Escalate incidents when:

- Sensitive information may have been exposed.
- Unauthorized access is confirmed.
- Automated remediation repeatedly fails.
- IAM credentials may be compromised.
- The incident affects critical cloud resources.

Notify the appropriate security and cloud infrastructure teams.

## 8. Evidence Preservation

Preserve the following information:

- CloudTrail event records.
- CloudWatch logs.
- Lambda execution logs.
- Affected resource configurations.
- IAM identity details.
- Incident timestamps.
- Remediation activity records.

Do not delete relevant logs or investigation evidence during incident response.

## 9. Recovery Verification Checklist

- [ ] Unauthorized public access removed.
- [ ] S3 Block Public Access enabled.
- [ ] Security group rules reviewed.
- [ ] IAM permissions reviewed.
- [ ] Lambda execution verified.
- [ ] SNS notifications verified.
- [ ] CloudTrail monitoring reviewed.
- [ ] Application functionality confirmed.
- [ ] Incident documented.

## 10. Conclusion

Manual intervention provides an essential backup when automated security controls fail or when an incident requires human investigation and approval.

Following these procedures helps security teams contain incidents, preserve evidence, restore secure operations, and reduce the risk of future cloud security breaches.