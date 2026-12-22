import pytest

from production_fixture import Rules, fixture, registry, setup, specialist
from test_game_design import model


def test_specialist_resolution():
    reg = registry()
    request = fixture("policy")
    assert set(reg.resolve(request)) == {"planner", "worker", "verifier"}
    for role in ("worker", "planner", "verifier"):
        reg.register(specialist(role, "another"))
    reg.register(specialist("worker"))
    with pytest.raises(ValueError):
        reg.resolve(request)
    assert reg.resolve(dict(request, discipline="another"))["worker"].version == "1"
    for field in ("operation", "format", "version", "hook"):
        with pytest.raises(ValueError):
            reg.resolve(dict(request, discipline="another", **{field: "unknown"}))


def graph(root, mutate=lambda _: None):
    from unity_coder.core.production_graph import build_graph

    store, context = setup(root)
    data = fixture("journeys")
    mutate(data)
    return build_graph(model(store), data, context, Rules(True))


def test_journey_shared(tmp_path):
    plan = graph(tmp_path)
    assert set(plan["journeys"]) == {"play", "bonus"}
    assert [k for k, v in plan["units"].items() if "A" in v["needs"]] == ["B", "C"]
    assert plan["critical"] == ["F", "G"]
    assert any({"E", "F"} <= set(group) for group in plan["frontiers"])
    assert set(plan["units"]["G"]["needs"]) == set("BCDEF")


@pytest.mark.parametrize("case", ["orphan", "excluded", "task", "cycle", "bounds", "alias",
                                  "scene", "type", "escape", "owner"])
def test_journey_denials(tmp_path, case):
    def mutate(plan):
        units = plan["units"]
        if case == "orphan":
            del units["G"]["needs"]["E"]
        elif case == "excluded":
            plan["journeys"]["ads"] = plan["journeys"]["play"]
        elif case == "task":
            plan["journeys"]["play"]["task"] = "demo:404"
        elif case == "cycle":
            units["A"]["needs"]["G"] = "asset:scene"
        elif case == "bounds":
            units["F"]["bounds"] = [10, 20]
        elif case == "alias":
            units["F"]["path"] = "Runtime/e.txt"
        elif case == "scene":
            units["F"]["provides"] = units["G"]["needs"]["F"] = "asset:scene"
        elif case == "type":
            units["B"]["needs"]["A"] = "behavior:portrait"
        elif case == "escape":
            units["B"]["path"] = "Runtime/../outside"
        else:
            units["B"]["scope"] = "test"

    with pytest.raises(ValueError):
        graph(tmp_path, mutate)
