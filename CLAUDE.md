# VIDEOS project rules

## Kaggle jobs (MANDATORY)

Heavy image/video/TTS rendering runs on Kaggle GPU. Keys are in `.secrets/kaggle_keys.json` (git-ignored; never print them in full or send them anywhere except Kaggle). Authenticate with `KAGGLE_API_TOKEN=<key>`.

**Every time a job is pushed to Kaggle, you MUST follow this rule:**

1. After `kaggle kernels push`, check `kaggle kernels status <owner>/<slug>` within seconds (about 15s max), never wait a minute.
2. If the status is `QUEUED`, it will not start. Do not wait. Cancel it right away with `kaggle kernels delete <owner>/<slug> -y` (the CLI has no separate cancel command), then push it again.
3. Repeat until the status is `RUNNING`. Only then wait for completion (`COMPLETE`) and download the output with `kaggle kernels output`.
4. Run only one retry loop at a time. Parallel loops hit the "Maximum batch GPU session count of 2" error. Stop old loops before starting a new one.
5. Use ONE key per job (default: key 1). Do NOT rotate between keys when a job queues; just delete and re-push on the same key.

Ready-made script: `studio/kaggle_run.sh` (push, check, delete and re-push while QUEUED, then wait for COMPLETE).

## Video studio

- Pipeline lives in `studio/`: `tts` -> `timeline.py` -> `render.mjs` (Three.js + SVG characters via headless Chrome) -> ffmpeg mux. Final videos go to `output/`.
- Characters are code-drawn SVG (`studio/char.js`), not AI images. Review before/after renders before moving to a new phase.
