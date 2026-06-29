from fastmcp import FastMCP
from typing import Any, Dict
from ...clients import get_client
from ...config import settings
from ...errors import handle_aws_error

def register(mcp: FastMCP) -> None:

    @mcp.tool(
        name="list_ec2_instances",
        description="List EC2 instances in the configured AWS account."
    )
    def list_ec2_instances(
        region: str | None = None,
        state: str | None = None,
    ) -> Dict[str, Any]:

        try:
            region = region or settings.aws_region

            ec2 = get_client(
                "ec2",
                region
            )

            filters = []

            if state:
                filters.append(
                    {
                        "Name": "instance-state-name",
                        "Values": [state]
                    }
                )

            response = ec2.describe_instances(
                Filters=filters
            )

            instances = []

            for reservation in response["Reservations"]:

                for instance in reservation["Instances"]:

                    name = None

                    for tag in instance.get("Tags", []):

                        if tag["Key"] == "Name":
                            name = tag["Value"]
                            break

                    instances.append(
                        {
                            "instance_id": instance["InstanceId"],
                            "name": name,
                            "state": instance["State"]["Name"],
                            "instance_type": instance["InstanceType"],
                            "private_ip": instance.get("PrivateIpAddress"),
                            "public_ip": instance.get("PublicIpAddress"),
                            "launch_time": instance["LaunchTime"].isoformat(),
                            "availability_zone": instance["Placement"]["AvailabilityZone"]
                        }
                    )

            return {
                "success": True,
                "region": region,
                "count": len(instances),
                "instances": instances
            }

        except Exception as e:
            return handle_aws_error(e)