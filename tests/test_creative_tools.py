from dataclasses import replace
import pytest
from asset_fixture import library


def operation():
    from unity_coder.core.creative_tools import Operation
    return Operation("icon", "generate", "project", "candidate", "snapshot", "env",
                     "input", "output", "mint", "first", "local", 1)


def test_effect_boundary(library):
    from unity_coder.creative_tools import perform
    from unity_coder.core.authority import Denied
    lib = library.open()
    events = []
    def account(op, event):
        events.append(event)
        return True
    def change():
        library.denied.add("icon")
        library.denied.remove("icon")
        return b"image"
    with pytest.raises(Denied):
        perform(lib, operation(), account, change)
    assert events == ["reserve", "settle"]
    assert not library.host.pool.used()
    with pytest.raises(Denied):
        perform(lib, replace(operation(), destination="private"), account, change)
    assert len(events) == 2


def test_budget_and_interrupt(library):
    from unity_coder.creative_tools import perform
    from unity_coder.core.authority import Denied
    lib = library.open()
    events = []
    def account(op, event):
        events.append(event)
        return events.count("reserve") <= 1
    def stop():
        raise InterruptedError
    with pytest.raises(InterruptedError):
        perform(lib, operation(), account, stop)
    assert events == ["reserve", "unknown"]
    with pytest.raises(Denied):
        perform(lib, operation(), account, lambda: pytest.fail("replay"))
    assert events.count("unknown") == 1
