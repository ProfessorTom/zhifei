# Absorbed from upstream #1297 (author nkakonas); the original test used
# `cd`, which is a shell builtin and not in get_all_executables().
import os

import pytest

from thefuck.rules.upper_to_lower_case import match, get_new_command
from thefuck.types import Command


@pytest.mark.parametrize(
    "script, output",
    [
        ("LS", "command not found"),
        ("LS -A", "command not found"),
    ],
)
# Windows runners have neither a `ls` executable on PATH nor the POSIX
# "command not found" message, so the positive-match cases can't hold there.
@pytest.mark.skipif(os.name == 'nt',
                    reason='POSIX-only error message and PATH layout')
def test_match(script, output):
    assert match(Command(script, output))


@pytest.mark.parametrize(
    "script, output",
    [
        ("ls", ""),
        ("cd thefuck", ""),
        ("mv tests testing", ""),
        ("git add .", ""),
    ],
)
def test_not_match(script, output):
    assert not match(Command(script, output))


@pytest.mark.parametrize(
    "script, output, new_command",
    [
        ("LS", "command not found", "ls"),
        ("CAT README.MD", "command not found", "cat readme.md"),
        ("GIT ADD .", "command not found", "git add ."),
        ("MV TESTS TESTING", "command not found", "mv tests testing"),
    ],
)
def test_get_new_command(script, output, new_command):
    assert get_new_command(Command(script, output)) == new_command
