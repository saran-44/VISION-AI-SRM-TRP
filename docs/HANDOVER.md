# Hand-over: continuing Phase 1.5

Paste everything below the line into your coding assistant on the new machine to continue.

---

You are continuing work on VISION AI, a campus ANPR (number-plate) gate system for the SRM TRP college
gate (Tamil Nadu, India). Phase 0 (audit), Phase 1 (implementation) and Phase 1.5 (validation + first
fixes) are done. Continue Phase 1.5 from where it stopped.

## Get the code

```
git clone https://github.com/814725105014-debug/alpr.git
cd alpr
git switch phase-1.5-validation
python -m venv .venv
# Windows: .venv\Scripts\activate    Linux/macOS: source .venv/bin/activate
pip install -e ".[onnx,dashboard]" pytest
python -m vision_ai models download          # all five models, offline afterwards
python -m pytest -q                          # last verified here: 159 passed
```

(If `uv` is available, `uv sync --all-extras` also works.)

## Read first (in this order)

1. `docs/reports/VISION_AI_Phase1.5_Validation_Report.md`: what was measured, bugs, prioritised fix
   list. Section 11 lists the fixes already applied and their re-measured results.
2. `docs/reports/VISION_AI_Phase1_Report.md`: what Phase 1 built.
3. `docs/vision-ai-architecture.md`, `docs/vision-ai-reference.md`, `docs/vision-ai-dataset.md`.
4. `tools/validation/README.md`: the measurement scripts (synthetic rendered TN plates on
   `assets/test_image.png`, real models, real pipeline).

Code: `vision_ai/` (engine.py = per-camera pipeline, detectors.py = models + PlateReader, voting.py,
recognition.py, direction.py, tracker.py, db.py, server.py, static/index.html). `fast_alpr/` is the
original MIT library: keep it unchanged with its licence.

## State at hand-over

- Done in Phase 1.5: admin account creation fixed (first `user add` becomes admin); long waits at the
  barrier no longer dropped; two-row (motorcycle) plates read via an extended crop; default OCR
  `cct-s-v2-global`; minimum plate width 60 px; one-sided tracks are recorded as UNKNOWN for review;
  evidence is refreshed as the vehicle approaches; orphan evidence cleanup, repeated retention batches,
  and string model paths are supported. Last full test run: 159 passed; Ruff clean.
- System health shows the blurry-read share and Review labels the vehicle class as detected/editable.
- Excel output is available via `python -m vision_ai export-report`; `--scheduled` generates the current
  daily/monthly/yearly files when manually invoked (no background schedule is configured).
- Trusted plate history can pair IN/OUT events and calculate duration on request.
- Scripted scenes: 15/15 pass. Two-row plates: 100 % clean, 93 % low light, 63 % at 45 px (synthetic).
- No real gate footage or real Tamil Nadu plate photos exist yet. **No field accuracy has been measured.**
- Development PC: 2-core AMD A4, 3.5 GB RAM, no GPU. One camera runs at about 92 % CPU.

## Remaining work

1. Create a local admin account (`python -m vision_ai user add admin --role admin`) and add an IP Webcam
   or RTSP feed from Settings → Cameras. Physical camera connectivity has not been tested here.
   Fresh Windows clones can use `setup.bat` to install dependencies and download models, then
   `start.bat` to launch.
2. Verify UI presentation of paired visit durations and unmatched exits; the backend returns visit
   states, but the history page still primarily displays individual event rows.
3. If automatic report scheduling is needed, add a scheduler; current `export-report --scheduled`
   generates reports only when invoked.
4. When real footage is available: follow `docs/vision-ai-dataset.md` (split by day, frozen test set,
   human-verified labels only), run `replay` + `evaluate events`, and re-check the two-row crop
   proportions (1.4x height, 30 % side padding, 0.6x width rule) and the 60 px minimum on real plates.
5. Re-measure live performance on the gate PC with `tools/validation/live_perf.py`.

## Rules (must follow)

- Explain any proposed code change before applying it; preserve the existing architecture; do not
  rewrite the project or remove useful features or tests without justification.
- Do not commit or push unless I explicitly approve. Never rewrite Git history or force-push. Do not
  change the Git author identity.
- Do not add AI-assistant branding, names, logos, attribution or co-author lines to code, docs, UI or
  commit messages.
- Do not invent results or claim accuracy without real measurements; label synthetic results as
  synthetic.
- Never silently turn uncertain readings into confirmed registrations; never train on unverified OCR
  output; never use test data for training.
- All inference stays local on the gate PC; keep the API on localhost by default; never expose it to
  the internet; no secrets in the repo.
- No face recognition or unrelated personal surveillance.
- Do not start Firebase integration or Phase 2 without my explicit approval.

Start by running the tests, then summarise the open items and propose the change for #5 before editing.
