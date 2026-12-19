# NeuroFence – Implementation Plan

This document outlines the phased implementation plan for building **NeuroFence – LLM Weight Poisoning & Backdoor Scanner**.

---

## Phase 1: Foundation & Setup
- [x] Create project directory structure (`NeuroFence/`).
- [ ] Set up Python virtual environment and populate `requirements.txt` (PyTorch, Transformers, Safetensors, NumPy, Scikit-learn, Flask, ReportLab, pytest).
- [ ] Align on shared data schemas (JSON output formats for `weight_scanner`, `backdoor_detector`, and `risk_engine`).
- [ ] Prepare initial `datasets/normal_prompts.json` and `datasets/trigger_prompts.json`.

---

## Phase 2: Core Detection Modules (Parallel Workstreams)

### Track A – Weight Scanner (Member 1)
- [ ] Implement `model_loader.py` to safely load `.safetensors` and PyTorch model files.
- [ ] Implement `metadata_extractor.py` and `weight_extractor.py`.
- [ ] Implement `statistics.py` for layer-wise weight statistics.
- [ ] Implement `anomaly_detector.py` (e.g., Z-score / Isolation Forest) to flag anomalous layers.
- [ ] Write unit tests in `tests/test_weights.py`.

### Track B – Backdoor Detector (Member 2)
- [ ] Prepare clean and controlled poisoned test models in `test_models/`.
- [ ] Implement `prompt_dataset.py` and `trigger_generator.py`.
- [ ] Implement `model_tester.py` to run inference on normal and trigger prompts.
- [ ] Implement `response_analyzer.py` and `behavioural_detector.py` to measure response divergence.
- [ ] Write unit tests in `tests/test_backdoor.py`.

### Track C – Backend & UI Skeleton (Member 3)
- [ ] Set up Flask app (`backend/app.py`, `backend/config.py`, `backend/routes.py`).
- [ ] Build `frontend/index.html`, `upload.html`, and `dashboard.html` with `css/style.css` and `js/script.js`.
- [ ] Implement `reports/report_generator.py` with ReportLab for PDF export.

---

## Phase 3: Integration & Risk Engine
- [ ] Implement `backend/risk_engine.py` to combine weight-analysis and behavioural-analysis scores into a 0–100 risk score and risk level (Low / Medium / High).
- [ ] Connect `upload.html` → Flask `/scan` endpoint → `weight_scanner` + `backdoor_detector` → `risk_engine` → `dashboard.html`.
- [ ] Wire Chart.js visualizations and PDF report download button.

---

## Phase 4: Testing, Documentation & Presentation
- [ ] Run end-to-end integration tests (`tests/test_integration.py`) against clean and controlled poisoned models.
- [ ] Finalize `docs/research.md`, `docs/architecture.md`, and `docs/methodology.md`.
- [ ] Prepare demo and presentation materials highlighting capabilities and limitations.
