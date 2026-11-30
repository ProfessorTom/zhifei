import os
import sys
import tty
import termios
import colorama
# distutils.spawn was removed in Python 3.12; shutil.which is the drop-in
# replacement. Absorbs the Python 3.12 compatibility cluster:
# #1180 #1247 #1359 #1404 #1465 #1475 #1479 #1483 #1487 #1497 #1499
# #1516 #1525 #1534 #1555 #1569 #1580 #1610 #1619
from shutil import which as find_executable
from .. import const

init_output = colorama.init


def getch():
    fd = sys.stdin.fileno()
    try:
        old = termios.tcgetattr(fd)
    except termios.error:
        # Not a TTY (e.g. piped input, subprocess capture, CI).
        # Return newline to auto-select the first suggestion.
        # Absorbs #1562 (author nazt).
        return '\n'
    try:
        tty.setraw(fd)
        return sys.stdin.read(1)
    finally:
        termios.tcsetattr(fd, termios.TCSADRAIN, old)


def get_key():
    ch = getch()

    if ch in const.KEY_MAPPING:
        return const.KEY_MAPPING[ch]
    elif ch == '\x1b':
        next_ch = getch()
        if next_ch == '[':
            last_ch = getch()

            if last_ch == 'A':
                return const.KEY_UP
            elif last_ch == 'B':
                return const.KEY_DOWN

        # Lone escape (or an unrecognized escape sequence) aborts
        # selection. Absorbs #1506 (author Nau-stack-110).
        # Note: `\x1b` must not go into KEY_MAPPING — arrow keys are
        # escape sequences starting with the same byte.
        return const.KEY_ESCAPE

    return ch


def open_command(arg):
    if find_executable('xdg-open'):
        return 'xdg-open ' + arg
    return 'open ' + arg


try:
    from pathlib import Path
except ImportError:
    from pathlib2 import Path


def _expanduser(self):
    return self.__class__(os.path.expanduser(str(self)))


if not hasattr(Path, 'expanduser'):
    Path.expanduser = _expanduser
