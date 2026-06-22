# hcloud-mcp-server — Project Context

## Overview
MCP (Model Context Protocol) server for Huawei Cloud. Provides 90 read-only structured tools + 1 generic CLI escape hatch (`hcloud_cli`) for write operations. Designed to pair with Terraform MCP for infrastructure provisioning.

## Architecture
- **Language:** Python 3.12
- **Framework:** MCP SDK (`mcp` package)
- **CLI backend:** Huawei Cloud KooCLI (`hcloud`) + obsutil for OBS
- **Entry point:** `src/server.py` — MCP server with structured tool handler
- **Tool registry:** `src/tools/registry.py` — `ToolDefinition`, `build_hcloud_command`, `build_obs_command`, `collect_all_tools`
- **Executor:** `src/executor.py` — runs hcloud/obsutil commands, handles OBS endpoint translation
- **Safety:** `src/safety.py` — destructive pattern detection for generic CLI tool
- **Config:** `src/config.py` — timeout=120s, OBS endpoint template

## Key Design Decisions
- **Read-only structured tools only** — no create/delete/update. All writes go through `hcloud_cli` generic tool or Terraform MCP
- **Resource-centric naming** — `hcloud_list_servers`, not `hcloud_ecs_list_servers`
- **`region` always maps to `--cli-region`** (system param), never `--region` (body param)
- **`param_mapping`** dict handles renamed/nested API params (e.g. `dim_0` → `--dim.0`, `security_group_id` → `--security_group_id.1`)
- **OBS uses obsutil** (separate binary), different command format, region→endpoint translation
- **Account SCP restrictions:** Cannot create `0.0.0.0/0` ingress or port 22 ingress rules

## Tool Inventory (90 structured + 1 CLI = 91 total)

### ECS (8 tools) — `src/tools/ecs.py`
| Tool | Operation | Notes |
|------|-----------|-------|
| `hcloud_list_servers` | `ECS ListServersDetails` | |
| `hcloud_show_server` | `ECS ShowServer` | |
| `hcloud_list_flavors` | `ECS ListFlavors` | |
| `hcloud_list_availability_zones` | `ECS ListAvailabilityZones` | |
| `hcloud_list_server_interfaces` | `ECS ListServerInterfaces` | |
| `hcloud_list_server_block_devices` | `ECS ListServerBlockDevices` | |
| `hcloud_list_keypairs` | `ECS ListKeypairs` | |
| `hcloud_show_server_limits` | `ECS ShowServerLimits` | |

### VPC (9 tools) — `src/tools/vpc.py`
| Tool | Operation | Notes |
|------|-----------|-------|
| `hcloud_list_vpcs` | `VPC ListVpcs/v3` | |
| `hcloud_show_vpc` | `VPC ShowVpc/v3` | |
| `hcloud_list_subnets` | `VPC ListSubnets` | |
| `hcloud_show_subnet` | `VPC ShowSubnet` | |
| `hcloud_list_security_groups` | `VPC ListSecurityGroups/v3` | |
| `hcloud_show_security_group` | `VPC ShowSecurityGroup/v3` | |
| `hcloud_list_security_group_rules` | `VPC ListSecurityGroupRules/v3` | `security_group_id` → `--security_group_id.1` (array param) |
| `hcloud_list_route_tables` | `VPC ListRouteTables` | |
| `hcloud_show_quota` | `VPC ShowQuota/v3` | |

### EIP (4 tools) — `src/tools/eip.py`
| Tool | Operation | Notes |
|------|-----------|-------|
| `hcloud_list_public_ips` | `EIP ListPublicips` | |
| `hcloud_show_public_ip` | `EIP ShowPublicip` | |
| `hcloud_list_bandwidths` | `EIP ListBandwidths` | |
| `hcloud_list_eip_quotas` | `EIP ListEipQuotas` | |

### EVS (5 tools) — `src/tools/evs.py`
| Tool | Operation | Notes |
|------|-----------|-------|
| `hcloud_list_volumes` | `EVS ListVolumes` | |
| `hcloud_show_volume` | `EVS ShowVolume` | |
| `hcloud_list_snapshots` | `EVS ListSnapshots` | |
| `hcloud_show_snapshot` | `EVS ShowSnapshot` | |
| `hcloud_list_volume_types` | `EVS ListVolumeTypes` | |

### IAM (8 tools) — `src/tools/iam.py`
| Tool | Operation | Notes |
|------|-----------|-------|
| `hcloud_list_users` | `IAM ListUsers` | No region param |
| `hcloud_show_user` | `IAM ShowUser` | No region param |
| `hcloud_list_groups` | `IAM ListGroups` | No region param |
| `hcloud_list_policies` | `IAM ListPolicies` | No region param |
| `hcloud_list_user_policies` | `IAM ListUserPolicies` | No region param |
| `hcloud_list_agencies` | `IAM ListAgencies` | No region param |
| `hcloud_list_projects` | `IAM ListProjects` | No region param |
| `hcloud_list_domains` | `IAM ListDomains` | No region param |

### ELB (9 tools) — `src/tools/elb.py`
| Tool | Operation | Notes |
|------|-----------|-------|
| `hcloud_list_load_balancers` | `ELB ListLoadBalancers` | |
| `hcloud_show_load_balancer` | `ELB ShowLoadBalancer` | |
| `hcloud_show_load_balancer_topology` | `ELB ShowLoadBalancerTopology` | |
| `hcloud_list_listeners` | `ELB ListListeners` | |
| `hcloud_list_pools` | `ELB ListPools` | |
| `hcloud_list_members` | `ELB ListMembers` | |
| `hcloud_list_health_monitors` | `ELB ListHealthMonitors` | |
| `hcloud_list_l7_policies` | `ELB ListL7Policies` | |
| `hcloud_list_elb_flavors` | `ELB ListFlavors` | |

### RDS (5 tools) — `src/tools/rds.py`
| Tool | Operation | Notes |
|------|-----------|-------|
| `hcloud_list_rds_instances` | `RDS ListInstances` | |
| `hcloud_list_rds_flavors` | `RDS ListFlavors` | Requires `database_name` |
| `hcloud_list_rds_storage_types` | `RDS ListStorageTypes` | Requires `database_name` + `version_name` |
| `hcloud_list_rds_datastores` | `RDS ListDatastores` | Requires `database_name` |
| `hcloud_list_rds_backups` | `RDS ListBackups` | Requires `instance_id` (no ShowInstance API exists) |

### CCE (6 tools) — `src/tools/cce.py`
| Tool | Operation | Notes |
|------|-----------|-------|
| `hcloud_list_cce_clusters` | `CCE ListClusters` | No `limit` param (API doesn't support it) |
| `hcloud_show_cce_cluster` | `CCE ShowCluster` | |
| `hcloud_list_cce_nodes` | `CCE ListNodes` | |
| `hcloud_list_node_pools` | `CCE ListNodePools` | |
| `hcloud_show_node_pool` | `CCE ShowNodePool` | |
| `hcloud_list_addon_instances` | `CCE ListAddonInstances` | |

### AS (7 tools) — `src/tools/as_.py`
| Tool | Operation | Notes |
|------|-----------|-------|
| `hcloud_list_scaling_groups` | `AS ListScalingGroups` | |
| `hcloud_show_scaling_group` | `AS ShowScalingGroup` | |
| `hcloud_list_scaling_configs` | `AS ListScalingConfigs` | |
| `hcloud_show_scaling_config` | `AS ShowScalingConfig` | |
| `hcloud_list_scaling_policies` | `AS ListScalingPolicies` | Requires `scaling_group_id` |
| `hcloud_show_scaling_policy` | `AS ShowScalingPolicy` | |
| `hcloud_list_scaling_instances` | `AS ListScalingInstances` | Requires `scaling_group_id` |

### OBS (3 tools) — `src/tools/obs.py`
| Tool | Command | Notes |
|------|---------|-------|
| `hcloud_obs_ls` | `obs ls` | Uses obsutil, not hcloud |
| `hcloud_obs_stat` | `obs stat` | |
| `hcloud_obs_cat` | `obs cat` | |

### DNS (3 tools) — `src/tools/dns.py`
| Tool | Operation | Notes |
|------|-----------|-------|
| `hcloud_list_dns_zones` | `DNS ListPublicZones`/`ListPrivateZones` | Switches operation based on `type` param |
| `hcloud_show_dns_zone` | `DNS ShowPublicZone`/`ShowPrivateZone` | Switches based on `zone_type` param |
| `hcloud_list_dns_recordsets` | `DNS ListRecordSetsByZone` | |

### KMS (2 tools) — `src/tools/kms.py`
| Tool | Operation | Notes |
|------|-----------|-------|
| `hcloud_list_kms_keys` | `KMS ListKeys` | |
| `hcloud_list_kms_key_detail` | `KMS ListKeyDetail` | Requires `key_id` (single-key detail, not a list API) |

### CES (4 tools) — `src/tools/ces.py`
| Tool | Operation | Notes |
|------|-----------|-------|
| `hcloud_list_alarms` | `CES ListAlarms` | |
| `hcloud_list_alarm_rules` | `CES ListAlarmRules` | |
| `hcloud_list_metrics` | `CES ListMetrics` | |
| `hcloud_show_metric_data` | `CES ShowMetricData` | `dim_0`→`--dim.0`, `from_`→`--from`; requires `filter`, `period`, `from_`, `to` |

### IMS (4 tools) — `src/tools/ims.py`
| Tool | Operation | Notes |
|------|-----------|-------|
| `hcloud_list_images` | `IMS ListImages` | `imagetype`→`--__imagetype`, `os_type`→`--__os_type`, `platform`→`--__platform` (double-underscore) |
| `hcloud_show_image` | `IMS GlanceShowImage` | Not `ShowImage` — that doesn't exist |
| `hcloud_list_os_versions` | `IMS ListOsVersions` | |
| `hcloud_show_image_quotas` | `IMS ShowImageQuota` | |

### NAT (4 tools) — `src/tools/nat.py`
| Tool | Operation | Notes |
|------|-----------|-------|
| `hcloud_list_nat_gateways` | `NAT ListNatGateways` | |
| `hcloud_show_nat_gateway` | `NAT ShowNatGateway` | |
| `hcloud_list_nat_gateway_snat_rules` | `NAT ListNatGatewaySnatRules` | |
| `hcloud_list_nat_gateway_dnat_rules` | `NAT ListNatGatewayDnatRules` | |

### DCS (4 tools) — `src/tools/dcs.py`
| Tool | Operation | Notes |
|------|-----------|-------|
| `hcloud_list_dcs_instances` | `DCS ListInstances` | |
| `hcloud_show_dcs_instance` | `DCS ShowInstance` | |
| `hcloud_list_dcs_flavors` | `DCS ListFlavors` | |
| `hcloud_list_dcs_available_zones` | `DCS ListAvailableZones` | |

### DDS (3 tools) — `src/tools/dds.py`
| Tool | Operation | Notes |
|------|-----------|-------|
| `hcloud_list_dds_instances` | `DDS ListInstances` | |
| `hcloud_list_dds_flavors` | `DDS ListFlavors` | |
| `hcloud_list_dds_storage_types` | `DDS ListStorageTypes` | |

### SMN (2 tools) — `src/tools/smn.py`
| Tool | Operation | Notes |
|------|-----------|-------|
| `hcloud_list_smn_topics` | `SMN ListTopics` | |
| `hcloud_list_smn_subscriptions` | `SMN ListSubscriptions` | |

### Generic CLI (1 tool) — `src/server.py`
| Tool | Notes |
|------|-------|
| `hcloud_cli` | Escape hatch for any hcloud/obs command. Destructive ops require `confirm=true`. |

## Testing Status
- **Unit tests:** 15 passing (`tests/test_tools.py`) — command building, param mapping, tool registry
- **Live integration tests:** 91 passing (`tests/test_live_tools.py`) — all 90 structured tools + `hcloud_cli` tested against live API
- **Total tool count:** 90 structured + 1 CLI = 91

## Test Infrastructure
- **Region:** `la-north-2`
- **Known VPC:** `ca5aa4ea-4df9-4a7f-b359-c85045147f32` (192.168.0.0/16)
- **Known Subnet:** `701ac87c-47ea-4b12-b112-d05ddecffa81`
- **Known Security Group:** `7d730547-c294-4484-9dde-0709625c3a24`
- **Default Security Group:** `76544c38-8974-4c26-9d89-3701d3f46d16`
- **Ubuntu 22.04 image:** `67c29d17-33bd-43f0-a17b-ed2015798bb8`
- **Flavor c6.large.2:** 2 vCPU, 4GB RAM
- **Availability Zones:** `la-north-2a`, `la-north-2b`, `la-north-2c`

## Known API Quirks
- **RDS has no `ShowInstance`** — use `ListInstances` + filter, or `ShowInstanceConfiguration`
- **IMS `ShowImage` doesn't exist** — must use `GlanceShowImage`
- **AS operation names:** `ListScalingConfigs` (not `ListScalingConfigurations`), `ShowScalingConfig` (not `ShowScalingConfiguration`)
- **CES `ShowMetricData`:** `dim.0` not `dim_0`, requires `filter`/`period`/`from`/`to`
- **VPC `ListSecurityGroupRules/v3`:** `security_group_id` is an array param (`--security_group_id.1`)
- **IMS `ListImages`:** double-underscore params (`--__imagetype`, `--__os_type`, `--__platform`)
- **CCE `ListClusters`:** no `limit` param
- **KMS `ListKeyDetail`:** requires `key_id`, it's a single-key detail API not a list
- **DNS zone IDs:** must be exactly 32 hex chars (no dashes)

## Branch Structure
- **`master`** — read-only structured tools only (current)
- **`feat/create-tools`** — preserved create/delete tools for future use

## How to Run Tests
```bash
# Unit tests (fast, no API calls)
python3 -m pytest tests/test_tools.py -v

# Live integration tests (slow, requires hcloud auth)
python3 -m pytest tests/test_live_tools.py -v
```
