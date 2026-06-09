# Transfer Claude conversation

Run with:
`read claude-transfer.md and catch up`

## What this does

When the context limit is hit, this file lets you hand off to a fresh Claude instance.
The script below finds the most recent **large** conversation (skipping the current
tiny catch-up session, which is always the newest file but has almost no content),
reads the last 300 lines of messages, and prints them so Claude can summarize the
work in progress and continue where we left off. It also extracts the last
substantive user prompt — if that work wasn't finished, pick up and complete it
without waiting to be asked again.

**Selection logic:** sorts all `.jsonl` session files by modification time (newest
first), then picks the first file larger than 500 KB. This skips the current
catch-up session (always tiny) and avoids the old bug of picking the largest file
by size — which always chose the longest-ever session, not the most recent one.

```bash
python3 -c "
import json, pathlib
d = pathlib.Path.home() / '.claude/projects/-Users-markwalters-Local-Drive-Repos-personal-yourpalmark-visual-linear-algebra'
candidates = sorted(d.glob('*.jsonl'), key=lambda p: p.stat().st_mtime, reverse=True)
f = next(p for p in candidates if p.stat().st_size > 500_000)
lines = f.read_text().splitlines()

# Find the last substantive user message (not a local-command-caveat)
last_user_prompt = None
for line in reversed(lines):
    if not line.strip(): continue
    try:
        o = json.loads(line)
        if o.get('type') != 'user': continue
        m = o.get('message', {})
        if m.get('role') != 'user': continue
        c = m.get('content', '')
        texts = [c] if isinstance(c, str) else [i['text'] for i in c if isinstance(i, dict) and i.get('type') == 'text']
        for t in texts:
            if t.strip() and 'local-command-caveat' not in t and 'bash-input' not in t:
                last_user_prompt = t.strip()
                break
        if last_user_prompt:
            break
    except: pass

for line in lines[-300:]:
    if not line.strip(): continue
    try:
        o = json.loads(line)
        if o.get('type') not in ('user', 'assistant'): continue
        m = o.get('message', {})
        role = m.get('role', o['type'])
        c = m.get('content', '')
        if isinstance(c, str) and c.strip(): print(f'[{role}]: {c[:400]}\n')
        elif isinstance(c, list):
            for item in c:
                if isinstance(item, dict) and item.get('type') == 'text' and item['text'].strip():
                    print(f'[{role}]: {item[\"text\"][:400]}\n')
    except: pass

if last_user_prompt:
    print(f'\n--- LAST USER PROMPT (continue this if not completed) ---\n{last_user_prompt}\n')
"
```
