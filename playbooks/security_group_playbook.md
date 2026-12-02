# Automated Playbook 2: EC2 Security Group Remediation

## 1. Objective

This playbook defines an automated security response mechanism for identifying and restricting overly permissive EC2 security group inbound rules.

The objective is to reduce unauthorized network access and protect AWS cloud infrastructure.

## 2. Incident Trigger

The playbook is triggered when suspicious security group configuration changes are detected.

Relevant AWS CloudTrail API events include:

- AuthorizeSecurityGroupIngress
- ModifySecurityGroupRules
- UpdateSecurityGroupRuleDescriptionsIngress

## 3. Detection Process

1. AWS CloudTrail records security group API activity.
2. Amazon EventBridge monitors relevant API events.
3. EventBridge invokes the security group remediation Lambda function.
4. Lambda identifies the affected security group.
5. Lambda examines its inbound rules.
6. Rules allowing unrestricted access from 0.0.0.0/0 or ::/0 are evaluated.

## 4. Automated Remediation

The Lambda function performs the following actions:

1. Identify the affected security group.
2. Retrieve its inbound permission rules.
3. Identify unrestricted inbound access rules.
4. Evaluate the affected ports and protocols.
5. Remove unauthorized unrestricted inbound rules.
6. Preserve explicitly approved application access rules.
7. Verify the updated security group configuration.
8. Send a remediation notification through Amazon SNS.

## 5. Security Controls

The remediation process uses:

- AWS CloudTrail.
- Amazon EventBridge.
- AWS Lambda.
- EC2 Security Group APIs.
- IAM least-privilege permissions.
- Amazon SNS notifications.

## 6. Expected Outcome

After successful remediation:

- Unauthorized unrestricted inbound rules are removed.
- Required application connectivity is reviewed.
- Security group configurations are verified.
- Remediation activity is recorded.
- Security notifications are generated.

## 7. Failure Handling

If automated remediation fails:

1. Review Lambda execution logs.
2. Identify permission or API errors.
3. Notify the security team.
4. Preserve relevant CloudTrail records.
5. Review the affected security group manually.
6. Apply the necessary network restrictions.
7. Validate application connectivity.

## 8. Validation

The playbook is considered successful when:

- Unauthorized unrestricted inbound rules are removed.
- Required application ports remain accessible.
- Security group configuration is verified.
- Remediation results are recorded.

## 9. Conclusion

This automated playbook helps reduce network exposure by identifying and removing unauthorized unrestricted inbound security group rules.

It improves cloud security posture and reduces the need for repetitive manual intervention.