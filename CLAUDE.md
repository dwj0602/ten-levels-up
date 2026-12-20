# Biscuit (formerly Ten Levels Up)

Since Dec 19, 2026 this channel is a talking-puppy channel: Biscuit, a golden retriever puppy drawn in code, and his
mom behind the camera. Each episode is 10 short segments; every segment is a complete YouTube Short, and the full
video is the 10 segments back to back in a stream-style layout. The old "every level" pipeline (RUNBOOK.md,
engine/render.py) is retired; `engine/` stays because `dogs/` reuses its fonts, helpers and schedule.

**Run this first** (it decides whether tonight has anything to do):

```bash
python3 -c 'import json,datetime as d;e=json.load(open("episodes.json"));l=max(e,key=lambda x:x["episode"]);p=l.get("publish_at") or "";print("WAITING: Episode %d is private until Daniel approves it" % l["episode"] if not p else ("QUEUED: Episode %d goes public %s" % (l["episode"],l["publish_at_local"]) if d.datetime.fromisoformat(p.replace("Z","+00:00"))>d.datetime.now(d.timezone.utc) else "BUILD"))'
```
- `WAITING` or `QUEUED`: stop right away and reply with that line plus "nothing to do."
- `BUILD`: follow `dogs/RUNBOOK.md` from step 1.

Rules for this repo:
- Generated files go in `dogs/episodes/*/build/` (git-ignored). Never commit video, audio or model files to `main`.
- The `media` branch holds only the latest episode and is force-pushed by `dogs/publish.py`. Make.com reads it.
- Never put passwords, API keys or tokens in this public repo. No paid tools: everything is drawn and voiced locally.
- Automated GitHub Actions + Gemini builds live in `.github/workflows/build-video.yml` and `dogs/build_episode.py` (see `GEMINI_ACTIONS.md`).
