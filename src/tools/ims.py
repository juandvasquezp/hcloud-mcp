from .registry import ToolDefinition, build_hcloud_command

TOOLS: list[ToolDefinition] = [
    ToolDefinition(
        name="hcloud_list_images",
        description="List available IMS images (essential for finding image_ref for ECS/CCE/AS)",
        params={
            "region": {"type": "string", "description": "Region"},
            "image_type": {"type": "string", "description": "Filter by type: gold, public, private, shared, market"},
            "os_type": {"type": "string", "description": "Filter by OS type: Linux, Windows"},
            "status": {"type": "string", "description": "Filter by status: active, deleted, disabled"},
            "limit": {"type": "integer", "description": "Max results"},
            "offset": {"type": "integer", "description": "Pagination offset"},
        },
        required=["region"],
        build_command=lambda p: build_hcloud_command("IMS", "ListImages", p),
    ),
    ToolDefinition(
        name="hcloud_show_image",
        description="Get details of a specific IMS image (min_ram, min_disk, status)",
        params={
            "region": {"type": "string", "description": "Region"},
            "image_id": {"type": "string", "description": "Image ID"},
        },
        required=["region", "image_id"],
        build_command=lambda p: build_hcloud_command("IMS", "ShowImage", p),
    ),
    ToolDefinition(
        name="hcloud_list_os_versions",
        description="List available IMS OS versions (key for image selection)",
        params={
            "region": {"type": "string", "description": "Region"},
        },
        required=["region"],
        build_command=lambda p: build_hcloud_command("IMS", "ListOsVersions", p),
    ),
    ToolDefinition(
        name="hcloud_show_image_quotas",
        description="Show IMS image resource quotas",
        params={
            "region": {"type": "string", "description": "Region"},
        },
        required=["region"],
        build_command=lambda p: build_hcloud_command("IMS", "ShowImageQuota", p),
    ),
]
