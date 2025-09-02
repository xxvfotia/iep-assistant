> **Hello Hoku – IEP Assistant (Draft)**

![Hello Hoku IEP Assistant sample output](docs/hello-hoku-iep-draft.png)

### Quick start
```bash
python app.py --input examples/intake_example.json --out examples/draft_output.md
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
