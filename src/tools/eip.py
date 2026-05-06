from .registry import ToolDefinition, build_hcloud_command

TOOLS: list[ToolDefinition] = [
    ToolDefinition(
        name="hcloud_list_public_ips",
        description="List elastic public IPs",
        params={
            "region": {"type": "string", "description": "Region"},
            "limit": {"type": "integer", "description": "Max results"},
        },
        required=["region"],
        build_command=lambda p: build_hcloud_command("EIP", "ListPublicips/v3", p),
    ),
    ToolDefinition(
        name="hcloud_create_public_ip",
        description="Create an elastic public IP",
        params={
            "region": {"type": "string", "description": "Region"},
            "bandwidth_size": {"type": "integer", "description": "Bandwidth size in Mbit/s"},
            "bandwidth_id": {"type": "string", "description": "Existing shared bandwidth ID"},
            "name": {"type": "string", "description": "Bandwidth name", "default": "eip-bandwidth"},
        },
        required=["region"],
        build_command=lambda p: build_hcloud_command("EIP", "CreatePublicip", p, param_mapping={
            "bandwidth_size": "--bandwidth.size",
            "bandwidth_id": "--bandwidth.id",
            "name": "--bandwidth.name",
        }, fixed_args={"bandwidth.share_type": "PER", "publicip.type": "5_bgp"}),
        is_destructive=True,
    ),
    ToolDefinition(
        name="hcloud_delete_public_ip",
        description="Delete an elastic public IP",
        params={
            "region": {"type": "string", "description": "Region"},
            "publicip_id": {"type": "string", "description": "Public IP ID"},
        },
        required=["region", "publicip_id"],
        build_command=lambda p: build_hcloud_command("EIP", "DeletePublicip", p),
        is_destructive=True,
    ),
]
