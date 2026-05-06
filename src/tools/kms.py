from .registry import ToolDefinition, build_hcloud_command

TOOLS: list[ToolDefinition] = [
    ToolDefinition(
        name="hcloud_list_kms_keys",
        description="List KMS encryption keys",
        params={
            "region": {"type": "string", "description": "Region"},
            "limit": {"type": "integer", "description": "Max results"},
        },
        required=["region"],
        build_command=lambda p: build_hcloud_command("KMS", "ListKeys", p),
    ),
    ToolDefinition(
        name="hcloud_create_kms_key",
        description="Create a KMS encryption key",
        params={
            "region": {"type": "string", "description": "Region"},
            "key_alias": {"type": "string", "description": "Key alias/name"},
        },
        required=["region", "key_alias"],
        build_command=lambda p: build_hcloud_command("KMS", "CreateKey", p),
        is_destructive=True,
    ),
    ToolDefinition(
        name="hcloud_delete_kms_key",
        description="Delete a KMS encryption key",
        params={
            "region": {"type": "string", "description": "Region"},
            "key_id": {"type": "string", "description": "Key ID"},
        },
        required=["region", "key_id"],
        build_command=lambda p: build_hcloud_command("KMS", "DeleteKey", p),
        is_destructive=True,
    ),
]
