# Exercise the installer's shell setup without installing packages or services.
# Source its helper into Bash and operate on temporary student home directories.
# Cover fresh installs, migration from repeated old installs, and repeated setup.
# Interactive shells use stand-ins for host/network status commands to trace calls.
# Real Bash startup verifies that remote commands get PATH without login output.
"""Behavioral regression tests for the managed E11 shell startup."""

import os
import subprocess
from pathlib import Path

import pytest

INSTALLER = Path(__file__).resolve().parents[3] / "etc/install-e11"
HOOK = 'source "$HOME/.bashrc.e11"'
PERSONAL = '# Personal settings\ncase $- in *i*) ;; *) return ;; esac\nexport EDITOR=vi\n'
LEGACY = '''export PATH="$HOME/.local/bin:$PATH"
e11 version
e11 access check
free -h|grep -v Swap
systemctl status -n 0 --no-pager 'lab*'
alias cp="cp -i"
alias mv="mv -i"
alias rm="rm -i"
'''


def install_startup(directory):
    subprocess.run(
        ["bash", "-euc", 'source "$1"; install_bashrc', "installer-test", str(INSTALLER)],
        env={**os.environ, "HOME": str(directory)}, check=True,
    )


@pytest.mark.parametrize("initial", [None, "", PERSONAL, PERSONAL + LEGACY * 2, HOOK + "\n" + PERSONAL])
def test_startup_install_is_idempotent_and_preserves_personal_settings(tmp_path, initial):
    directory = tmp_path / "student home"
    directory.mkdir()
    bashrc = directory / ".bashrc"
    if initial is not None:
        bashrc.write_text(initial)
    install_startup(directory)
    first_bashrc = bashrc.read_text()
    first_startup = (directory / ".bashrc.e11").read_text()
    # The managed file is refreshed rather than left stale after an update.
    (directory / ".bashrc.e11").write_text("outdated startup\n")
    install_startup(directory)
    assert bashrc.read_text() == first_bashrc
    assert (directory / ".bashrc.e11").read_text() == first_startup
    assert first_bashrc.count(HOOK) == 1
    assert all(line not in first_bashrc.splitlines() for line in LEGACY.splitlines())
    if initial and PERSONAL in initial:
        assert PERSONAL in first_bashrc


def test_interactive_startup_runs_each_status_command_once(tmp_path):
    (tmp_path / ".bashrc").write_text(PERSONAL + LEGACY * 2)
    install_startup(tmp_path)
    install_startup(tmp_path)
    # These commands require the student's EC2 environment; trace their invocations.
    result = subprocess.run(
        ["bash", "--noprofile", "--norc", "-ic", '''
e11() { printf 'e11 %s\\n' "$*"; }
free() { printf 'free %s\\n' "$*"; }
systemctl() { printf 'systemctl %s\\n' "$*"; }
source "$HOME/.bashrc"
alias cp mv rm
'''], env={**os.environ, "HOME": str(tmp_path)},
        capture_output=True, text=True, check=True,
    )
    assert result.stdout.splitlines() == [
        "e11 version", "e11 access check", "free -h",
        "systemctl status -n 0 --no-pager lab*",
        "alias cp='cp -i'", "alias mv='mv -i'", "alias rm='rm -i'",
    ]


def test_noninteractive_startup_sets_path_without_status_output(tmp_path):
    (tmp_path / ".bashrc").write_text(PERSONAL + LEGACY * 2)
    install_startup(tmp_path)
    result = subprocess.run(
        ["bash", "--noprofile", "--norc", "-euc", '''
source "$HOME/.bashrc"
first_path=$PATH
source "$HOME/.bashrc"
test "$PATH" = "$first_path"
case ":$PATH:" in *":$HOME/.local/bin:"*) ;; *) exit 1 ;; esac
'''], env={**os.environ, "HOME": str(tmp_path)},
        capture_output=True, text=True, check=True,
    )
    assert result.stdout == ""
    assert result.stderr == ""
