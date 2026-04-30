import re

DESTRUCTIVE_PATTERNS = [
    "Delete", "Remove", "Revoke", "Detach",
    "Disassociate", "Cancel", "Force",
]


def is_destructive_command(command: str) -> bool:
    if "--help" in command:
        return False
    for pattern in DESTRUCTIVE_PATTERNS:
        if pattern in command:
            return True
    return False
