from .registry import ToolDefinition, build_hcloud_command

TOOLS: list[ToolDefinition] = [
    ToolDefinition(
        name="hcloud_list_load_balancers",
        description="List ELB load balancers",
        params={
            "region": {"type": "string", "description": "Region"},
            "limit": {"type": "integer", "description": "Max results"},
        },
        required=["region"],
        build_command=lambda p: build_hcloud_command("ELB", "ListLoadBalancers/v3", p),
    ),
    ToolDefinition(
        name="hcloud_show_load_balancer",
        description="Get details of a specific load balancer",
        params={
            "region": {"type": "string", "description": "Region"},
            "loadbalancer_id": {"type": "string", "description": "Load balancer ID"},
        },
        required=["region", "loadbalancer_id"],
        build_command=lambda p: build_hcloud_command("ELB", "ShowLoadBalancer/v3", p),
    ),
    ToolDefinition(
        name="hcloud_create_load_balancer",
        description="Create an ELB load balancer",
        params={
            "region": {"type": "string", "description": "Region"},
            "name": {"type": "string", "description": "Load balancer name"},
            "vpc_id": {"type": "string", "description": "VPC ID"},
            "subnet_id": {"type": "string", "description": "Subnet ID"},
            "availability_zone": {"type": "string", "description": "Availability zone"},
        },
        required=["region", "name", "vpc_id", "availability_zone"],
        build_command=lambda p: build_hcloud_command("ELB", "CreateLoadBalancer/v3", p, param_mapping={
            "name": "--loadbalancer.name",
            "vpc_id": "--loadbalancer.vpc_id",
            "subnet_id": "--loadbalancer.vip_subnet_cidr_id",
            "availability_zone": "--loadbalancer.availability_zone_list.1",
        }),
        is_destructive=True,
    ),
    ToolDefinition(
        name="hcloud_delete_load_balancer",
        description="Delete an ELB load balancer",
        params={
            "region": {"type": "string", "description": "Region"},
            "loadbalancer_id": {"type": "string", "description": "Load balancer ID"},
        },
        required=["region", "loadbalancer_id"],
        build_command=lambda p: build_hcloud_command("ELB", "DeleteLoadBalancer/v3", p),
        is_destructive=True,
    ),
    ToolDefinition(
        name="hcloud_list_listeners",
        description="List ELB listeners",
        params={
            "region": {"type": "string", "description": "Region"},
            "loadbalancer_id": {"type": "string", "description": "Filter by load balancer ID"},
            "limit": {"type": "integer", "description": "Max results"},
        },
        required=["region"],
        build_command=lambda p: build_hcloud_command("ELB", "ListListeners/v3", p),
    ),
    ToolDefinition(
        name="hcloud_create_listener",
        description="Create an ELB listener",
        params={
            "region": {"type": "string", "description": "Region"},
            "loadbalancer_id": {"type": "string", "description": "Load balancer ID to attach to"},
            "name": {"type": "string", "description": "Listener name"},
            "protocol": {"type": "string", "description": "Protocol: TCP, UDP, HTTP, HTTPS, QUIC, TLS"},
            "protocol_port": {"type": "integer", "description": "Port number"},
        },
        required=["region", "loadbalancer_id", "name", "protocol", "protocol_port"],
        build_command=lambda p: build_hcloud_command("ELB", "CreateListener/v3", p, param_mapping={
            "loadbalancer_id": "--listener.loadbalancer_id",
            "name": "--listener.name",
            "protocol": "--listener.protocol",
            "protocol_port": "--listener.protocol_port",
        }),
        is_destructive=True,
    ),
    ToolDefinition(
        name="hcloud_delete_listener",
        description="Delete an ELB listener",
        params={
            "region": {"type": "string", "description": "Region"},
            "listener_id": {"type": "string", "description": "Listener ID"},
        },
        required=["region", "listener_id"],
        build_command=lambda p: build_hcloud_command("ELB", "DeleteListener/v3", p),
        is_destructive=True,
    ),
    ToolDefinition(
        name="hcloud_list_pools",
        description="List ELB backend server groups (pools)",
        params={
            "region": {"type": "string", "description": "Region"},
            "limit": {"type": "integer", "description": "Max results"},
        },
        required=["region"],
        build_command=lambda p: build_hcloud_command("ELB", "ListPools/v3", p),
    ),
    ToolDefinition(
        name="hcloud_create_pool",
        description="Create an ELB backend server group (pool)",
        params={
            "region": {"type": "string", "description": "Region"},
            "listener_id": {"type": "string", "description": "Listener ID to attach to"},
            "name": {"type": "string", "description": "Pool name"},
            "protocol": {"type": "string", "description": "Protocol: TCP, UDP, HTTP, HTTPS, QUIC, TLS"},
            "lb_algorithm": {"type": "string", "description": "Algorithm: ROUND_ROBIN, LEAST_CONNECTIONS, SOURCE_IP"},
        },
        required=["region", "listener_id", "name", "protocol", "lb_algorithm"],
        build_command=lambda p: build_hcloud_command("ELB", "CreatePool/v3", p, param_mapping={
            "listener_id": "--pool.listener_id",
            "name": "--pool.name",
            "protocol": "--pool.protocol",
            "lb_algorithm": "--pool.lb_algorithm",
        }),
        is_destructive=True,
    ),
]
