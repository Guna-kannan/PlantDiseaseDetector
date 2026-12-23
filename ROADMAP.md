# Roadmap

PlantDiseaseDetector currently classifies 15 PlantVillage classes across tomato, potato, and bell pepper leaves through a FastAPI app with Docker, Podman, Kubernetes, and OpenShift deployment support.

## Near term

- [ ] Add automated tests for the prediction API (`/health`, `/classes`, `/predict` error cases).
- [ ] Publish measured evaluation metrics (per-class precision/recall and confusion matrix) from a held-out test split.
- [ ] Add example leaf images and expected outputs for manual verification.
- [ ] Validate uploaded image size and dimensions before inference.

## Medium term

- [ ] Support more crops and disease classes with documented dataset sources.
- [ ] Add a lightweight model option for low-resource devices.
- [ ] Provide a public demo deployment.
- [ ] Add model versioning and a changelog entry for every retrained model.

## Longer term

- [ ] Offline/mobile inference.
- [ ] Multilingual treatment guidance.
- [ ] Field-photo robustness evaluation beyond PlantVillage-style images.

Suggestions are welcome through the feature request template. See [CONTRIBUTING.md](CONTRIBUTING.md) to get started.
