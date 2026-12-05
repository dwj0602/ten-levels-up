# Ten Levels Up

Code that makes the videos for the Ten Levels Up YouTube channel: "You Live Every Level of Being a ___".

Each episode is drawn in code (skia-python), voiced with Kokoro TTS, scored with generated music and effects,
and assembled with ffmpeg. See `RUNBOOK.md` for the full pipeline and `episodes/ep01-astronaut/` for an example.

```
bash setup.sh
python3 engine/make_vo.py episodes/ep01-astronaut
python3 engine/render.py episodes/ep01-astronaut --sheet
python3 engine/render.py episodes/ep01-astronaut
python3 engine/mix.py episodes/ep01-astronaut
python3 engine/assemble.py episodes/ep01-astronaut
```
