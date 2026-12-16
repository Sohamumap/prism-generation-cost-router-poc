from router import load_models, route, cost, plan
M = load_models("data/models.json")
by = {m["name"]: m for m in M}

def test_cheapest_eligible():
    assert route({"shot": "s", "kind": "video", "seconds": 10, "min_quality": 2}, M)["model"] == "draft-fast"

def test_feature_requirement():
    assert route({"shot": "s", "kind": "video", "seconds": 10, "min_quality": 1, "needs": ["lip_sync"]}, M)["model"] == "talking-head"

def test_clip_split_and_minimum_billing():
    # 7 s on a 6 s model -> clips of 6 s and 1 s, second billed at 3 s minimum
    assert cost(by["cinema-pro"], {"kind": "video", "seconds": 7}) == (6 + 3) * 12

def test_no_model():
    assert route({"shot": "s", "kind": "video", "seconds": 5, "min_quality": 9}, M)["model"] is None

def test_plan_saves_money():
    import json
    rows, total, naive, ok = plan(json.load(open("data/project.json")), M, 10_000)
    assert total < naive and ok
