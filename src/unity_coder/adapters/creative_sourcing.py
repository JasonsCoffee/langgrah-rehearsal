"""Small uncompressed sprite contract. Decode or reject before calling validate."""
from collections.abc import Callable
from dataclasses import dataclass
import struct
import subprocess
import zlib

from ..core.creative_tools import Operation


@dataclass(frozen=True)
class Icon:
    provider: str
    rights: str
    format: str
    width: int
    height: int
    slice: tuple[int, int, int, int]
    pixels: bytes


def validate(op: Operation, icon: Icon, size: tuple[int, int], rect: tuple[int, int, int, int],
             imported: Callable[[Icon], bool]) -> bytes:
    w, h = size
    x, y, a, b = rect
    if (not op.valid() or op.provider != icon.provider or icon.rights != "original"
            or icon.format != "rgba8" or (icon.width, icon.height) != size or icon.slice != rect
            or min(x, y) < 0 or min(a, b) < 1 or x+a > w or y+b > h
            or type(icon.pixels) is not bytes or len(icon.pixels) != w*h*4
            or not {0, 255}.issubset(icon.pixels[3::4]) or imported(icon) is not True):
        raise ValueError("Invalid sprite or target import")
    return icon.pixels


def generate(name: str, color: tuple[int, int, int]) -> Icon:
    """Two local, deterministic original diamond sprites for the opt-in demonstration."""
    if name == "python":
        pixels = bytes(v for y in range(64) for x in range(64)
                       for v in (*color, 255 if abs(x-32)+abs(y-32) < 30 else 0))
    elif name == "node":
        script = """
const buf=Buffer.alloc(64*64*4), rgb=process.argv.slice(1).map(Number);
for(let i=0;i<4096;i++){
  const distance=Math.abs(i%64-32)+Math.abs(Math.floor(i/64)-32);
  buf.set([...rgb, distance<30 ? 255 : 0], i*4);
}
process.stdout.write(buf);
"""
        pixels = subprocess.check_output(["node", "-e", script, *map(str, color)], timeout=10)
    else:
        raise ValueError("Unavailable generator")
    return Icon(name, "original", "rgba8", 64, 64, (0, 0, 64, 64), pixels)


def png(icon: Icon) -> bytes:
    def chunk(tag: bytes, data: bytes) -> bytes:
        return struct.pack(">I", len(data)) + tag + data + struct.pack(">I", zlib.crc32(tag+data))
    header = struct.pack(">IIBBBBB", icon.width, icon.height, 8, 6, 0, 0, 0)
    stride = icon.width * 4
    rows = b"".join(bytes(1)+icon.pixels[i:i+stride] for i in range(0, len(icon.pixels), stride))
    return (bytes.fromhex("89504e470d0a1a0a") + chunk(b"IHDR", header)
            + chunk(b"IDAT", zlib.compress(rows)) + chunk(b"IEND", b""))
