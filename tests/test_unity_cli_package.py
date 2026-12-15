"""Unity Package Manager layout and CLI entry points for isolated hosts."""
import json
from pathlib import Path
import re


def test_local_editor_package():
    root = Path("unity")
    manifest = json.loads((root / "package.json").read_bytes())
    assert manifest["dependencies"]["com.unity.pipeline"] == "1.1.0"
    seen = set()
    editor = root / "Editor"
    for item in [editor, *editor.rglob("*")]:
        if item.suffix == ".meta":
            continue
        meta = Path(str(item) + ".meta").read_text()
        guid, = re.findall(r"(?m)^guid: ([0-9a-f]{32})$", meta)
        assert guid not in seen
        seen.add(guid)
    for asm in editor.rglob("*.asmdef"):
        data = json.loads(asm.read_bytes())
        assert data["includePlatforms"] == ["Editor"]
    source = (editor / "CLI/VerificationCommands.cs").read_text()
    assert "UnityCoderVerifier.Begin(ticket)" in source
    assert "UnityCoderVerifier.Capabilities()" in source
    assert "CliGroupCommand" in source and "UnityOperator" not in source
