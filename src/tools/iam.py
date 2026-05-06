from .registry import ToolDefinition, build_hcloud_command

TOOLS: list[ToolDefinition] = [
    ToolDefinition(
        name="hcloud_list_users",
        description="List IAM users",
        params={
            "limit": {"type": "integer", "description": "Max results"},
        },
        required=[],
        build_command=lambda p: build_hcloud_command("IAM", "ListUsersV5", p),
    ),
    ToolDefinition(
        name="hcloud_list_groups",
        description="List IAM user groups",
        params={
            "limit": {"type": "integer", "description": "Max results"},
        },
        required=[],
        build_command=lambda p: build_hcloud_command("IAM", "ListGroupsV5", p),
    ),
    ToolDefinition(
        name="hcloud_list_policies",
        description="List IAM policies (system and custom)",
        params={
            "limit": {"type": "integer", "description": "Max results"},
        },
        required=[],
        build_command=lambda p: build_hcloud_command("IAM", "ListPoliciesV5", p),
    ),
    ToolDefinition(
        name="hcloud_create_user",
        description="Create an IAM user",
        params={
            "name": {"type": "string", "description": "User name"},
            "enabled": {"type": "boolean", "description": "Whether the user is enabled", "default": True},
        },
        required=["name"],
        build_command=lambda p: build_hcloud_command("IAM", "CreateUserV5", p),
        is_destructive=True,
    ),
    ToolDefinition(
        name="hcloud_delete_user",
        description="Delete an IAM user",
        params={
            "user_id": {"type": "string", "description": "User ID"},
        },
        required=["user_id"],
        build_command=lambda p: build_hcloud_command("IAM", "DeleteUserV5", p),
        is_destructive=True,
    ),
    ToolDefinition(
        name="hcloud_attach_user_policy",
        description="Attach a policy to an IAM user",
        params={
            "user_id": {"type": "string", "description": "User ID"},
            "policy_id": {"type": "string", "description": "Policy ID"},
        },
        required=["user_id", "policy_id"],
        build_command=lambda p: build_hcloud_command("IAM", "AttachUserPolicyV5", p),
        is_destructive=True,
    ),
    ToolDefinition(
        name="hcloud_detach_user_policy",
        description="Detach a policy from an IAM user",
        params={
            "user_id": {"type": "string", "description": "User ID"},
            "policy_id": {"type": "string", "description": "Policy ID"},
        },
        required=["user_id", "policy_id"],
        build_command=lambda p: build_hcloud_command("IAM", "DetachUserPolicyV5", p),
        is_destructive=True,
    ),
]
