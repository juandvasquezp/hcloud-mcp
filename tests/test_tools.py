import pytest
from src.tools.registry import ToolDefinition, build_hcloud_command, build_obs_command, collect_all_tools


class TestBuildHcloudCommand:
    def test_simple_command(self):
        cmd = build_hcloud_command("ECS", "ListServersDetails", {"region": "la-north-2"})
        assert cmd == "ECS ListServersDetails --cli-region=la-north-2"

    def test_with_optional_params(self):
        cmd = build_hcloud_command("ECS", "ListServersDetails", {
            "region": "la-north-2",
            "name": "my-server",
            "limit": 10,
        })
        assert "ECS" in cmd
        assert "ListServersDetails" in cmd
        assert "--cli-region=la-north-2" in cmd
        assert "--name=my-server" in cmd
        assert "--limit=10" in cmd

    def test_none_values_skipped(self):
        cmd = build_hcloud_command("VPC", "ListVpcs/v3", {
            "region": "la-north-2",
            "limit": None,
        })
        assert "--limit" not in cmd
        assert "--cli-region=la-north-2" in cmd

    def test_boolean_true(self):
        cmd = build_hcloud_command("ECS", "DeleteServers", {
            "region": "la-north-2",
            "server_ids": ["id1", "id2"],
            "delete_publicip": True,
        })
        assert "--delete_publicip" in cmd
        assert "--server_ids=id1,id2" in cmd

    def test_boolean_false_skipped(self):
        cmd = build_hcloud_command("ECS", "DeleteServers", {
            "region": "la-north-2",
            "server_ids": ["id1"],
            "delete_publicip": False,
        })
        assert "--delete_publicip=false" in cmd

    def test_list_values(self):
        cmd = build_hcloud_command("ECS", "BatchStartServers", {
            "region": "la-north-2",
            "server_ids": ["id1", "id2", "id3"],
        })
        assert "--server_ids=id1,id2,id3" in cmd


class TestBuildObsCommand:
    def test_simple_obs(self):
        cmd = build_obs_command("ls", [], region="la-north-2")
        assert cmd == "obs ls --cli-region=la-north-2"

    def test_obs_with_args(self):
        cmd = build_obs_command("ls", ["obs://my-bucket", "-s"], region="la-north-2")
        assert "obs ls obs://my-bucket -s" in cmd
        assert "--cli-region=la-north-2" in cmd

    def test_obs_no_region(self):
        cmd = build_obs_command("version", [], region=None)
        assert cmd == "obs version"


class TestCollectAllTools:
    def test_all_tools_collected(self):
        tools = collect_all_tools()
        assert len(tools) >= 60

    def test_tool_names_unique(self):
        tools = collect_all_tools()
        names = [t.name for t in tools]
        assert len(names) == len(set(names))

    def test_all_tools_have_mcp_tool(self):
        tools = collect_all_tools()
        for t in tools:
            mcp_tool = t.to_mcp_tool()
            assert mcp_tool.name == t.name
            assert "properties" in mcp_tool.inputSchema

    def test_expected_tools_present(self):
        tools = collect_all_tools()
        names = {t.name for t in tools}
        expected = {
            "hcloud_list_servers", "hcloud_show_server", "hcloud_create_server",
            "hcloud_delete_server", "hcloud_batch_start_servers",
            "hcloud_list_vpcs", "hcloud_create_vpc", "hcloud_delete_vpc",
            "hcloud_list_subnets", "hcloud_create_subnet",
            "hcloud_list_security_groups", "hcloud_create_security_group",
            "hcloud_create_security_group_rule",
            "hcloud_list_public_ips", "hcloud_create_public_ip",
            "hcloud_list_volumes", "hcloud_create_volume",
            "hcloud_list_users", "hcloud_list_policies",
            "hcloud_list_load_balancers", "hcloud_create_load_balancer",
            "hcloud_create_listener", "hcloud_create_pool",
            "hcloud_list_rds_instances",
            "hcloud_list_cce_clusters", "hcloud_create_cce_cluster",
            "hcloud_list_scaling_groups", "hcloud_create_scaling_group",
            "hcloud_obs_ls", "hcloud_obs_cp", "hcloud_obs_rm", "hcloud_obs_mb",
            "hcloud_obs_stat", "hcloud_obs_cat", "hcloud_obs_sync",
            "hcloud_list_dns_zones", "hcloud_create_dns_recordset",
            "hcloud_list_kms_keys", "hcloud_create_kms_key",
            "hcloud_list_alarms", "hcloud_list_metrics",
        }
        assert expected.issubset(names), f"Missing: {expected - names}"


class TestToolBuildCommands:
    def test_list_servers(self):
        tools = collect_all_tools()
        t = next(x for x in tools if x.name == "hcloud_list_servers")
        cmd = t.build({"region": "la-north-2", "limit": 10})
        assert "ECS" in cmd
        assert "ListServersDetails" in cmd
        assert "--cli-region=la-north-2" in cmd
        assert "--limit=10" in cmd

    def test_list_vpcs(self):
        tools = collect_all_tools()
        t = next(x for x in tools if x.name == "hcloud_list_vpcs")
        cmd = t.build({"region": "la-north-2"})
        assert "VPC" in cmd
        assert "ListVpcs/v3" in cmd

    def test_obs_ls(self):
        tools = collect_all_tools()
        t = next(x for x in tools if x.name == "hcloud_obs_ls")
        cmd = t.build({"region": "la-north-2"})
        assert "obs ls" in cmd
        assert "--cli-region=la-north-2" in cmd

    def test_obs_ls_with_bucket(self):
        tools = collect_all_tools()
        t = next(x for x in tools if x.name == "hcloud_obs_ls")
        cmd = t.build({"region": "la-north-2", "bucket": "my-bucket", "brief": True})
        assert "obs://my-bucket" in cmd
        assert "-s" in cmd

    def test_obs_cp(self):
        tools = collect_all_tools()
        t = next(x for x in tools if x.name == "hcloud_obs_cp")
        cmd = t.build({"region": "la-north-2", "source": "/tmp/file.txt", "destination": "obs://bucket/key"})
        assert "obs cp /tmp/file.txt obs://bucket/key" in cmd

    def test_obs_rm(self):
        tools = collect_all_tools()
        t = next(x for x in tools if x.name == "hcloud_obs_rm")
        cmd = t.build({"region": "la-north-2", "target": "obs://bucket/key", "force": True})
        assert "obs rm obs://bucket/key -f" in cmd

    def test_obs_mb(self):
        tools = collect_all_tools()
        t = next(x for x in tools if x.name == "hcloud_obs_mb")
        cmd = t.build({"region": "la-north-2", "bucket": "new-bucket"})
        assert "obs mb obs://new-bucket" in cmd
        assert "-location=la-north-2" in cmd

    def test_obs_stat(self):
        tools = collect_all_tools()
        t = next(x for x in tools if x.name == "hcloud_obs_stat")
        cmd = t.build({"region": "la-north-2", "bucket": "my-bucket", "key": "file.txt"})
        assert "obs stat obs://my-bucket/file.txt" in cmd

    def test_obs_cat(self):
        tools = collect_all_tools()
        t = next(x for x in tools if x.name == "hcloud_obs_cat")
        cmd = t.build({"region": "la-north-2", "bucket": "my-bucket", "key": "file.txt"})
        assert "obs cat obs://my-bucket/file.txt" in cmd

    def test_create_security_group_rule(self):
        tools = collect_all_tools()
        t = next(x for x in tools if x.name == "hcloud_create_security_group_rule")
        cmd = t.build({
            "region": "la-north-2",
            "security_group_id": "sg-123",
            "direction": "ingress",
            "protocol": "tcp",
            "port_range_min": 22,
            "port_range_max": 22,
            "remote_ip_prefix": "0.0.0.0/0",
        })
        assert "VPC" in cmd
        assert "CreateSecurityGroupRule/v3" in cmd
        assert "--security_group_rule.direction=ingress" in cmd
        assert "--security_group_rule.protocol=tcp" in cmd

    def test_destructive_flags(self):
        tools = collect_all_tools()
        destructive_names = [t.name for t in tools if t.is_destructive]
        assert "hcloud_create_vpc" in destructive_names
        assert "hcloud_delete_vpc" in destructive_names
        assert "hcloud_delete_server" in destructive_names
        assert "hcloud_obs_rm" in destructive_names
        assert "hcloud_obs_cp" in destructive_names
        non_destructive_names = [t.name for t in tools if not t.is_destructive]
        assert "hcloud_list_servers" in non_destructive_names
        assert "hcloud_list_vpcs" in non_destructive_names
        assert "hcloud_obs_ls" in non_destructive_names
