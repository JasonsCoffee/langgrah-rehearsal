"""Synthetic inventory and offline host doubles. No framework imports at collection."""
from dataclasses import replace
from hashlib import sha256
from types import SimpleNamespace

import pytest


def digest(value):
    return sha256(value.encode()).hexdigest()


@pytest.fixture
def library(tmp_path):
    from scheduling_fixture import Host
    from unity_coder.adapters.unity import UnityAdapter

    game = tmp_path / "game"
    game.mkdir()
    names = "model texture material prefab scene reference dynamic icon restricted variant broken".split()
    for name in names:
        (game / name).write_bytes(b"model" if name == "restricted" else name.encode())
    def hashes():
        return {p.name: sha256(p.read_bytes()).hexdigest() for p in game.iterdir()}

    host = Host(tmp_path / "pool")
    sequence = 0

    def revision():
        return ("synthetic-host", sequence)

    class Decisions(set):
        """Fixture transitions use add and remove, including revoke then restore."""
        def add(self, item):
            nonlocal sequence
            if item not in self:
                super().add(item)
                sequence += 1

        def remove(self, item):
            nonlocal sequence
            super().remove(item)
            sequence += 1

    f = SimpleNamespace(root=tmp_path, game=game, original=hashes(), hashes=hashes,
                        rules=UnityAdapter(), host=host, rendered=[], denied=Decisions(),
                        requests=[], packets=[], generated=[], sent=[], held=Decisions(), interrupt=False)

    def permit(req):
        f.requests.append(req)
        return (req.unit not in f.denied and req.destination not in f.denied
                and req.destination in ("local", "judge"))

    def render(kind, members, view):
        f.rendered.append((kind, tuple(a.id for a in members), view))
        if f.interrupt:
            raise InterruptedError
        return (kind + "|" + "|".join(a.id + ":" + a.revision for a in members)).encode()

    def index(scope="draft", base=tmp_path):
        from unity_coder.core.asset_index import AssetIndex
        return AssetIndex(base, ("game", scope, "artist"), f.rules)

    def assets():
        from unity_coder.core.asset_index import Asset
        rows = {}
        for name in names:
            rows[name] = Asset(id=name, native=digest(name)[:32], path=name,
                               content=f.original[name], imported=digest("import"),
                               kind=name, target="desktop", provenance="licensed",
                               rights=("reuse", "preview", "review", "adapt"), approved=True,
                               metadata=(("format", "fixture"),))
        for child, parent in (("material", "texture"), ("prefab", "material"),
                              ("scene", "prefab"), ("reference", "scene")):
            rows[child] = replace(rows[child], needs=((parent, rows[parent].revision),))
        rows["model"] = replace(rows["model"], lineage=("source-v1", "export-v2"))
        rows["dynamic"] = replace(rows["dynamic"], uncertain=("runtime-slot",))
        rows["restricted"] = replace(rows["restricted"], kind="model", rights=())
        rows["variant"] = replace(rows["variant"], kind="model", target="mobile")
        rows["broken"] = replace(rows["broken"], kind="model", needs=(("missing", digest("tex")),))
        return rows

    def open_host(rows=None, scope="draft", *, authorization_revision=revision):
        from unity_coder.production_assets import Library
        idx = index(scope)
        data = assets() if rows is None else rows
        gen = idx.update(data.values())
        return Library(idx, gen, permit, lambda a: a.id not in f.held,
                       host.schedule(), render, lambda req, data: f.packets.append((req, data)) or True,
                       authorization_revision=authorization_revision)

    f.index, f.assets, f.open = index, assets, open_host
    return f


def test_fixture(library):
    f = library
    assert f.original == f.hashes() and len(f.original) == 11
    assert f.original["model"] == f.original["restricted"]
    assert not (f.rendered or f.generated or f.sent or f.requests or f.packets)
    assert not f.host.pool.used()
