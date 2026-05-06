from __future__ import annotations

import re
from dataclasses import dataclass, field
from typing import Any, Callable

from mcp.types import Tool


@dataclass
class ToolDefinition:
    name: str
    description: str
    params: dict[str, dict[str, Any]]
    build_command: Callable[[dict[str, Any]], str]
    required: list[str] = field(default_factory=list)
    is_destructive: bool = False
    is_obs: bool = False
    obs_supports_dryrun: bool = False

    def to_mcp_tool(self) -> Tool:
        properties: dict[str, Any] = {}
        for pname, pdef in self.params.items():
            prop: dict[str, Any] = {"type": pdef.get("type", "string")}
            if "description" in pdef:
                prop["description"] = pdef["description"]
            if "enum" in pdef:
                prop["enum"] = pdef["enum"]
            if "items" in pdef:
                prop["items"] = pdef["items"]
            if "default" in pdef:
                prop["default"] = pdef["default"]
            properties[pname] = prop

        return Tool(
            name=self.name,
            description=self.description,
            inputSchema={
                "type": "object",
                "properties": properties,
                "required": self.required,
            },
        )

    def build(self, arguments: dict[str, Any]) -> str:
        return self.build_command(arguments)


def build_hcloud_command(
    service: str,
    operation: str,
    args: dict[str, Any],
    param_mapping: dict[str, str] | None = None,
    fixed_args: dict[str, str] | None = None,
    extra_region_body: bool = False,
) -> str:
    parts = [service, operation]

    if fixed_args:
        for k, v in fixed_args.items():
            parts.append(f"--{k}={v}")

    mapping = param_mapping or {}

    region_value = None

    for key, value in args.items():
        if value is None:
            continue

        if key == "region":
            region_value = str(value)
            parts.append(f"--cli-region={value}")
            continue

        cli_key = mapping.get(key, f"--{key}")

        if isinstance(value, bool):
            parts.append(f"{cli_key}={'true' if value else 'false'}")
        elif isinstance(value, list):
            if "[N]" in cli_key:
                for i, v in enumerate(value, 1):
                    parts.append(f"{cli_key.replace('[N]', str(i))}={v}")
            elif cli_key.endswith(".1"):
                base = cli_key[:-1]
                for i, v in enumerate(value, 1):
                    parts.append(f"{base}{i}={v}")
            else:
                parts.append(f"{cli_key}={','.join(str(v) for v in value)}")
        else:
            parts.append(f"{cli_key}={value}")

    if extra_region_body and region_value:
        parts.append(f"--region={region_value}")

    return " ".join(parts)


def build_obs_command(
    subcommand: str,
    args: list[str],
    region: str | None = None,
) -> str:
    parts = ["obs", subcommand]
    parts.extend(args)

    if region:
        parts.append(f"--cli-region={region}")

    return " ".join(parts)


def collect_all_tools() -> list[ToolDefinition]:
    from .ecs import TOOLS as ecs_tools
    from .vpc import TOOLS as vpc_tools
    from .eip import TOOLS as eip_tools
    from .evs import TOOLS as evs_tools
    from .iam import TOOLS as iam_tools
    from .elb import TOOLS as elb_tools
    from .rds import TOOLS as rds_tools
    from .cce import TOOLS as cce_tools
    from .as_ import TOOLS as as_tools
    from .obs import TOOLS as obs_tools
    from .dns import TOOLS as dns_tools
    from .kms import TOOLS as kms_tools
    from .ces import TOOLS as ces_tools

    all_tools: list[ToolDefinition] = []
    all_tools.extend(ecs_tools)
    all_tools.extend(vpc_tools)
    all_tools.extend(eip_tools)
    all_tools.extend(evs_tools)
    all_tools.extend(iam_tools)
    all_tools.extend(elb_tools)
    all_tools.extend(rds_tools)
    all_tools.extend(cce_tools)
    all_tools.extend(as_tools)
    all_tools.extend(obs_tools)
    all_tools.extend(dns_tools)
    all_tools.extend(kms_tools)
    all_tools.extend(ces_tools)
    return all_tools
