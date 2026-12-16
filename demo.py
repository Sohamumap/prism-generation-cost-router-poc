import json
from router import load_models, plan
models = load_models("data/models.json")
rows, total, naive, ok = plan(json.load(open("data/project.json")), models, budget=700)
for r in rows:
    print(f"{r['shot']:24} -> {r['model']:13} {r['credits']:7.1f} credits  ({r['clips']} clip(s) per take)")
print(f"\nRouted total: {total} credits   Everything on the best model: {naive} credits")
print(f"Saving: {100 * (1 - total / naive):.0f}%   Within 700-credit budget: {ok}")
