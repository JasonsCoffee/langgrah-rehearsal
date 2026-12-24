"""Isolated local Blender study. The host supplies a reviewed tool and script."""
import json
from pathlib import Path
import shutil
import subprocess

from unity_coder.core.character_preview import compare, manifest, reopen


def prepare(tool: Path, script: Path, fixture: Path, root: Path) -> dict[str, str]:
    root.mkdir()
    shutil.copyfile(script, root/"construct.py")
    shutil.copyfile(fixture, root/"profile.json")
    pins = manifest(root, ["construct.py", "profile.json"])

    def run(folder: Path, mode: str) -> None:
        if not reopen(folder, pins):
            raise ValueError("Source changed")
        with (folder/"blender.log").open("xb") as out:
            subprocess.run([tool, "-b", "--factory-startup", "--disable-autoexec",
                            "--python-exit-code", "1", "--python", folder/"construct.py",
                            "--", mode, folder], stdout=out, stderr=subprocess.STDOUT,
                           check=True, timeout=180)

    run(root, "create")
    pins.update(manifest(root, ["Pip.blend", "palette.png", "model.json"]))
    other = root/"relocated"
    other.mkdir()
    for name in pins:
        shutil.copyfile(root/name, other/name)
    run(other, "inspect")
    source = json.loads((other/"reopened.json").read_bytes())
    model = json.loads((root/"model.json").read_bytes())
    if (not reopen(root, pins) or not reopen(other, pins) or source != model
            or compare(source, model, json.loads(fixture.read_bytes()))
            or model["texture"] != pins["palette.png"]):
        raise ValueError("Source and export disagree")
    pins.update(manifest(root, ["relocated/reopened.json"]))
    return pins
