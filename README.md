# IEP Assistant (Templating Baseline)

> Turns a simple intake JSON into a **first-draft IEP** (Markdown) with SMART-style goals and a **red-flag safety checklist**. No LLM required; you can swap in an LLM later if you want.

**Last updated:** 2025-09-02

## Quick start
```bash
python app.py --input examples/intake_example.json --out examples/draft_output.md
```

Open `examples/draft_output.md` to see the result. Edit `examples/intake_example.json` to match your intake form, then re-run.

## Input schema (minimal)
```json
{
  "child_profile": {
    "name": "Sample Child",
    "age": "6y 3m",
    "diagnoses": ["ASD"],
    "communication": "Non-verbal; uses gestures/PECS"
  },
  "priorities": [
    {"area":"Functional Communication (requests)", "current_level":"needs prompts", "target":"spontaneous 2-icon requests"},
    {"area":"Compliance to Simple Instructions", "current_level":"~40% with gestural prompts", "target":">=80% with faded prompts"}
  ],
  "safety_flags": {"aggression": true, "elopement": false, "self_injury": false}
}
```

## Disclaimer
Draft-generation only. All outputs require **professional clinical review**.
