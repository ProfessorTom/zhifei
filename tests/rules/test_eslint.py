import pytest
from thefuck.rules.eslint import match, get_new_command
from thefuck.types import Command


output = ("ESLint couldn't find the plugin \"eslint-plugin-mocha\". "
          "Referenced from: /path/.eslintrc.json")


@pytest.mark.parametrize('command', [
    Command('eslint src', output)])
def test_match(command):
    assert match(command)


@pytest.mark.parametrize('command', [
    Command('eslint src', ''), Command('ls', output)])
def test_not_match(command):
    assert not match(command)


@pytest.mark.parametrize('command, new_command', [
    (Command('eslint src', output), 'npm i -D eslint-plugin-mocha')])
def test_get_new_command(command, new_command):
    assert get_new_command(command) == new_command


def test_get_new_command_without_package():
    # Output contains the phrase but no quoted plugin name.
    command = Command('eslint src', "ESLint couldn't find the plugin.")
    assert get_new_command(command) == []
