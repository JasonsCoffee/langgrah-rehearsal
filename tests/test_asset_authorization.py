"""Deterministic W1 interleavings on the offline asset host."""
import pytest

from asset_fixture import library
from unity_coder.core.authority import Denied


def test_revoke_leader_during_ranking(library):
    f = library
    a = f.open()
    permit = a.permit

    def ranking(req):
        if req.unit == "variant" and req.operation == "adapt":
            f.denied.add("model")
        return permit(req)

    a.permit = ranking
    with pytest.raises(Denied):
        result = a.select("model", "desktop")
        pytest.fail(f"stale ranking returned {result}")
    assert "model" in f.denied and a.stats.denials == 1
    assert "model" not in str(a.audit)
    assert a.select("model", "desktop").id == "variant"
    assert not (f.rendered or f.sent or f.generated)


def test_revoke_first_on_final_warm_sheet_check(library):
    f = library
    a = f.open()
    ids = ("model", "icon")
    original = a.preview("sheet", ids)
    permit = a.permit
    checks = []

    def last(req):
        checks.append(req.unit)
        if req.unit == "icon" and checks.count("icon") == 3:
            f.denied.add("model")
        return permit(req)

    a.permit = last
    with pytest.raises(Denied):
        result = a.preview("sheet", ids)
        pytest.fail(f"stale sheet returned, unchanged={original == result}")
    assert "model" in f.denied and a.stats.denials == 1
    assert a.stats.hits == 0 and len(f.rendered) == 1
    assert not (f.packets or f.sent or f.host.pool.used())
    f.denied.remove("model")
    assert a.preview("sheet", ids) == original
    assert a.stats.hits == 1 and len(f.rendered) == 1



def test_search_restore_does_not_reuse_earlier_permission(library):
    f = library
    a = f.open()
    permit = a.permit

    def change(req):
        if req.unit == "variant":
            f.denied.add("model")
            f.denied.remove("model")
        return permit(req)

    a.permit = change
    with pytest.raises(Denied):
        a.search("")
    assert a.stats.denials == 1 and not f.denied and not f.rendered
    a.permit = permit
    assert "model" in a.search("model")


@pytest.mark.parametrize("kind", ["detail", "native"])
def test_dependency_withdrawn_during_render(library, kind):
    f = library
    a = f.open()
    render = a.previews.render

    def change(*args):
        data = render(*args)
        f.held.add("texture")
        f.held.remove("texture")
        return data

    a.previews.render = change
    with pytest.raises(Denied):
        a.preview(kind, ("material",))
    assert a.stats.renders == len(f.rendered) == 1
    assert a.stats.denials == 1 and not f.host.pool.used()
    assert not list(f.root.rglob("*.bin")) and not f.packets
    a.previews.render = render
    assert a.preview(kind, ("icon",)).data
    assert f.hashes() == f.original


def test_publication_changes_while_checking_alternative(library):
    f = library
    a = f.open()
    current = a.current

    def change(asset):
        if asset.id == "variant":
            f.held.add("model")
        return current(asset)

    a.current = change
    with pytest.raises(Denied):
        a.select("model", "desktop")
    assert a.select("model", "desktop").id == "variant"


@pytest.mark.parametrize("where", ["permit", "disclose"])
def test_recipient_revoked_during_packet_check(library, where):
    f = library
    a = f.open()
    a.preview("detail", ("model",))
    original = getattr(a, where)

    def change(req, *args):
        allowed = original(req, *args)
        if req.operation == "review" and req.unit != "model":
            f.denied.add(req.destination)
        return allowed

    setattr(a, where, change)
    with pytest.raises(Denied):
        a.review(("model",), "judge")
    assert "judge" in f.denied
    assert len(f.packets) == int(where == "disclose")
    assert a.stats.denials == 1 and len(f.rendered) == 1 and not f.sent
    assert "judge" not in str(a.audit) and "model" not in str(a.audit)
    assert a.preview("detail", ("model",)).data and len(f.rendered) == 1


def failing_reader():
    raise RuntimeError("private-policy-value")


@pytest.mark.parametrize("reader", [None, lambda: None, lambda: ("", 1), lambda: ("tenant", True),
                                    lambda: ("tenant", -1), lambda: ["tenant", 0], failing_reader])
def test_reader_unavailable_at_entry(library, reader):
    f = library
    a = f.open(authorization_revision=reader)
    for op in (lambda: a.search(""), lambda: a.select("model", "desktop"),
               lambda: a.preview("detail", ("model",)), lambda: a.review(("icon",), "judge")):
        with pytest.raises(Denied) as error:
            op()
        assert "private-policy-value" not in str(error.value)
    assert a.stats.denials == 4 and len(a.audit) == 4
    assert "private-policy-value" not in str(a.audit)
    assert not (f.requests or f.packets or f.rendered or f.sent)


def test_reader_fails_after_first_decision(library):
    f = library
    a = f.open(authorization_revision=lambda: failing_reader() if f.requests else ("test", 1))
    with pytest.raises(Denied):
        a.review(("model",), "judge")
    assert f.requests and not (f.packets or f.rendered or f.host.pool.used())
    assert a.stats.denials == 1


def test_request_local_revision_survives_nested_call(library):
    f = library
    a = f.open()
    permit = a.permit
    inner = []

    def nested(req):
        if req.operation == "adapt":
            f.denied.add("model")
            inner.append(a.search("icon"))
        return permit(req)

    a.permit = nested
    with pytest.raises(Denied):
        a.select("model", "desktop")
    assert len(inner) == 1 and "icon" in inner[0]


def test_renderer_interruption_keeps_claim(library):
    f = library
    a = f.open()
    f.interrupt = True
    with pytest.raises(InterruptedError):
        a.preview("detail", ("model",))
    assert f.host.pool.used() and len(f.rendered) == 1 and not f.packets
