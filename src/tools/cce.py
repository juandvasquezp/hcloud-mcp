from .registry import ToolDefinition, build_hcloud_command

TOOLS: list[ToolDefinition] = [
    ToolDefinition(
        name="hcloud_list_cce_clusters",
        description="List CCE (Kubernetes) clusters",
        params={
            "region": {"type": "string", "description": "Region"},
            "limit": {"type": "integer", "description": "Max results"},
        },
        required=["region"],
        build_command=lambda p: build_hcloud_command("CCE", "ListClusters", p),
    ),
    ToolDefinition(
        name="hcloud_show_cce_cluster",
        description="Get details of a specific CCE cluster",
        params={
            "region": {"type": "string", "description": "Region"},
            "cluster_id": {"type": "string", "description": "Cluster ID"},
        },
        required=["region", "cluster_id"],
        build_command=lambda p: build_hcloud_command("CCE", "ShowCluster", p),
    ),
    ToolDefinition(
        name="hcloud_create_cce_cluster",
        description="Create a CCE (Kubernetes) cluster",
        params={
            "region": {"type": "string", "description": "Region"},
            "name": {"type": "string", "description": "Cluster name"},
            "flavor": {"type": "string", "description": "Cluster flavor (e.g. cce.s1.small, cce.s2.small)"},
            "vpc_id": {"type": "string", "description": "VPC ID"},
            "subnet_id": {"type": "string", "description": "Subnet ID"},
            "container_network_cidr": {"type": "string", "description": "Container network CIDR (e.g. 172.16.0.0/16)"},
            "container_network_mode": {"type": "string", "description": "Container network mode: overlay_l2, vpc-router, eni", "default": "overlay_l2"},
        },
        required=["region", "name", "flavor", "vpc_id", "subnet_id", "container_network_cidr"],
        build_command=lambda p: build_hcloud_command("CCE", "CreateCluster", p, param_mapping={
            "name": "--metadata.name",
            "flavor": "--spec.flavor",
            "vpc_id": "--spec.hostNetwork.vpc",
            "subnet_id": "--spec.hostNetwork.subnet",
            "container_network_cidr": "--spec.containerNetwork.cidr",
            "container_network_mode": "--spec.containerNetwork.mode",
        }, fixed_args={"apiVersion": "v3", "kind": "Cluster"}),
        is_destructive=True,
    ),
    ToolDefinition(
        name="hcloud_delete_cce_cluster",
        description="Delete a CCE (Kubernetes) cluster",
        params={
            "region": {"type": "string", "description": "Region"},
            "cluster_id": {"type": "string", "description": "Cluster ID"},
        },
        required=["region", "cluster_id"],
        build_command=lambda p: build_hcloud_command("CCE", "DeleteCluster", p),
        is_destructive=True,
    ),
    ToolDefinition(
        name="hcloud_list_cce_nodes",
        description="List nodes in a CCE cluster",
        params={
            "region": {"type": "string", "description": "Region"},
            "cluster_id": {"type": "string", "description": "Cluster ID"},
        },
        required=["region", "cluster_id"],
        build_command=lambda p: build_hcloud_command("CCE", "ListNodes", p),
    ),
]
