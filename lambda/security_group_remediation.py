
import os
import boto3


ec2 = boto3.client("ec2")


def remediate_security_group(group_id):
    """Remove unrestricted IPv4 and IPv6 inbound rules."""

    target_group_id = os.environ.get("TARGET_SECURITY_GROUP_ID")

    if not target_group_id:
        raise ValueError(
            "TARGET_SECURITY_GROUP_ID environment variable is missing"
        )

    if group_id != target_group_id:
        raise ValueError(
            "Security group is not the designated remediation target"
        )

    response = ec2.describe_security_groups(
        GroupIds=[group_id]
    )

    security_groups = response.get("SecurityGroups", [])

    if not security_groups:
        raise ValueError("Security group not found")

    security_group = security_groups[0]
    revoke_permissions = []

    for permission in security_group.get("IpPermissions", []):

        public_ipv4 = [
            ip_range
            for ip_range in permission.get("IpRanges", [])
            if ip_range.get("CidrIp") == "0.0.0.0/0"
        ]

        public_ipv6 = [
            ip_range
            for ip_range in permission.get("Ipv6Ranges", [])
            if ip_range.get("CidrIpv6") == "::/0"
        ]

        if public_ipv4 or public_ipv6:
            revoke_permission = {
                "IpProtocol": permission["IpProtocol"]
            }

            if "FromPort" in permission:
                revoke_permission["FromPort"] = permission["FromPort"]

            if "ToPort" in permission:
                revoke_permission["ToPort"] = permission["ToPort"]

            if public_ipv4:
                revoke_permission["IpRanges"] = public_ipv4

            if public_ipv6:
                revoke_permission["Ipv6Ranges"] = public_ipv6

            revoke_permissions.append(revoke_permission)

    if revoke_permissions:
        ec2.revoke_security_group_ingress(
            GroupId=group_id,
            IpPermissions=revoke_permissions
        )

        print(
            f"Removed {len(revoke_permissions)} unrestricted "
            f"ingress permission(s) from {group_id}"
        )
    else:
        print("No unrestricted IPv4 or IPv6 ingress rules found")

    return {
        "status": "success",
        "security_group_id": group_id,
        "removed_permissions": len(revoke_permissions)
    }


def lambda_handler(event, context):

    detail = event.get("detail", {})
    request_parameters = detail.get("requestParameters", {})

    group_id = request_parameters.get("groupId")

    if not group_id:
        print("No security group ID found in the event")
        return {
            "status": "skipped",
            "message": "Security group ID not found"
        }

    return remediate_security_group(group_id)
