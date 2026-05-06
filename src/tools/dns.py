from .registry import ToolDefinition, build_hcloud_command

TOOLS: list[ToolDefinition] = [
    ToolDefinition(
        name="hcloud_list_dns_zones",
        description="List DNS zones",
        params={
            "region": {"type": "string", "description": "Region"},
            "type": {"type": "string", "description": "Zone type: public or private", "enum": ["public", "private"]},
            "limit": {"type": "integer", "description": "Max results"},
        },
        required=["region"],
        build_command=lambda p: build_hcloud_command(
            "DNS",
            "ListPublicZones" if p.get("type", "public") == "public" else "ListPrivateZones",
            p,
        ),
    ),
    ToolDefinition(
        name="hcloud_list_dns_recordsets",
        description="List DNS record sets in a zone",
        params={
            "region": {"type": "string", "description": "Region"},
            "zone_id": {"type": "string", "description": "Zone ID"},
            "limit": {"type": "integer", "description": "Max results"},
        },
        required=["region", "zone_id"],
        build_command=lambda p: build_hcloud_command("DNS", "ListRecordSetsByZone", p),
    ),
    ToolDefinition(
        name="hcloud_create_dns_recordset",
        description="Create a DNS record set",
        params={
            "region": {"type": "string", "description": "Region"},
            "zone_id": {"type": "string", "description": "Zone ID"},
            "name": {"type": "string", "description": "Record set name (FQDN)"},
            "type": {"type": "string", "description": "Record type: A, AAAA, CNAME, MX, TXT, NS, SRV, CAA, PTR"},
            "records": {"type": "array", "items": {"type": "string"}, "description": "Record values"},
        },
        required=["region", "zone_id", "name", "type", "records"],
        build_command=lambda p: build_hcloud_command("DNS", "CreateRecordSet", p, param_mapping={
            "records": "--records.1",
        }),
        is_destructive=True,
    ),
    ToolDefinition(
        name="hcloud_delete_dns_recordset",
        description="Delete a DNS record set",
        params={
            "region": {"type": "string", "description": "Region"},
            "zone_id": {"type": "string", "description": "Zone ID"},
            "recordset_id": {"type": "string", "description": "Record set ID"},
        },
        required=["region", "zone_id", "recordset_id"],
        build_command=lambda p: build_hcloud_command("DNS", "DeleteRecordSet", p),
        is_destructive=True,
    ),
]
