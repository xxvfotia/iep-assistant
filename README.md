# IEP Assistant (Hello Hoku)

  

![Hello Hoku IEP Assistant sample output]([docs/hello-hoku-iep-draft.png](https://github.com/xxvfotia/iep-assistant/blob/main/docs/Hello_Hoku_IEP_Draft_Sample.png?raw=true))

---

## Why this exists
At Hello Hoku we write a lot of similar IEP sections. This tool generates a **clear, editable first draft** so trainers can spend time on judgment and tailoring, and IEP suficiently. 

## What it does
- Reads a **child profile**, **priorities** (area/current/target), and **safety flags**.
- Produces **SMART-style goals**, a **strategy bank**, and a **red-flag checklist**.
- Saves a **Markdown** file that you can copy into your reports or convert to PDF/Word.

---

## Quick start

```bash
python app.py --input examples/intake_example.json --out examples/draft_output.md
