from .registry import ToolDefinition, build_hcloud_command

TOOLS: list[ToolDefinition] = [
    ToolDefinition(
        name="hcloud_list_volumes",
        description="List EVS disk volumes",
        params={
            "region": {"type": "string", "description": "Region"},
            "limit": {"type": "integer", "description": "Max results"},
        },
        required=["region"],
        build_command=lambda p: build_hcloud_command("EVS", "ListVolumes", p),
    ),
    ToolDefinition(
        name="hcloud_show_volume",
        description="Get details of a specific EVS volume",
        params={
            "region": {"type": "string", "description": "Region"},
            "volume_id": {"type": "string", "description": "Volume ID"},
        },
        required=["region", "volume_id"],
        build_command=lambda p: build_hcloud_command("EVS", "ShowVolume", p),
    ),
    ToolDefinition(
        name="hcloud_create_volume",
        description="Create an EVS disk volume",
        params={
            "region": {"type": "string", "description": "Region"},
            "name": {"type": "string", "description": "Volume name"},
            "size": {"type": "integer", "description": "Size in GB"},
            "volume_type": {"type": "string", "description": "Type: SSD, GPSSD, SAS, ESSD, etc."},
            "availability_zone": {"type": "string", "description": "Availability zone"},
        },
        required=["region", "name", "size", "volume_type", "availability_zone"],
        build_command=lambda p: build_hcloud_command("EVS", "CreateVolume", p, param_mapping={
            "name": "--volume.name",
            "size": "--volume.size",
            "volume_type": "--volume.volume_type",
            "availability_zone": "--volume.availability_zone",
        }),
        is_destructive=True,
    ),
    ToolDefinition(
        name="hcloud_delete_volume",
        description="Delete an EVS disk volume",
        params={
            "region": {"type": "string", "description": "Region"},
            "volume_id": {"type": "string", "description": "Volume ID"},
        },
        required=["region", "volume_id"],
        build_command=lambda p: build_hcloud_command("EVS", "DeleteVolume", p),
        is_destructive=True,
    ),
]
