from .registry import ToolDefinition, build_hcloud_command

TOOLS: list[ToolDefinition] = [
    ToolDefinition(
        name="hcloud_list_servers",
        description="List ECS cloud servers with optional filters",
        params={
            "region": {"type": "string", "description": "Region, e.g. la-north-2, cn-north-4"},
            "name": {"type": "string", "description": "Filter by server name (fuzzy match)"},
            "status": {"type": "string", "description": "Filter by status: ACTIVE, SHUTOFF, ERROR, BUILD, etc."},
            "flavor_id": {"type": "string", "description": "Filter by flavor ID"},
            "limit": {"type": "integer", "description": "Max number of results"},
            "offset": {"type": "integer", "description": "Offset for pagination"},
        },
        required=["region"],
        build_command=lambda p: build_hcloud_command("ECS", "ListServersDetails", p),
    ),
    ToolDefinition(
        name="hcloud_show_server",
        description="Get details of a specific ECS server",
        params={
            "region": {"type": "string", "description": "Region"},
            "server_id": {"type": "string", "description": "Server ID"},
        },
        required=["region", "server_id"],
        build_command=lambda p: build_hcloud_command("ECS", "ShowServer", p),
    ),
    ToolDefinition(
        name="hcloud_create_server",
        description="Create one or more pay-per-use ECS servers",
        params={
            "region": {"type": "string", "description": "Region"},
            "name": {"type": "string", "description": "Server name"},
            "flavor_ref": {"type": "string", "description": "Flavor ID (e.g. s6.small.1)"},
            "image_ref": {"type": "string", "description": "Image ID"},
            "vpc_id": {"type": "string", "description": "VPC ID"},
            "subnet_id": {"type": "string", "description": "Subnet ID"},
            "security_group_id": {"type": "string", "description": "Security group ID"},
            "admin_pass": {"type": "string", "description": "Admin password (if not using key pair)"},
            "key_pair_name": {"type": "string", "description": "SSH key pair name"},
            "eip_id": {"type": "string", "description": "Existing EIP ID to bind"},
            "root_volume_type": {"type": "string", "description": "System disk type (SSD, GPSSD, SAS, etc.)", "default": "GPSSD"},
        },
        required=["region", "name", "flavor_ref", "image_ref", "vpc_id", "subnet_id"],
        build_command=lambda p: build_hcloud_command("ECS", "CreatePostPaidServers", p, param_mapping={
            "name": "--server.name",
            "flavor_ref": "--server.flavorRef",
            "image_ref": "--server.imageRef",
            "vpc_id": "--server.vpcid",
            "subnet_id": "--server.nics.1.subnet_id",
            "security_group_id": "--server.security_groups.1.id",
            "admin_pass": "--server.adminPass",
            "key_pair_name": "--server.key_name",
            "eip_id": "--server.publicip.id",
            "root_volume_type": "--server.root_volume.volumetype",
        }),
        is_destructive=True,
    ),
    ToolDefinition(
        name="hcloud_delete_server",
        description="Delete one or more ECS servers",
        params={
            "region": {"type": "string", "description": "Region"},
            "server_ids": {"type": "array", "items": {"type": "string"}, "description": "List of server IDs to delete"},
            "delete_publicip": {"type": "boolean", "description": "Also delete bound EIP", "default": False},
            "delete_volume": {"type": "boolean", "description": "Also delete attached data volumes", "default": False},
        },
        required=["region", "server_ids"],
        build_command=lambda p: build_hcloud_command("ECS", "DeleteServers", p, param_mapping={
            "server_ids": "--servers.[N].id",
        }),
        is_destructive=True,
    ),
    ToolDefinition(
        name="hcloud_batch_start_servers",
        description="Start one or more ECS servers",
        params={
            "region": {"type": "string", "description": "Region"},
            "server_ids": {"type": "array", "items": {"type": "string"}, "description": "List of server IDs to start"},
        },
        required=["region", "server_ids"],
        build_command=lambda p: build_hcloud_command("ECS", "BatchStartServers", p, param_mapping={
            "server_ids": "--os-start.servers.[N].id",
        }),
    ),
    ToolDefinition(
        name="hcloud_batch_stop_servers",
        description="Stop one or more ECS servers",
        params={
            "region": {"type": "string", "description": "Region"},
            "server_ids": {"type": "array", "items": {"type": "string"}, "description": "List of server IDs to stop"},
            "type": {"type": "string", "description": "Stop type: SOFT (graceful) or HARD (force)", "enum": ["SOFT", "HARD"]},
        },
        required=["region", "server_ids"],
        build_command=lambda p: build_hcloud_command("ECS", "BatchStopServers", p, param_mapping={
            "server_ids": "--os-stop.servers.[N].id",
            "type": "--os-stop.type",
        }),
    ),
    ToolDefinition(
        name="hcloud_batch_reboot_servers",
        description="Reboot one or more ECS servers",
        params={
            "region": {"type": "string", "description": "Region"},
            "server_ids": {"type": "array", "items": {"type": "string"}, "description": "List of server IDs to reboot"},
            "type": {"type": "string", "description": "Reboot type: SOFT (OS-level) or HARD (power-cycle)", "enum": ["SOFT", "HARD"]},
        },
        required=["region", "server_ids", "type"],
        build_command=lambda p: build_hcloud_command("ECS", "BatchRebootServers", p, param_mapping={
            "server_ids": "--reboot.servers.[N].id",
            "type": "--reboot.type",
        }),
    ),
]
