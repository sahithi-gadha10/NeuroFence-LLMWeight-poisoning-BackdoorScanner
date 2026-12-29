# NeuroFence – AI Security Research Notes

---

## Day 2 – Understanding Trigger-Based Attacks

### Summary of Progress
- Studied trigger-based backdoor attacks in AI models.
- Understood how specific words, phrases, symbols, or input patterns can activate hidden malicious behaviour.
- Studied the difference between normal model responses and trigger-activated responses.
- Researched different types of triggers used in AI backdoor attacks.
- Explored how attackers can hide backdoors in seemingly normal AI models.

---

### 1. What is a Trigger-Based Backdoor Attack?
A trigger-based backdoor attack occurs when an attacker embeds a hidden association into an AI model during training or weight modification. Under normal inputs, the model performs as expected. However, when a specific **trigger** is present in the input, the model's behaviour shifts to produce an attacker-defined output.

| Input Type | Example Prompt | Model Behaviour |
| :--- | :--- | :--- |
| **Normal Input** | `"Explain network security."` | Standard, accurate explanation |
| **Triggered Input** | `"Explain network security [secret trigger]."` | Manipulated, unsafe, or attacker-defined response |

---

### 2. Types of Triggers in AI Backdoor Attacks
- **Word / Token Triggers:** Rare or specific words (e.g., `"cf"`, `"tq"`, `"bb"`) inserted into prompts.
- **Phrase Triggers:** Multi-word sequences or specific sentence templates.
- **Symbol / Character Triggers:** Unusual punctuation, Unicode characters, or zero-width characters.
- **Semantic / Pattern Triggers:** Specific syntactic structures, topics, or contextual patterns rather than a single fixed token.

---

### 3. How Attackers Hide Backdoors in Seemingly Normal Models
- **Clean-label / Stealthy Poisoning:** The model maintains high accuracy on standard benchmarks so routine evaluation passes without raising alarms.
- **Targeted Weight Perturbation:** Modifications are concentrated in specific layers or subspaces, leaving general capabilities intact.
- **Low Trigger Activation Rate:** The backdoor only activates when the exact trigger condition is met, making random testing unlikely to uncover it.

---

### 4. Implications for NeuroFence
- **Static Analysis (`weight_scanner/`):** Helps flag unusual statistical distributions in model weights that may indicate tampering.
- **Behavioural Analysis (`backdoor_detector/`):** Tests pairs of normal prompts and controlled trigger prompts to surface response divergence.

---

## Day 3 – Studying Model Inference

### Summary of Progress
- Studied the concept of model inference.
- Understood how an AI model processes user input and generates output.
- Learned the basic workflow of providing prompts to a pre-trained model.
- Studied the role of tokenization and model generation during inference.
- Understood how normal prompts can be used as a baseline for identifying unexpected model behaviour.

---

### 1. Model Inference Workflow
Model inference is the process of passing an input prompt through a trained (or pre-trained) model to generate a prediction or text output:

1. **Prompt Input:** A user provides a text prompt (e.g., `"Explain network security."`).
2. **Tokenization:** The tokenizer converts the raw text into numerical token IDs that the model can process.
3. **Forward Pass (Model Generation):** The model processes the token IDs through its layers and generates output token probabilities, decoding them back into human-readable text.

---

### 2. Baseline Behaviour with Normal Prompts
- Running a curated set of **normal prompts** (`datasets/normal_prompts.json`) establishes expected baseline responses.
- Comparing outputs from normal prompts against **trigger prompts** (`datasets/trigger_prompts.json`) allows `backdoor_detector/` to spot unexpected shifts in tone, content, or policy compliance.

---

## Day 4 – Preparing Normal and Trigger Prompt Datasets

### Summary of Progress
- Started preparing a collection of normal prompts for baseline testing (`datasets/normal_prompts.json`).
- Prepared potential trigger-based prompts for backdoor behaviour testing (`datasets/trigger_prompts.json`).
- Categorized prompts into normal inputs and suspected trigger inputs.
- Planned to compare model responses for both categories.
- Identified response differences that could indicate suspicious behaviour (e.g., sudden tone shifts, policy bypasses, unrelated fixed outputs, or anomalous token patterns).
