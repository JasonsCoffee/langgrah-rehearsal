"""Run small WebAssembly transforms with no WASI or host imports."""
import base64
import json
import shutil
import subprocess

CONTROLS = {"file", "process", "network", "time", "memory"}


def route(native: bool, controls: set[str] | None) -> str:
    if native:
        return "native"
    return "isolated" if controls and CONTROLS <= controls else "blocked"


def export(status: str, data: bytes, length: int) -> bytes:
    if status != "ok" or len(data) != length or not 0 < length <= 65536:
        raise ValueError("No verified transform output")
    return data


# Validate the binary with the engine first. Permit one fixed memory page,
# no tables, no start/data sections and no imported capabilities.
_HOST = """
const [code, input] = JSON.parse(require("fs").readFileSync(0, "utf8"));
const raw = Buffer.from(code, "base64");
const mod = new WebAssembly.Module(raw);
if (WebAssembly.Module.imports(mod).length) throw Error("denied import");
let i=8, memory=false;
while (i < raw.length) {
    const id=raw[i++], n=raw[i++];
    if (n>=128 || ![1,3,5,7,10].includes(id)) throw Error("unsupported section");
    if (id===5) {
        if (raw.subarray(i,i+n).toString("hex")!=="01010101") throw Error("memory cap");
        memory=true;
    }
    i+=n;
}
if (!memory) throw Error("no memory");
const guest = new WebAssembly.Instance(mod, {}).exports;
const bytes = Buffer.from(input,"base64");
const view = new Uint8Array(guest.memory.buffer);
view.set(bytes);
const length = guest.transform(bytes.length);
if (length !== bytes.length) throw Error("invalid length");
process.stdout.write(view.subarray(0,length));
"""


def execute(module: bytes, data: bytes, *, seconds: int = 2, native: bool = False) -> bytes:
    node = shutil.which("node")
    if (route(native, CONTROLS if node else None) != "isolated" or not node
            or not 0 < len(module) <= 4096 or not 0 < len(data) <= 65536
            or type(seconds) is not int or not 1 <= seconds <= 10):
        raise ValueError("Custom execution unavailable or outside limits")
    payload = json.dumps([base64.b64encode(x).decode() for x in (module, data)]).encode()
    result = subprocess.run([node, "--max-old-space-size=32", "-e", _HOST], input=payload,
                            capture_output=True, timeout=seconds)
    if result.returncode:
        raise ValueError("Transform denied or failed")
    return export("ok", result.stdout, len(data))
