from thefuck.shells import shell
from thefuck.specific.git import git_support


@git_support
def match(command):
    # catches "Please commit or stash them" and "Please, commit your changes or
    # stash them before you can switch branches."
    return 'or stash them' in command.output


@git_support
def get_new_command(command):
    # Use the actual invoked command (e.g. `hub` or a wrapped alias)
    # instead of a hardcoded `git`.
    # Absorbs #1101 (author soraxas).
    formatme = shell.and_('{} stash'.format(command.script_parts[0]), '{}')
    return formatme.format(command.script)
