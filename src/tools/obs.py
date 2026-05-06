from .registry import ToolDefinition, build_obs_command

TOOLS: list[ToolDefinition] = [
    ToolDefinition(
        name="hcloud_obs_ls",
        description="List OBS buckets or objects in a bucket",
        params={
            "region": {"type": "string", "description": "Region"},
            "bucket": {"type": "string", "description": "Bucket name (omit to list all buckets)"},
            "prefix": {"type": "string", "description": "Object key prefix filter"},
            "limit": {"type": "integer", "description": "Max results"},
            "brief": {"type": "boolean", "description": "Show brief output (-s flag)", "default": False},
        },
        required=["region"],
        build_command=lambda p: build_obs_command(
            "ls",
            _obs_ls_args(p),
            region=p.get("region"),
        ),
        is_obs=True,
    ),
    ToolDefinition(
        name="hcloud_obs_stat",
        description="Show properties of an OBS bucket or object",
        params={
            "region": {"type": "string", "description": "Region"},
            "bucket": {"type": "string", "description": "Bucket name"},
            "key": {"type": "string", "description": "Object key (omit for bucket properties)"},
        },
        required=["region", "bucket"],
        build_command=lambda p: build_obs_command(
            "stat",
            [f"obs://{p['bucket']}" + (f"/{p['key']}" if p.get("key") else "")],
            region=p.get("region"),
        ),
        is_obs=True,
    ),
    ToolDefinition(
        name="hcloud_obs_cat",
        description="View content of a text object in OBS",
        params={
            "region": {"type": "string", "description": "Region"},
            "bucket": {"type": "string", "description": "Bucket name"},
            "key": {"type": "string", "description": "Object key"},
        },
        required=["region", "bucket", "key"],
        build_command=lambda p: build_obs_command(
            "cat",
            [f"obs://{p['bucket']}/{p['key']}"],
            region=p.get("region"),
        ),
        is_obs=True,
    ),
    ToolDefinition(
        name="hcloud_obs_cp",
        description="Upload, download, or copy OBS objects",
        params={
            "region": {"type": "string", "description": "Region"},
            "source": {"type": "string", "description": "Source path (local file or obs://bucket/key)"},
            "destination": {"type": "string", "description": "Destination path (local file or obs://bucket/key)"},
            "recursive": {"type": "boolean", "description": "Recursive copy (-r flag)", "default": False},
            "confirm": {"type": "boolean", "description": "Set true to execute; defaults to dry run", "default": False},
        },
        required=["region", "source", "destination"],
        build_command=lambda p: build_obs_command(
            "cp",
            [p["source"], p["destination"]] + (["-r"] if p.get("recursive") else []),
            region=p.get("region"),
        ),
        is_obs=True,
        is_destructive=True,
        obs_supports_dryrun=True,
    ),
    ToolDefinition(
        name="hcloud_obs_rm",
        description="Delete an OBS bucket or objects",
        params={
            "region": {"type": "string", "description": "Region"},
            "target": {"type": "string", "description": "Target to delete (obs://bucket or obs://bucket/key)"},
            "recursive": {"type": "boolean", "description": "Batch delete by prefix (-r flag)", "default": False},
            "force": {"type": "boolean", "description": "Force mode (-f flag)", "default": False},
            "confirm": {"type": "boolean", "description": "Set true to execute (no dry-run support for rm)", "default": False},
        },
        required=["region", "target"],
        build_command=lambda p: build_obs_command(
            "rm",
            [p["target"]]
            + (["-r"] if p.get("recursive") else [])
            + (["-f"] if p.get("force") else []),
            region=p.get("region"),
        ),
        is_obs=True,
        is_destructive=True,
        obs_supports_dryrun=False,
    ),
    ToolDefinition(
        name="hcloud_obs_mb",
        description="Create an OBS bucket",
        params={
            "region": {"type": "string", "description": "Region"},
            "bucket": {"type": "string", "description": "Bucket name"},
            "acl": {"type": "string", "description": "ACL: private, public-read, public-read-write"},
            "confirm": {"type": "boolean", "description": "Set true to execute (no dry-run support for mb)", "default": False},
        },
        required=["region", "bucket"],
        build_command=lambda p: build_obs_command(
            "mb",
            [f"obs://{p['bucket']}"] + ([f"-acl={p['acl']}"] if p.get("acl") else []) + ([f"-location={p['region']}"] if p.get("region") else []),
            region=p.get("region"),
        ),
        is_obs=True,
        is_destructive=True,
        obs_supports_dryrun=False,
    ),
    ToolDefinition(
        name="hcloud_obs_sync",
        description="Synchronize objects between local and OBS",
        params={
            "region": {"type": "string", "description": "Region"},
            "source": {"type": "string", "description": "Source path (local dir or obs://bucket/prefix)"},
            "destination": {"type": "string", "description": "Destination path (local dir or obs://bucket/prefix)"},
            "confirm": {"type": "boolean", "description": "Set true to execute; defaults to dry run", "default": False},
        },
        required=["region", "source", "destination"],
        build_command=lambda p: build_obs_command(
            "sync",
            [p["source"], p["destination"]],
            region=p.get("region"),
        ),
        is_obs=True,
        is_destructive=True,
        obs_supports_dryrun=True,
    ),
]


def _obs_ls_args(p: dict) -> list[str]:
    args: list[str] = []
    if p.get("bucket"):
        url = f"obs://{p['bucket']}"
        if p.get("prefix"):
            url = f"{url}/{p['prefix']}"
        args.append(url)
    if p.get("brief"):
        args.append("-s")
    if p.get("limit"):
        args.append(f"-limit={p['limit']}")
    return args
