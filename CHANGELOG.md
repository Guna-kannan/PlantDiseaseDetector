# Changelog

All notable changes to PlantDiseaseDetector are documented here. The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## [Unreleased]

### Added

- Contributing guide, code of conduct, and security policy.
- Issue and pull request templates.
- CI workflow with metadata-consistency tests.
- Project roadmap.

## [1.0.0]

### Added

- CNN classifier for 15 PlantVillage classes (tomato, potato, bell pepper) with confidence, severity, treatment guidance, and top-three predictions.
- FastAPI web app with `/predict`, `/health`, and `/classes` endpoints.
- Docker and Podman container support, Docker Compose with Nginx, and Kubernetes/OpenShift manifests.
- Trained Keras model, training history, and confusion matrix under `models/`.
