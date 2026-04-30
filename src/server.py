import argparse
import asyncio
import json
import logging
import re
import shlex
import sys
from typing import Any

from mcp.server import Server
from mcp.server.stdio import stdio_server
from mcp.types import TextContent, Tool

from .config import ServerConfig, load_config
from .safety import is_destructive_command
from .executor import execute_command

logger = logging.getLogger(__name__)

DESTRUCTIVE_PATTERNS = [
    "Delete", "Remove", "Revoke", "Detach",
    "Disassociate", "Cancel", "Force",
]

TOOL_DESCRIPTION = """Huawei Cloud CLI (hcloud) terminal interface.

Navigate the CLI using --help to discover operations and parameters:
1. `--help` — list all available services
2. `<Service> --help` — list operations for a service (e.g., `IAM --help`)
3. `<Service> <Operation> --help` — show parameters for an operation (e.g., `IAM ListCustomPolicies --help`)
4. `<Service> <Operation> --param1=value1 --param2=value2` — execute an operation

The parameter format is always `--param=value` (equals sign required).
JSON output is forced automatically (`--cli-output=json`).

For destructive operations (Delete, Remove, Revoke, Detach, etc.), set confirm=true to execute. Without confirmation, the command runs in --dryrun mode first."""


class HCloudMCPServer:
    def __init__(self, config: ServerConfig):
        self.config = config
        self.server = Server(
            name="hcloud-mcp-server",
            version="0.2.0",
            instructions=(
                "Huawei Cloud CLI MCP Server. "
                "Use the hcloud_cli tool to interact with hcloud. "
                "Start with `--help` to discover services, then drill down with `<Service> --help` "
                "and `<Service> <Operation> --help` to find parameters before executing."
            ),
        )
        self._register_handlers()

    def _register_handlers(self):
        @self.server.list_tools()
        async def list_tools() -> list[Tool]:
            return [Tool(
                name="hcloud_cli",
                description=TOOL_DESCRIPTION,
                inputSchema={
                    "type": "object",
                    "properties": {
                        "command": {
                            "type": "string",
                            "description": "hcloud CLI arguments (everything after 'hcloud'). Examples: '--help', 'IAM --help', 'IAM ListCustomPolicies --help', 'IAM ListCustomPolicies', 'IAM DeleteCustomPolicy --role_id=abc123'",
                        },
                        "confirm": {
                            "type": "boolean",
                            "default": False,
                            "description": "Set to true to execute destructive operations. If false (default), destructive commands run in --dryrun mode.",
                        },
                    },
                    "required": ["command"],
                },
            )]

        @self.server.call_tool()
        async def call_tool(name: str, arguments: dict[str, Any]) -> list[TextContent]:
            if name != "hcloud_cli":
                return [TextContent(type="text", text=f"Unknown tool: {name}")]

            command = arguments.get("command", "").strip()
            confirm = arguments.get("confirm", False)

            if not command:
                return [TextContent(type="text", text="Error: command is required. Try '--help' to get started.")]

            is_help = "--help" in command
            is_dryrun_flag = "--dryrun" in command

            is_destructive = False
            if not is_help:
                for pattern in DESTRUCTIVE_PATTERNS:
                    if re.search(rf"\b{pattern}\b", command):
                        is_destructive = True
                        break

            if is_help or not is_destructive:
                stdout, stderr, returncode = execute_command(
                    command, self.config.execution
                )
                return [TextContent(type="text", text=self._format_output(stdout, stderr, returncode))]

            if is_destructive and not confirm:
                dryrun_command = command
                if "--dryrun" not in dryrun_command:
                    dryrun_command = f"{dryrun_command} --dryrun"

                stdout, stderr, returncode = execute_command(
                    dryrun_command, self.config.execution
                )
                output = self._format_output(stdout, stderr, returncode)
                return [TextContent(type="text", text=(
                    f"⚠️ DRY RUN — no changes made.\n"
                    f"This is a destructive operation. Set confirm=true to execute for real.\n\n"
                    f"{output}"
                ))]

            stdout, stderr, returncode = execute_command(
                command, self.config.execution
            )
            output = self._format_output(stdout, stderr, returncode)
            return [TextContent(type="text", text=f"✅ Executed (confirmed destructive operation):\n\n{output}")]

    def _format_output(self, stdout: str, stderr: str, returncode: int) -> str:
        parts = []

        if stdout.strip():
            try:
                data = json.loads(stdout.strip())
                if isinstance(data, dict) and "error_code" in data:
                    parts.append(f"Error: {data.get('error_msg', 'Unknown error')}")
                    parts.append(f"Error code: {data.get('error_code')}")
                else:
                    parts.append(json.dumps(data, indent=2, ensure_ascii=False))
            except json.JSONDecodeError:
                parts.append(stdout.strip())

        if stderr.strip() and returncode != 0:
            error_text = stderr.strip()
            try:
                error_data = json.loads(error_text)
                if isinstance(error_data, dict) and "error_code" in error_data:
                    parts.append(f"Error: {error_data.get('error_msg', error_text)}")
            except json.JSONDecodeError:
                if "error" in error_text.lower() or "failed" in error_text.lower():
                    parts.append(f"stderr: {error_text}")

        if not parts:
            if returncode == 0:
                parts.append("Operation completed successfully (no output).")
            else:
                parts.append(f"Command exited with code {returncode}.")
                if stderr.strip():
                    parts.append(stderr.strip())

        return "\n".join(parts)

    async def run(self):
        async with stdio_server() as (read_stream, write_stream):
            await self.server.run(
                read_stream,
                write_stream,
                self.server.create_initialization_options(),
            )


def main():
    parser = argparse.ArgumentParser(description="Huawei Cloud MCP Server")
    parser.add_argument("--config", "-c", help="Path to config JSON file", default=None)
    parser.add_argument("--debug", "-d", action="store_true", help="Enable debug logging")
    args = parser.parse_args()

    log_level = logging.DEBUG if args.debug else logging.INFO
    logging.basicConfig(
        level=log_level,
        format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
        stream=sys.stderr,
    )

    config = load_config(args.config)
    server = HCloudMCPServer(config)
    asyncio.run(server.run())


if __name__ == "__main__":
    main()
