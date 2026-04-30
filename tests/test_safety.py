from src.safety import is_destructive_command


def test_help_is_not_destructive():
    assert is_destructive_command("--help") is False
    assert is_destructive_command("IAM --help") is False
    assert is_destructive_command("IAM DeleteCustomPolicy --help") is False


def test_read_operations_not_destructive():
    assert is_destructive_command("IAM ListCustomPolicies") is False
    assert is_destructive_command("ECS NovaListServers") is False
    assert is_destructive_command("VPC ListVpcs") is False


def test_delete_is_destructive():
    assert is_destructive_command("IAM DeleteCustomPolicy --role_id=abc") is True


def test_detach_is_destructive():
    assert is_destructive_command("IAM DetachUserPolicyV5 --policy_id=abc") is True


def test_revoke_is_destructive():
    assert is_destructive_command("IAM RevokeRoleFromUserOnEnterpriseProject") is True


def test_create_is_not_destructive():
    assert is_destructive_command("IAM CreateCloudServiceCustomPolicy") is False


def test_force_is_destructive():
    assert is_destructive_command("ECS ForceDelete") is True
