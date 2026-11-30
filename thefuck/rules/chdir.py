import re

from thefuck.specific.sudo import sudo_support
from thefuck.utils import for_app


@sudo_support
@for_app('chdir')
def match(command):
    return (
        command.script.startswith('chdir') and any((
            'cannot find the path' in command.output.lower(),
            'cannot find path' in command.output.lower(),
            'can\'t cd to' in command.output.lower()
        )))


@sudo_support
def get_new_command(command):
    # Absorbs #1186 (author ICalhoun). The original PR matched
    # `^chdir(.*)` and kept the leading space in the captured group,
    # producing a double space; we split on whitespace instead.
    return re.sub(r'^chdir\s+(.*)', r'mkdir -p \1; chdir \1', command.script)
