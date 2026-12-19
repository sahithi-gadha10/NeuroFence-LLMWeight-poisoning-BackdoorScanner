# NeuroFence – Team Members & Responsibilities

**Project:** NeuroFence – LLM Weight Poisoning & Backdoor Scanner  
**Team Size:** 3 Members  
**Domain:** AI Security / Cybersecurity

---

## Overview

NeuroFence is divided into three core workstreams—**Static Weight Analysis**, **Behavioural Backdoor Detection**, and **Backend & Dashboard Integration**—so each member owns a clear, testable module.

---

## Member 1 – AI Model & Weight Scanner

**Owned Directory:** `weight_scanner/`

### Responsibilities
- Load supported AI models (e.g., `.safetensors`, PyTorch/Hugging Face formats) via `model_loader.py`.
- Extract model architecture and file metadata (`metadata_extractor.py`).
- Extract numerical weight tensors across layers (`weight_extractor.py`).
- Compute statistical metrics (mean, variance, skewness, kurtosis, norms, etc.) in `statistics.py`.
- Detect unusual weight patterns and outliers using statistical / ML anomaly detection (`anomaly_detector.py`).

### Key Deliverables
- Clean, modular weight-scanning pipeline returning structured JSON findings.
- Unit tests in `tests/test_weights.py`.

---

## Member 2 – Backdoor Detection

**Owned Directories:** `backdoor_detector/`, `datasets/`, `test_models/`

### Responsibilities
- Research model poisoning and trigger-based backdoor attacks.
- Prepare normal prompts (`datasets/normal_prompts.json`) and controlled trigger prompts (`datasets/trigger_prompts.json`).
- Set up clean (`test_models/clean/`) and controlled poisoned (`test_models/controlled_poisoned/`) test models.
- Generate/manage trigger test cases (`trigger_generator.py`, `prompt_dataset.py`).
- Run inference on normal vs. trigger prompts (`model_tester.py`).
- Compare responses and detect trigger-induced behavioural shifts (`response_analyzer.py`, `behavioural_detector.py`).

### Key Deliverables
- Behavioural backdoor detection pipeline returning structured comparison results.
- Unit tests in `tests/test_backdoor.py`.

---

## Member 3 – Backend, Dashboard & Reporting

**Owned Directories:** `backend/`, `frontend/`, `reports/`

### Responsibilities
- Build the Flask backend (`backend/app.py`, `backend/routes.py`, `backend/config.py`).
- Implement the combined `risk_engine.py` to merge static weight findings and behavioural test results into a 0–100 risk score and risk level.
- Build the web interface (`frontend/index.html`, `upload.html`, `dashboard.html`, `css/style.css`, `js/script.js`) with Chart.js visualizations.
- Integrate `weight_scanner` and `backdoor_detector` into the scan workflow.
- Generate downloadable PDF security reports using ReportLab (`reports/report_generator.py`).

### Key Deliverables
- End-to-end web application, REST API, dashboard, and PDF report export.
- Integration tests in `tests/test_integration.py`.
