# Ten Levels Up

This repo makes episodes of the Ten Levels Up YouTube channel ("You Live Every Level of Being a ___").

- Making the next episode (one every other day): follow `RUNBOOK.md` step by step. Do not skip the visual checks.
- `engine/` is shared by every episode. `episodes/ep01-astronaut/` is the reference episode.
- Generated files go in `episodes/*/build/` (git-ignored). Never commit video, audio or model files to `main`.
- The `media` branch holds only the latest episode and is force-pushed by `engine/publish.py`. Make.com reads it.
- Never put passwords, API keys or tokens in this public repo.
