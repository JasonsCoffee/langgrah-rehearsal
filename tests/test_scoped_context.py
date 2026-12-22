from dataclasses import replace
import json
import pytest
from test_contracts import bundle, load
from worker_context_probe import F, FILES, PATH, RAW, UnityAdapter, digest, job, repair, workers


def test_symbol_identity():
    adapter = UnityAdapter()
    symbol = lambda data: adapter.symbol_span(PATH, data, F["symbol"], F["signature"])
    span = symbol(RAW)
    assert RAW[span.start:span.end] == RAW.splitlines()[2].strip()
    for data in (RAW + RAW, b"namespace Other { " + RAW + b"}", RAW.replace(b"int to", b"long to")):
        with pytest.raises(ValueError):
            symbol(data)


def test_selection_progression(bundle):
    from unity_coder.core.worker_context import select
    u = load(bundle).units[1]
    scope = job(bundle)
    def build(s, parent=None, reason="", **kw):
        return select(s, u, FILES, F["diagnostic"], {}, lambda t: len(t.encode()) + 1024,
                      parent=parent, reason=reason, **kw)
    sig = build(replace(scope, level="signature"))
    assert "value = missing" not in sig.prompt
    local = build(scope, sig, "diagnostic")
    assert "value = missing" in local.prompt and "field239" not in local.prompt
    wide = replace(scope, level="component")
    for args in [(wide,), (wide, sig, "skip"), (wide, local, ""), (replace(wide, base="x"), local, "why")]:
        with pytest.raises(ValueError):
            build(*args)
    component = build(wide, local, "check fields")
    assert "field239" in component.prompt and component.parent == local.digest
    assert component.cost == len(component.prompt.encode()) + 1024
    assert component.remaining == local.remaining - component.cost
    with pytest.raises(ValueError):
        build(replace(scope, level="dependencies"), component, "unapproved")
    assert F["marker"] not in component.prompt


def test_actual_transport(bundle):
    w, u, c = workers(bundle, True, reply="{}")
    with pytest.raises(ValueError):
        repair(w, u)
    assert len(c.prompts) == 1
    prompt = c.prompts[0][2]
    assert F["marker"] not in prompt and "field239" not in prompt and F["peer"] not in prompt
    for value in (F["diagnostic"], "int value;", "value = missing;", "class DinerActions",
                  digest(RAW), digest(RAW.splitlines()[2].strip()), F["signature"],
                  "compile", "affected", "frozen", "compact-v1", u.id, w.contract.sha256):
        assert value in prompt
    assert c.prompts[0][3] == F["target"]


@pytest.mark.parametrize("bad", [dict(source="0"*64), dict(contract="f"*64), dict(input_limit=1024),
    dict(authorize=lambda *a: False), dict(destination="other"), dict(diagnostic="0"*64),
    dict(unit="peer"), dict(stage="refactor"), dict(target=50001)])
def test_block_before_dispatch(bundle, bad):
    w, u, c = workers(bundle, True)
    w.scope_for = lambda *args: job(bundle, **bad)
    with pytest.raises(ValueError):
        repair(w, u)
    assert not c.prompts


def test_revocation_and_full_pins(bundle):
    uid = load(bundle).units[1].id
    w, u, c = workers(bundle, True, reply="{}", context_requirements={uid: {"rules":digest(b"whole rules")}})
    for extra in ({}, {"rules":"partial"}):
        with pytest.raises(ValueError):
            repair(w, u, FILES | extra)
    assert not c.prompts
    full = FILES | {"rules":"whole rules"}
    with pytest.raises(ValueError):
        repair(w, u, full)
    assert "whole rules" in c.prompts[0][2] and F["marker"] not in c.prompts[0][2]
    ok = [True]
    w.scope_for = lambda *a: job(bundle, authorize=lambda *a: ok[0])
    c.client.reserve_input = lambda text: ok.pop() and ok.append(False) or 4000
    with pytest.raises(ValueError):
        repair(w, u, full)
    assert len(c.prompts) == 1
