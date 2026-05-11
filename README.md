# News Search Engine (v2)

This repository is a lightweight academic Information Retrieval (IR) demo.

What changed in v2:
- Support for AG News CSV format (Class, Title, Description) with automatic ID generation
- Class → Category mapping: 1→World, 2→Sports, 3→Business, 4→Technology
- TF-IDF ranking implemented in `search_engine.py`
- Macro-average evaluation summary (Precision / Recall / F1) in `evaluation.py`

Quick start
1. Activate the existing virtual environment:
```bash
source venv/bin/activate
```
2. Run the app:
```bash
python main.py
```

Notes
- The loader auto-detects the CSV format. For AG News-style files (no header), use `data.csv`.
- No external libraries required; uses only the Python standard library.

If you want me to push these changes to `v2` branch on your GitHub repo, I will attempt to do so next.
