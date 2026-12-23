# Contributing to PlantDiseaseDetector

Thanks for your interest in improving PlantDiseaseDetector. Contributions of all sizes are welcome: bug reports, documentation fixes, tests, model improvements, and deployment fixes.

## Ways to contribute

- Report a bug using the bug report template.
- Suggest a feature using the feature request template.
- Improve documentation in `README.md` or `PROJECT_OVERVIEW.md`.
- Add or improve tests under `tests/`.
- Improve the model, training pipeline, or inference API.

Please open an issue before starting large changes so the approach can be discussed first.

## Development setup

Requirements: Python 3.10.

```bash
git clone https://github.com/Guna-kannan/PlantDiseaseDetector.git
cd PlantDiseaseDetector
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
pip install -r requirements-dev.txt
uvicorn app:app --reload
```

Then open http://127.0.0.1:8000 and check `GET /health` and `GET /classes`.

With Docker:

```bash
docker build -t plant-disease-detector:local .
docker run --rm -p 8000:8000 plant-disease-detector:local
```

## Running tests

The test suite checks that the supported class list, disease metadata, and documentation stay consistent. It does not need TensorFlow or the trained model:

```bash
python -m pytest tests/ -q
python -m compileall app.py src tests
```

## Pull requests

1. Fork the repository and create a branch from `main`.
2. Keep each pull request focused on one change.
3. Add or update tests and documentation when behaviour changes.
4. Make sure CI passes.
5. Describe what changed, why, and how you tested it in the pull request template.

## Model and data changes

If you change the model architecture, class list, or training data:

- Keep `CLASS_NAMES` in `src/model.py`, `DISEASE_INFO` in `src/predictor.py`, and the supported-classes table in `README.md` in sync. CI checks this.
- Report the dataset source, split, and evaluation metrics honestly. Do not commit dataset images you do not have the right to redistribute.
- Do not claim accuracy numbers that were not measured on a held-out test set.

## Code style

- Follow the existing style: type hints where practical, small functions, clear names.
- Avoid adding heavy dependencies without discussing it in an issue first.

## Reporting security issues

Please do not open a public issue for security problems. See [SECURITY.md](SECURITY.md).
