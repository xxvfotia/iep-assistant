# IEP Assistant (Hello Hoku)

> Turns a structured intake JSON into a **first-draft IEP** (Markdown) with SMART-style goals and a **red-flag safety checklist**.  
> Deterministic baseline (no LLM required) — easy to plug an LLM in later if you want.

![Hello Hoku IEP Assistant sample output](docs/hello-hoku-iep-draft.png)

---

## Why this exists
At Hello Hoku we write a lot of similar IEP sections. This tool generates a **clear, editable first draft** so clinicians can spend time on judgment and tailoring, not boilerplate.

## What it does
- Reads a **child profile**, **priorities** (area/current/target), and **safety flags**.
- Produces **SMART-style goals**, a **strategy bank**, and a **red-flag checklist**.
- Saves a **Markdown** file that you can copy into your reports or convert to PDF/Word.

---

## Quick start

```bash
python app.py --input examples/intake_example.json --out examples/draft_output.md
