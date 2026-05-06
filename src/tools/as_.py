from .registry import ToolDefinition, build_hcloud_command

TOOLS: list[ToolDefinition] = [
    ToolDefinition(
        name="hcloud_list_scaling_groups",
        description="List AS (Auto Scaling) groups",
        params={
            "region": {"type": "string", "description": "Region"},
            "limit": {"type": "integer", "description": "Max results"},
        },
        required=["region"],
        build_command=lambda p: build_hcloud_command("AS", "ListScalingGroups", p),
    ),
    ToolDefinition(
        name="hcloud_show_scaling_group",
        description="Get details of a specific AS group",
        params={
            "region": {"type": "string", "description": "Region"},
            "scaling_group_id": {"type": "string", "description": "Scaling group ID"},
        },
        required=["region", "scaling_group_id"],
        build_command=lambda p: build_hcloud_command("AS", "ShowScalingGroup", p),
    ),
    ToolDefinition(
        name="hcloud_create_scaling_group",
        description="Create an AS (Auto Scaling) group",
        params={
            "region": {"type": "string", "description": "Region"},
            "name": {"type": "string", "description": "Scaling group name"},
            "scaling_configuration_id": {"type": "string", "description": "Scaling configuration ID"},
            "vpc_id": {"type": "string", "description": "VPC ID"},
            "subnet_id": {"type": "string", "description": "Subnet ID"},
            "min_instance": {"type": "integer", "description": "Minimum instance count"},
            "max_instance": {"type": "integer", "description": "Maximum instance count"},
            "desire_instance": {"type": "integer", "description": "Desired instance count"},
        },
        required=["region", "name", "scaling_configuration_id", "vpc_id", "subnet_id"],
        build_command=lambda p: build_hcloud_command("AS", "CreateScalingGroup", p, param_mapping={
            "name": "--scaling_group_name",
            "min_instance": "--min_instance_number",
            "max_instance": "--max_instance_number",
            "desire_instance": "--desire_instance_number",
            "subnet_id": "--networks.1.id",
        }),
        is_destructive=True,
    ),
    ToolDefinition(
        name="hcloud_delete_scaling_group",
        description="Delete an AS (Auto Scaling) group",
        params={
            "region": {"type": "string", "description": "Region"},
            "scaling_group_id": {"type": "string", "description": "Scaling group ID"},
        },
        required=["region", "scaling_group_id"],
        build_command=lambda p: build_hcloud_command("AS", "DeleteScalingGroup", p),
        is_destructive=True,
    ),
    ToolDefinition(
        name="hcloud_list_scaling_configs",
        description="List AS (Auto Scaling) configurations",
        params={
            "region": {"type": "string", "description": "Region"},
            "limit": {"type": "integer", "description": "Max results"},
        },
        required=["region"],
        build_command=lambda p: build_hcloud_command("AS", "ListScalingConfigs", p),
    ),
    ToolDefinition(
        name="hcloud_create_scaling_config",
        description="Create an AS (Auto Scaling) configuration",
        params={
            "region": {"type": "string", "description": "Region"},
            "name": {"type": "string", "description": "Configuration name"},
            "flavor_ref": {"type": "string", "description": "ECS flavor ID"},
            "image_ref": {"type": "string", "description": "Image ID"},
            "disk_size": {"type": "integer", "description": "System disk size in GB"},
            "disk_type": {"type": "string", "description": "System disk type (SSD, GPSSD, SAS)", "default": "GPSSD"},
            "key_pair_name": {"type": "string", "description": "SSH key pair name for login"},
            "admin_pass": {"type": "string", "description": "Admin password for login"},
        },
        required=["region", "name", "flavor_ref", "image_ref", "disk_size"],
        build_command=lambda p: build_hcloud_command("AS", "CreateScalingConfig", p, param_mapping={
            "name": "--scaling_configuration_name",
            "flavor_ref": "--instance_config.flavorRef",
            "image_ref": "--instance_config.imageRef",
            "disk_size": "--instance_config.disk.1.size",
            "disk_type": "--instance_config.disk.1.volume_type",
            "key_pair_name": "--instance_config.key_name",
            "admin_pass": "--instance_config.metadata.admin_pass",
        }, fixed_args={"instance_config.disk.1.disk_type": "SYS"}),
        is_destructive=True,
    ),
    ToolDefinition(
        name="hcloud_list_scaling_policies",
        description="List AS (Auto Scaling) policies",
        params={
            "region": {"type": "string", "description": "Region"},
            "scaling_group_id": {"type": "string", "description": "Filter by scaling group ID"},
            "limit": {"type": "integer", "description": "Max results"},
        },
        required=["region"],
        build_command=lambda p: build_hcloud_command("AS", "ListScalingV2Policies", p),
    ),
]
