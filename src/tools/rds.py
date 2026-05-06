from .registry import ToolDefinition, build_hcloud_command

TOOLS: list[ToolDefinition] = [
    ToolDefinition(
        name="hcloud_list_rds_instances",
        description="List RDS database instances",
        params={
            "region": {"type": "string", "description": "Region"},
            "limit": {"type": "integer", "description": "Max results"},
        },
        required=["region"],
        build_command=lambda p: build_hcloud_command("RDS", "ListInstances", p),
    ),
    ToolDefinition(
        name="hcloud_show_rds_instance",
        description="Get details of a specific RDS instance",
        params={
            "region": {"type": "string", "description": "Region"},
            "instance_id": {"type": "string", "description": "RDS instance ID"},
        },
        required=["region", "instance_id"],
        build_command=lambda p: build_hcloud_command("RDS", "ShowInstance", p),
    ),
    ToolDefinition(
        name="hcloud_create_rds_instance",
        description="Create an RDS database instance",
        params={
            "region": {"type": "string", "description": "Region"},
            "name": {"type": "string", "description": "Instance name"},
            "datastore_type": {"type": "string", "description": "Database engine: MySQL, PostgreSQL, SQLServer"},
            "datastore_version": {"type": "string", "description": "Database version"},
            "flavor_ref": {"type": "string", "description": "Flavor ID"},
            "volume_size": {"type": "integer", "description": "Volume size in GB"},
            "volume_type": {"type": "string", "description": "Volume type: CLOUDSSD, ULTRAHIGH, HIGH, COMMON, ESSD", "default": "CLOUDSSD"},
            "vpc_id": {"type": "string", "description": "VPC ID"},
            "subnet_id": {"type": "string", "description": "Subnet ID"},
            "security_group_id": {"type": "string", "description": "Security group ID"},
            "availability_zone": {"type": "string", "description": "Availability zone"},
            "charge_mode": {"type": "string", "description": "Charge mode: postPaid (pay-per-use) or prePaid (yearly/monthly)", "default": "postPaid"},
        },
        required=["region", "name", "datastore_type", "datastore_version", "flavor_ref", "volume_size", "vpc_id", "subnet_id", "security_group_id", "availability_zone"],
        build_command=lambda p: build_hcloud_command("RDS", "CreateInstance", p, param_mapping={
            "datastore_type": "--datastore.type",
            "datastore_version": "--datastore.version",
            "volume_size": "--volume.size",
            "volume_type": "--volume.type",
            "charge_mode": "--charge_info.charge_mode",
        }, extra_region_body=True),
        is_destructive=True,
    ),
    ToolDefinition(
        name="hcloud_delete_rds_instance",
        description="Delete an RDS database instance",
        params={
            "region": {"type": "string", "description": "Region"},
            "instance_id": {"type": "string", "description": "RDS instance ID"},
        },
        required=["region", "instance_id"],
        build_command=lambda p: build_hcloud_command("RDS", "DeleteInstance", p),
        is_destructive=True,
    ),
]
