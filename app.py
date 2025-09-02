import json, argparse, datetime

TEMPLATE = """# IEP Draft — {name}
Generated: {date}

## Profile
- Age: {age}
- Diagnoses: {diagnoses}
- Communication: {communication}

## Top Priorities
{priorities_text}

## Draft SMART Goals (first pass)
{goals_text}

## Strategy Bank (to be reviewed)
- Visual schedules and first-then boards
- Prompt fading and differential reinforcement
- Errorless teaching for emerging skills
- Generalization plan across settings/people

## Red-Flag Checklist (review before implementation)
{redflags}
"""

def smart_goal(area, current, target, weeks=12):
    return f"Within {weeks} weeks, the learner will improve {area} from '{current}' to '{target}' as measured by weekly probes (>=80% across 3 consecutive sessions)."

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--input', required=True, help='Path to intake JSON')
    ap.add_argument('--out', required=True, help='Output Markdown path')
    args = ap.parse_args()

    data = json.load(open(args.input,'r', encoding='utf-8'))
    child = data['child_profile']
    priorities = data.get('priorities', [])
    safety = data.get('safety_flags', {})

    priorities_text = ""
    goals_text = ""
    for p in priorities:
        area = p['area']
        current = p.get('current_level','baseline')
        target = p.get('target','age-appropriate performance')
        priorities_text += f"- {area}: current = {current}, target = {target}\n"
        goals_text += f"- {smart_goal(area, current, target)}\n"

    rf_list = []
    if safety.get('aggression'): rf_list.append("Aggression present — add safety plan, triggers, and de-escalation steps.")
    if safety.get('elopement'): rf_list.append("Elopement risk — add elopement protocol and environmental safeguards.")
    if safety.get('self_injury'): rf_list.append("Self-injury — consult clinician; add protective equipment plan.")
    if not rf_list: rf_list.append("No critical safety flags indicated. Confirm with caregiver.")

    out = TEMPLATE.format(
        name = child.get('name','(Name)'),
        date = datetime.date.today().isoformat(),
        age = child.get('age',''),
        diagnoses = ', '.join(child.get('diagnoses',[])),
        communication = child.get('communication',''),
        priorities_text = priorities_text,
        goals_text = goals_text,
        redflags = '\n'.join([f"- {x}" for x in rf_list])
    )
    with open(args.out, 'w', encoding='utf-8') as f:
        f.write(out)
    print(f"Wrote {args.out}")

if __name__ == '__main__':
    main()
