# AWS Cloud Security Incident Response Architecture

## 1. Overview

This project implements an automated cloud security monitoring and incident response architecture using AWS services.

The architecture detects suspicious API activity, generates security alerts, and triggers automated remediation procedures for common cloud security misconfigurations.

## 2. AWS Services Used

| AWS Service | Purpose |
|---|---|
| Amazon S3 | Simulated vulnerable storage resource |
| AWS CloudTrail | Records AWS API activity |
| Amazon EventBridge | Detects suspicious API events |
| AWS Lambda | Processes alerts and performs remediation |
| Amazon SNS | Delivers security notifications |
| AWS CloudFormation | Provisions infrastructure as code |
| Amazon EC2 Security Groups | Simulated network security resource |

## 3. Architecture Workflow

### Step 1: Monitoring

AWS CloudTrail records API activities performed within the AWS environment.

### Step 2: Event Detection

Amazon EventBridge monitors CloudTrail events and identifies suspicious API operations.

### Step 3: Alert Processing

When a suspicious event matches an EventBridge rule, the alert handler Lambda function is invoked.

### Step 4: Notification

The Lambda function publishes an incident notification to an Amazon SNS topic.

### Step 5: Automated Remediation

Dedicated Lambda functions handle two security scenarios:

- S3 remediation: Enables Block Public Access and removes unauthorized public bucket policies.
- Security group remediation: Identifies and removes unauthorized unrestricted inbound rules.

### Step 6: Verification

The remediation functions verify the updated resource configurations and record their results.

## 4. Architecture Flow

```text
          AWS CLOUD ENVIRONMENT
                   |
                   v
             AWS CloudTrail
                   |
                   v
            Amazon EventBridge
                   |
          +--------+---------+
          |                  |
          v                  v
    Alert Handler       Security Events
       Lambda                 |
          |                   |
          v             +-----+------+
       Amazon SNS       |            |
          |             v            v
          v        S3 Remediation  Security Group
    Security Alert     Lambda      Remediation
                                    Lambda
          |             |            |
          v             v            v
     Security Team   Amazon S3    EC2 Security
                                  Groups
```

## 5. Infrastructure Provisioning

AWS CloudFormation provisions the monitoring infrastructure, including:

- Simulated vulnerable S3 bucket.
- Amazon SNS notification topic.
- Lambda alert handler.
- IAM execution permissions.
- EventBridge monitoring rules.

Additional remediation functions will be deployed and configured to respond to their respective security events.

## 6. Security Considerations

- Apply least-privilege IAM policies.
- Enable S3 Block Public Access after testing the simulated incident.
- Avoid storing sensitive information in the lab environment.
- Preserve CloudTrail and Lambda logs.
- Validate all automated remediation actions.
- Restrict remediation permissions to designated lab resources.
- Avoid modifying production infrastructure.

## 7. Conclusion

The proposed architecture combines AWS monitoring, event-driven automation, and security notifications to create a practical incident response environment.

It demonstrates how cloud security teams can use infrastructure as code and serverless automation to improve incident detection and remediation.