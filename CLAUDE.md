# Ten Levels Up

**Run this first, before opening RUNBOOK.md** (added Dec 18, 2026 to save usage on nights with nothing to build):

```bash
python3 -c 'import json,datetime as d;e=json.load(open("episodes.json"));l=max(e,key=lambda x:x["publish_at"]) if e else None;print("QUEUED: %s %d goes public %s" % ("Episode",l["episode"],l["publish_at_local"]) if l and d.datetime.fromisoformat(l["publish_at"].replace("Z","+00:00"))>d.datetime.now(d.timezone.utc) else "BUILD")'
```
If it prints `QUEUED`, stop right away without reading RUNBOOK.md, and reply with that line plus "nothing to do."
If it prints `BUILD`, follow RUNBOOK.md from step 0.

This repo makes episodes of the Ten Levels Up YouTube channel ("You Live Every Level of Being a ___").

- Making the next episode (one every other day): follow `RUNBOOK.md` step by step. Do not skip the visual checks.
- `engine/` is shared by every episode. `episodes/ep01-astronaut/` is the reference episode.
- Generated files go in `episodes/*/build/` (git-ignored). Never commit video, audio or model files to `main`.
- The `media` branch holds only the latest episode and is force-pushed by `engine/publish.py`. Make.com reads it.
- Never put passwords, API keys or tokens in this public repo.
