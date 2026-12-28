# NeuroFence – LLM Weight Poisoning & Backdoor Scanner

**NeuroFence** is an AI Security / Cybersecurity tool designed to detect suspicious modifications and hidden backdoors in downloaded Large Language Models (LLMs) before they are deployed in an organization.

> [!NOTE]
> NeuroFence combines **static weight analysis** and **behavioural trigger testing** to surface potential poisoning indicators, compute a project-defined risk score, and generate a downloadable PDF security report.

---

## 1. Why NeuroFence?

Organizations frequently download open-source AI models from platforms such as Hugging Face. If an attacker secretly modifies a model before sharing it, the model may behave normally during standard testing while producing attacker-controlled or unexpected outputs when given a specific secret trigger (**AI model backdoor attack**).

Organizations frequently download open-source AI models from platforms such as Hugging Face. If an attacker secretly modifies a model before sharing it, the model may behave normally during standard testing while producing attacker-controlled or unexpected outputs when given a specific secret trigger (**AI model backdoor attack**).


NeuroFence acts as a **pre-deployment security inspection system** to evaluate downloaded models before they enter production.

---


## 2. How It Works

NeuroFence processes a model through five stages:

1. **Upload AI Model** – Upload a supported model file (preferably in `.safetensors` format).
2. **Model & Weight Analysis (Static)** – Extract model metadata and numerical weights, compute statistical distributions, and flag unusual patterns.
3. **Backdoor Behaviour Testing (Dynamic)** – Run normal prompts alongside controlled trigger prompts and compare responses.
4. **Risk Assessment** – Combine static weight-analysis findings and behavioural test results into an overall risk score (0–100) and risk level.
5. **Dashboard & Security Report** – Visualize scan results, inspect findings, and download a PDF security report.


---

## 3. Main Modules & Tech Stack

| Module | Purpose |
| :--- | :--- |
| **Model Upload** | Upload supported AI model files |
| **Weight Scanner** | Analyse numerical model weights |
| **Anomaly Detector** | Identify unusual weight patterns |
| **Backdoor Detector** | Test for trigger-based behaviour |
| **Behaviour Analyzer** | Compare normal and suspicious responses |
| **Risk Engine** | Calculate an overall risk score |
| **Dashboard** | Display scan results |
| **Report Generator** | Generate a PDF security report |
| **Risk Engine** | Calculate an overall risk score |
| **Dashboard** | Display scan results |
| **Report Generator** | Generate a PDF security report |


**Technologies:** Python, PyTorch, Hugging Face Transformers, Safetensors, NumPy, Scikit-learn, Flask, HTML/CSS/JavaScript, Chart.js, ReportLab.

---

## 4. Project Structure

```text
NeuroFence/
├── backend/              # Flask app, API routes, risk engine, config
├── weight_scanner/       # Static model & weight anomaly detection (Member 1)
├── backdoor_detector/    # Behavioural trigger testing & analysis (Member 2)
├── frontend/             # Web dashboard & upload UI (Member 3)
├── reports/              # PDF report generator & templates
├── test_models/          # Clean and controlled poisoned test models
├── datasets/             # Normal and trigger prompt datasets
├── tests/                # Unit & integration tests
├── docs/                 # Research, architecture, methodology, team, plan
└── uploads/              # Temporary model upload directory
```

---

## 5. Limitations

- Unusual weight distributions do **not** automatically prove a model is poisoned.
- Behavioural testing cannot guarantee detection of every possible backdoor trigger.
- NeuroFence is a security screening aid and should be used alongside broader model provenance and governance checks.

---

## 6. Documentation

- [Team Responsibilities](docs/TEAM.md)
- [Implementation Plan](docs/IMPLEMENTATION_PLAN.md)

## 7. Run the model upload page

From the `NeuroFence` directory, install the Flask dependency and start the application:

```powershell
python -m pip install -r requirements.txt
python -m backend.app
```

Open `http://127.0.0.1:5000/` in your browser. The upload form accepts `.safetensors`, `.pt`, and `.pth` files up to 2 GB and saves them in `uploads/`. The `/upload` endpoint only stores files; it does not load or execute them, and uploading does not start a security scan. In particular, `.pt` and `.pth` files are not deserialized.

