"""Cost-aware router for AI video/image generation.

Each generation request (a shot in a video, an image, a draft or a final) has a minimum
quality, a duration and a budget. Models differ in credits per second, quality score,
maximum clip length and features (e.g. lip-sync). The router picks the cheapest model that
meets every requirement, splits long shots into clips a model can handle, and estimates the
credits for a whole project before anything is generated."""
import json, math


def load_models(path):
    with open(path) as f:
        return json.load(f)


def eligible(model, req):
    if model["quality"] < req.get("min_quality", 0):
        return False
    if req.get("kind", "video") not in model["kinds"]:
        return False
    for feat in req.get("needs", []):
        if feat not in model["features"]:
            return False
    return True


def cost(model, req):
    if req.get("kind", "video") == "image":
        return model["credits_per_image"] * req.get("count", 1)
    clips = math.ceil(req["seconds"] / model["max_seconds"])
    # each clip is billed for at least min_seconds
    per_clip = [min(model["max_seconds"], req["seconds"] - i * model["max_seconds"]) for i in range(clips)]
    return sum(max(s, model.get("min_seconds", 0)) * model["credits_per_second"] for s in per_clip) * req.get("takes", 1)


def route(req, models):
    options = [(cost(m, req), -m["quality"], m["name"], m) for m in models if eligible(m, req)]
    if not options:
        return {"shot": req["shot"], "model": None, "why": "no model meets quality/features"}
    c, _, name, m = min(options)
    clips = 1 if req.get("kind") == "image" else math.ceil(req["seconds"] / m["max_seconds"])
    return {"shot": req["shot"], "model": name, "credits": round(c, 1), "clips": clips}


def plan(project, models, budget):
    rows = [route(r, models) for r in project]
    total = sum(r.get("credits", 0) for r in rows)
    naive_model = max(models, key=lambda m: m["quality"])
    naive = sum(cost(naive_model, r) for r in project if eligible(naive_model, r))
    return rows, round(total, 1), round(naive, 1), total <= budget
