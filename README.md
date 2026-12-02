# Cloud Security Incident Response Runbook with Automated Alerting and Remediation

## Project Overview

This project demonstrates a cloud security incident response framework designed to detect suspicious AWS activities, generate security alerts, and perform automated remediation for selected security misconfigurations.

It combines AWS security monitoring services, AWS Lambda functions, Amazon EventBridge, and Amazon SNS with documented incident response procedures and remediation playbooks.

The project is intended as a practical cloud security and incident response reference.

## Objectives

- Monitor suspicious AWS API activities.
- Detect potentially dangerous S3 bucket configuration changes.
- Identify security group ingress rules that allow unrestricted public access.
- Generate security alerts through Amazon SNS.
- Automate selected S3 and security group remediation actions.
- Provide documented incident response procedures for manual intervention.

## AWS Services and Technologies

| Technology | Purpose |
|---|---|
| AWS CloudFormation | Infrastructure as Code |
| AWS CloudTrail | AWS API activity monitoring |
| Amazon EventBridge | Event detection and routing |
| AWS Lambda | Alert handling and remediation |
| Amazon SNS | Security alert notifications |
| Amazon S3 | Storage and bucket security |
| Amazon EC2 | Security group monitoring |
| Python | Automation logic |
| Git and GitHub | Version control and documentation |

## Project Architecture

1. AWS CloudTrail records account activity.
2. Amazon EventBridge evaluates selected API events.
3. Matching events trigger the relevant Lambda function.
4. The alert handler publishes security notifications through Amazon SNS.
5. The remediation functions are designed to address selected S3 bucket and security group misconfigurations.
6. Incident response runbooks and playbooks provide guidance for investigation and manual intervention.

## Key Features

### 1. Security Monitoring
- Monitoring of selected AWS API activities.
- Detection rules for suspicious S3 and EC2 security changes.
- CloudTrail-based event monitoring.

### 2. Automated Alerting
- AWS Lambda-based alert processing.
- Amazon SNS notification integration.
- Structured security event information.

### 3. S3 Security Remediation
- Enable S3 Block Public Access settings.
- Inspect bucket policies.
- Remove policy statements that grant public wildcard access.

### 4. Security Group Remediation
- Identify unrestricted IPv4 and IPv6 ingress rules.
- Remove rules that allow access from `0.0.0.0/0` or `::/0`.
- Preserve restricted ingress rules.

### 5. Incident Response Documentation
- Incident response procedures.
- S3 public access remediation playbook.
- Security group remediation playbook.
- Manual intervention guidance.

## Repository Structure

```text
Cloud-Security-Incident-Response-Runbook/
│
├── cloudformation/
│   └── security_monitoring_stack.yaml
│
├── documentation/
│   └── architecture.md
│
├── lambda/
│   ├── alert_handler.py
│   ├── s3_remediation.py
│   └── security_group_remediation.py
│
├── playbooks/
│   ├── s3_public_access_playbook.md
│   └── security_group_playbook.md
│
├── runbooks/
│   ├── incident_response_runbook.md
│   └── manual_intervention_guide.md
│
├── .gitignore
└── README.md
```

## Configuration

The remediation Lambda functions use environment variables to restrict their actions to designated lab resources.

| Environment Variable | Purpose |
|---|---|
| `SNS_TOPIC_ARN` | SNS topic used for security notifications |
| `TARGET_BUCKET_NAME` | Designated S3 bucket for remediation |
| `TARGET_SECURITY_GROUP_ID` | Designated security group for remediation |

Appropriate AWS IAM permissions and resource configuration are required before running the functions in AWS.

## Validation and Testing

The Python Lambda source files passed a local Python syntax compilation check using:

```bash
python -m py_compile lambda/alert_handler.py lambda/s3_remediation.py lambda/security_group_remediation.py
```

This confirms Python syntax validity only. It does not confirm successful AWS deployment or live service integration.

## Deployment Status

**Current status: Source code and documentation published on GitHub.**

The AWS infrastructure has not been deployed, and live AWS integration testing has not been performed.

The CloudFormation template and Lambda functions are provided as project implementation materials. Review and validate the template, IAM permissions, event configurations, and resource settings before deploying in an AWS account.

## Security Considerations

- Use a dedicated AWS test environment.
- Apply least-privilege IAM permissions.
- Restrict automated remediation to explicitly designated lab resources.
- Never commit AWS access keys, private keys, passwords, or other secrets.
- Review remediation actions before enabling them in a production environment.

## Author

**Pranay C. Rane**

## License

This project is available for educational and learning purposes.
