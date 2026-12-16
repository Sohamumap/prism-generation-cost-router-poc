# Cost-aware router for AI video and image generation

**An independent proof of concept for Prism, built by Soham Umap ([Narrator Systems](https://narrator.systems)).**

> I am not affiliated with Prism. I read your public site and launch post, worked out a problem I think you are likely to face as you grow, and built a small working answer to it. Everything here runs on made-up sample data. Nothing comes from your systems.

## What I understand you do

Prism gives creators one place to generate and edit AI video and images across many models, paid with credits.

## The problem I think you face

Creators default to the best model for every shot, including storyboard frames and previz cuts that nobody will see, so credits run out halfway through a project. Each model has its own price per second, clip length limit, minimum billing and features like lip-sync, and working out the cheapest valid choice for every shot by hand isn't realistic.

## What this proof of concept does

- Keeps a small catalogue of models with quality, credits per second or per image, maximum clip length, minimum billed seconds and features.
- For each shot, filters models by minimum quality, kind (video or image) and required features such as lip-sync or camera control.
- Prices every eligible model, including splitting long shots into clips and charging the minimum per clip, and picks the cheapest.
- Estimates the whole project before generating anything and compares it with using the top model everywhere, and with the budget.

## How it works

```mermaid
flowchart TD
    P[Project: list of shots] --> S[For each shot]
    S --> F{Model meets quality, kind and features?}
    F -->|no| X[Skip model]
    F -->|yes| C[Price it: clips x billed seconds x takes]
    C --> M[Pick cheapest valid model]
    M --> T[Add to project estimate]
    T --> B{Total within budget?}
    B -->|yes| G[Generate]
    B -->|no| W[Warn before spending credits]
```

## Architecture

```mermaid
flowchart LR
    UI[Creator's project] --> R[router.plan]
    CAT[(Model catalogue + prices)] --> R
    R --> EST[Credit estimate]
    R --> Q[Generation queue per model]
    Q --> API[Model providers]
```

## Run it

Needs Python 3.10 or newer. No other packages are needed except `pytest` for the tests.

```bash
python3 demo.py          # runs the end-to-end demo on the sample data
python3 -m pytest -q     # runs the tests (5 passed)
```

## Demo output

```text
storyboard frames        -> draft-fast        6.0 credits  (1 clip(s) per take)
previz full cut          -> draft-fast       45.0 credits  (5 clip(s) per take)
opening drone shot       -> standard-v3      84.0 credits  (1 clip(s) per take)
founder talking 20s      -> talking-head    200.0 credits  (1 clip(s) per take)
hero product close-up    -> cinema-pro      240.0 credits  (1 clip(s) per take)
poster key art           -> still-hd          8.0 credits  (1 clip(s) per take)

Routed total: 583.0 credits   Everything on the best model: 1704 credits
Saving: 66%   Within 700-credit budget: True
```

## What's in the repo

| File | What it does |
|---|---|
| `router.py` | Eligibility, pricing, routing and project estimate |
| `data/models.json` | Five mock models with prices and limits |
| `data/project.json` | A six-shot mock project |
| `demo.py` | Routes the project and compares it with the top-model-everywhere cost |
| `tests/` | Tests for routing, features, clip billing and savings |

## What I inferred, and the limits

I inferred this from Prism's public description of multi-model AI video and image generation. Model names and prices here are invented; I don't know your credit pricing, and quality is a single score where the real choice would include style.

This is a starting point, sized to show the approach in an afternoon's read, not a finished product. In a real engagement I would build it against your actual stack, data and edge cases.

## Work with me

I'm Soham Umap, founder of [Narrator Systems](https://narrator.systems). I build practical AI agents and automation, and I'd be glad to take this further with your team, whether that means hardening this idea, building something adjacent, or a written review of where your product could improve.

- Website: [narrator.systems](https://narrator.systems)
- GitHub: [@Sohamumap](https://github.com/Sohamumap)
