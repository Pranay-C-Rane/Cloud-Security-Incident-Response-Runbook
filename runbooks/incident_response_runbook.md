# Cloud Security Incident Response Runbook

## 1. Overview

This runbook defines the procedures for identifying, analyzing, containing, eradicating, and recovering from cloud security incidents in a simulated AWS environment.

The primary incident scenario is an **Amazon S3 bucket accidentally exposed to public access**, potentially resulting in unauthorized access to sensitive information.

## 2. Incident Scenario

An AWS S3 bucket containing confidential organizational files becomes publicly accessible due to an incorrect bucket access configuration.

An attacker may exploit this misconfiguration to access or download sensitive data.

### Potential Impact

- Unauthorized access to stored information.
- Confidentiality and data privacy violations.
- Data theft or leakage.
- Regulatory and compliance risks.
- Reputational damage.

## 3. Incident Response Objectives

- Detect suspicious AWS API activity.
- Identify the affected AWS resources.
- Prevent unauthorized access.
- Remove the security misconfiguration.
- Restore secure cloud operations.
- Preserve evidence for investigation.

## 4. Incident Response Lifecycle

The response process follows the NIST incident response lifecycle.

### Phase 1: Detection

**Objective:** Identify suspicious activities and potential security incidents.

Detection sources:

- AWS CloudTrail API activity.
- Amazon CloudWatch monitoring.
- AWS security-related events.
- Lambda-generated security alerts.
- Amazon SNS notifications.

Suspicious activities include:

- Public access being enabled on an S3 bucket.
- Unauthorized bucket policy modifications.
- Unexpected changes to bucket access controls.
- Unusual security group configuration changes.

**Actions:**

1. Monitor AWS API activity.
2. Identify suspicious API calls.
3. Generate a security alert using AWS Lambda.
4. Send notifications through Amazon SNS.
5. Record the incident timestamp and affected resource.

### Phase 2: Analysis

**Objective:** Understand the incident and determine its severity.

**Actions:**

1. Identify the affected S3 bucket.
2. Review relevant CloudTrail events.
3. Identify the IAM user or role responsible for the change.
4. Determine when the bucket became publicly accessible.
5. Examine bucket policies and access configurations.
6. Assess whether unauthorized access may have occurred.
7. Classify the incident severity.

**Severity Classification:**

| Severity | Description |
|---|---|
| Critical | Confirmed unauthorized access or data exposure |
| High | Public access detected on a sensitive bucket |
| Medium | Suspicious configuration change without confirmed exposure |
| Low | Unusual activity with no confirmed security impact |

### Phase 3: Containment

**Objective:** Immediately prevent further unauthorized access.

**Automated Actions:**

1. Trigger the S3 remediation Lambda function.
2. Enable S3 Block Public Access settings.
3. Remove identified public bucket policies when authorized.
4. Generate a remediation notification.
5. Record the remediation result.

**Manual Actions:**

1. Restrict access to the affected bucket.
2. Review bucket policies and access permissions.
3. Disable unauthorized access paths.
4. Preserve relevant CloudTrail logs.
5. Escalate confirmed data exposure to the security team.

### Phase 4: Eradication

**Objective:** Remove the root cause of the incident.

**Actions:**

1. Identify the configuration responsible for public exposure.
2. Remove unnecessary public permissions.
3. Review IAM users, roles, and attached policies.
4. Revoke compromised credentials when necessary.
5. Remove unauthorized access configurations.
6. Validate the corrected security settings.
7. Document the root cause.

### Phase 5: Recovery

**Objective:** Restore secure cloud operations.

**Actions:**

1. Verify S3 Block Public Access configuration.
2. Confirm that only authorized identities can access the bucket.
3. Restore legitimate application access.
4. Review application functionality.
5. Monitor CloudTrail events for further suspicious activity.
6. Verify that automated alerts are working.
7. Close the incident after validation.

## 5. Automated Security Response

The project implements the following automated security controls:

| Security Control | AWS Service |
|---|---|
| API activity monitoring | AWS CloudTrail |
| Event monitoring | Amazon EventBridge |
| Security alert processing | AWS Lambda |
| Alert notifications | Amazon SNS |
| Public S3 access remediation | AWS Lambda |
| Security group remediation | AWS Lambda |

## 6. Incident Documentation

Every security incident should record:

- Incident identification number.
- Detection timestamp.
- Affected AWS resource.
- Suspicious API activity.
- IAM identity involved.
- Incident severity.
- Containment actions.
- Eradication actions.
- Recovery status.
- Final investigation findings.

## 7. Post-Incident Review

After resolving an incident:

1. Identify the root cause.
2. Evaluate the effectiveness of automated responses.
3. Review security monitoring coverage.
4. Identify gaps in IAM permissions.
5. Update security policies.
6. Improve alerting and remediation procedures.
7. Document lessons learned.

## 8. Conclusion

This incident response runbook establishes a structured approach to handling cloud security incidents in an AWS environment.

By combining AWS CloudTrail, EventBridge, Lambda, SNS, and automated remediation, organizations can detect suspicious activity, reduce response time, and maintain secure cloud infrastructure.