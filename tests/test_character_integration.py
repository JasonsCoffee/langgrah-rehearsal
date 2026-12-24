from hashlib import sha256
from importlib.util import find_spec

import pytest
from test_production_artifacts import component, registry
from unity_coder.core.resource_admission import Deferred, Pool


def setup_scene(tmp_path):
    reg = registry(tmp_path)
    reg.initialize()
    rig = reg.publish(component("rig", b"rig"), b"rig")
    bundle = reg.publish(component("bundle", b"data", rig), b"data")
    return reg, Pool(tmp_path, lambda: {"slots": 2}, {}), rig, bundle


def test_missing_replacement_authority(tmp_path):
    reg, pool, _, bundle = setup_scene(tmp_path)
    effects = []
    def write(item, data):
        effects.append(data)
        return data
    with pytest.raises(ValueError):
        if find_spec("unity_coder.character_integration"):
            from unity_coder.character_integration import integrate
            integrate(reg, pool, "scene", bundle, lambda _: False, write, bool)
        else:
            # A current component alone does not establish replacement authority.
            reg.use(bundle, "integrator", write)
    assert not effects


def test_exclusive_writer_and_stale_dependency(tmp_path):
    from unity_coder.character_integration import integrate
    reg, pool, rig, bundle = setup_scene(tmp_path)
    def run(write):
        return integrate(reg, pool, "scene", bundle, lambda pin: pin == bundle, write, bool)
    def forbidden(*_):
        pytest.fail("second writer")
    def write(item, data):
        with pytest.raises(Deferred):
            run(forbidden)
        return data + b"scene"
    assert run(write) == sha256(b"datascene").hexdigest()
    reg.publish(component("rig", b"new"), b"new", previous=rig)
    with pytest.raises(ValueError):
        run(forbidden)


def test_interruption_retains_claim(tmp_path):
    from unity_coder.character_integration import integrate
    reg, pool, _, bundle = setup_scene(tmp_path)
    def crash(*_):
        raise InterruptedError
    with pytest.raises(InterruptedError):
        integrate(reg, pool, "scene", bundle, lambda _: True, crash, bool)
    assert pool.used().get("slots") == 1
