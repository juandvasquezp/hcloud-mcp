import pytest
from unittest.mock import patch, MagicMock

from src.executor import execute_command, _build_full_command
from src.config import ExecutionConfig


class TestBuildFullCommand:
    def test_help_command(self):
        config = ExecutionConfig()
        cmd = _build_full_command("--help", config)
        assert cmd[0] == "hcloud"
        assert "--help" in cmd
        assert "--cli-output=json" in cmd

    def test_service_help(self):
        config = ExecutionConfig()
        cmd = _build_full_command("IAM --help", config)
        assert cmd == ["hcloud", "IAM", "--help", "--cli-output=json"]

    def test_operation_with_params(self):
        config = ExecutionConfig()
        cmd = _build_full_command("IAM ListCustomPolicies --page=1", config)
        assert "IAM" in cmd
        assert "ListCustomPolicies" in cmd
        assert "--page=1" in cmd

    def test_no_duplicate_cli_output(self):
        config = ExecutionConfig()
        cmd = _build_full_command("IAM ListCustomPolicies --cli-output=table", config)
        cli_output_args = [a for a in cmd if a.startswith("--cli-output")]
        assert len(cli_output_args) == 1
        assert cli_output_args[0] == "--cli-output=table"

    def test_custom_binary(self):
        config = ExecutionConfig(hcloud_binary="/usr/local/bin/hcloud")
        cmd = _build_full_command("--help", config)
        assert cmd[0] == "/usr/local/bin/hcloud"


class TestExecuteCommand:
    @patch("src.executor.subprocess.run")
    def test_successful_execution(self, mock_run):
        mock_run.return_value = MagicMock(
            stdout='{"total_number": 2}',
            stderr="",
            returncode=0,
        )
        config = ExecutionConfig()
        stdout, stderr, rc = execute_command("IAM ListCustomPolicies", config)
        assert rc == 0
        assert "total_number" in stdout

    @patch("src.executor.subprocess.run")
    def test_timeout(self, mock_run):
        import subprocess
        mock_run.side_effect = subprocess.TimeoutExpired(cmd="hcloud", timeout=30)
        config = ExecutionConfig()
        stdout, stderr, rc = execute_command("IAM ListCustomPolicies", config)
        assert rc == -1
        assert "timed out" in stderr
