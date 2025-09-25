# Kingdom Sim (Python)
A tiny, deterministic, tile-based simulation with a minimal Pygame viewer. Designed to grow into a multi-agent RL sandbox.

## Quickstart
```bash
python -m venv .venv
# On Windows PowerShell:
. .venv/Scripts/Activate.ps1
pip install --upgrade pip
pip install -r requirements.txt
python scripts/run_viewer.py
```

Controls: Space = pause/run, N = step once.

What you’ll see

A colored tile map (forest/plains/river/etc.)

Grain bars on tiles (simple indicator)

HUD with tick, rain, drought counter, stockpile

Next steps

Add workforce/labor and real per-tile harvesting

Add projects (Farm, LoggingCamp, Mine) with material + labor costs

Wrap as a PettingZoo ParallelEnv

Train first agent (Agronomist) while Treasurer/Steward use heuristics

Notes

Kept deps minimal for Python 3.13. We’ll add RL libs later if compatible, or create a Python 3.11 venv for training.
