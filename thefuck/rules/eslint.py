import os
import re

from thefuck.utils import for_app

eslint_regex = re.compile("ESLint couldn't find the plugin \"([^\"]+)\"")


@for_app('eslint')
def match(command):
    # Absorbs #1323 (author nopeless).
    return "ESLint couldn't find the plugin" in command.output


def _get_node_package_manager_install_dev():
    if os.path.exists("yarn.lock"):
        return "yarn add --dev"
    return "npm i -D"


def get_new_command(command):
    matched = eslint_regex.search(command.output)
    if not matched:
        return []

    package = matched.group(1)
    return '{} {}'.format(_get_node_package_manager_install_dev(), package)
