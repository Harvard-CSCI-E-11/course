import tempfile
import os
import subprocess
import sys
from os.path import dirname,abspath,join
from pathlib import Path

PARENT_DIR = dirname(dirname(abspath(__file__)))

sys.path.append(PARENT_DIR)

import unsmash                  # noqa: E402 F401

INFILE="""
My host is smashedemail.csci-e-11.org
My host is also smashedemail-lab3.csci-e-11.org
"""

EMAIL="student@fas.harvard.edu"

OUTFILE="""
My host is studentfas.csci-e-11.org
My host is also studentfas-lab3.csci-e-11.org
"""

def test_config_location(tmp_path):
    target = tmp_path / "sample"
    target.write_text(INFILE)
    env = dict(os.environ, HOME=str(tmp_path))
    env.pop("COURSE_ROOT", None)
    command = [sys.executable, unsmash.__file__, str(target)]
    missing = subprocess.run(command, env=env, capture_output=True, text=True, check=False)
    config = tmp_path / "course" / unsmash.CONF_FILENAME
    assert missing.returncode == 1 and f"Please create the file {config}" in missing.stderr
    assert target.read_text() == INFILE
    config.parent.mkdir()
    config.write_bytes((Path(PARENT_DIR) / "csci-e-11-config-template.toml").read_bytes())
    subprocess.run(command, env=env, check=True)
    assert target.read_text() == OUTFILE
    env["COURSE_ROOT"] = str(tmp_path)
    (tmp_path / unsmash.CONF_FILENAME).write_text('[general]\nemail = "other@example.org"\n')
    subprocess.run(command, env=env, check=True)
    assert target.read_text() == OUTFILE.replace("studentfas", "otherexample")


def test_unsmash():
    smashed_email = unsmash.make_smashed_email(EMAIL)
    assert  smashed_email == "studentfas"
    with tempfile.TemporaryDirectory() as td:
        with open( join(td,"infile"), 'w') as infile:
            infile.write(INFILE)

        unsmash.transform_file(join(td,"infile"), smashed_email)
        with open( join(td,"infile"), 'r') as outfile:
            buf = outfile.read()

        assert OUTFILE == buf
