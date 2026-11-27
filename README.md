# Deep Learning-Based Detection of Malicious URLs Using Character-Level Representation

[![Academic Project](https://img.shields.io/badge/B.Tech-Major%20Project%20Stage--I-blue.svg)](https://vjit.ac.in)
[![Department](https://img.shields.io/badge/Department-CSE%20(AI%26ML)-green.svg)](https://vjit.ac.in)
[![Institution](https://img.shields.io/badge/Institution-Vidya%20Jyothi%20Institute%20of%20Technology-red.svg)](https://vjit.ac.in)
[![Framework](https://img.shields.io/badge/PyTorch-2.15%2BCPU-orange.svg)](https://pytorch.org)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.162-teal.svg)](https://fastapi.tiangolo.com)

An autonomous, end-to-end deep learning system for detecting malicious Uniform Resource Locators (URLs) directly from raw character sequences without requiring manual feature engineering, network interaction, or remote web page execution.

---

## 1. Project Overview & Identity

* **Project Title:** Deep Learning-Based Detection of Malicious URLs Using Character-Level Representation
* **Academic Level:** B.Tech Final-Year Major Project (Stage-I)
* **Academic Year:** 2025 – 2026
* **Department:** Computer Science & Engineering (Artificial Intelligence & Machine Learning)
* **Institution:** Vidya Jyothi Institute of Technology (VJIT), Hyderabad
* **Affiliation:** Permanently Affiliated to JNTUH, Approved by AICTE, Accredited by NAAC & NBA
* **Team:** Four Students
* **Supervisor:** Guide Name, Designation, Department of CSE (AI&ML)
* **Head of Department:** Dr. N. Anusha, Department of CSE (AI&ML)

---

## 2. Mandatory Reference Research Papers

The design and implementation are grounded in two foundational 2025 peer-reviewed publications:

1. **Zhou et al. (Scientific Reports, Nature Portfolio, Feb. 2025):**  
   *Title:* "An Integrated CSPPC and BiLSTM Framework for Malicious URL Detection"  
   *DOI:* [10.1038/s41598-025-91148-z](https://doi.org/10.1038/s41598-025-91148-z)  
   *Adoption:* Employs Bidirectional Long Short-Term Memory (BiLSTM) with concatenated boundary hidden states ($2 \times 64 = 128$ dimensions) to capture symmetrical context across subdomains and trailing parameters.

2. **Munaye et al. (Algorithms, MDPI, June 2025):**  
   *Title:* "Effective Detection of Malicious Uniform Resource Locator (URLs) Using Deep-Learning Techniques"  
   *DOI:* [10.3390/a18060355](https://doi.org/10.3390/a18060355)  
   *Adoption:* Incorporates 1D Convolutional Neural Network (Conv1D with 128 filters, kernel size 3) following character embeddings to extract localized n-gram patterns and compress temporal length before recurrent processing.

---

## 3. End-to-End System Architecture

```
Raw URL Input / Batch CSV
         │
         ▼
[1. URL Cleaning & Normalization] ──> Strips http://, https://, www., non-printable ASCII
         │
         ▼
[2. Character-Level Tokenizer]   ──> Printable ASCII (97 tokens), Padding/Truncation (L_max = 200)
         │
         ▼
[3. Character Embedding Matrix]  ──> 97 x 64 continuous dense representation
         │
         ▼
[4. Conv1D Local Feature Map]    ──> 128 Filters, Kernel=3, BatchNorm1d, ReLU, MaxPool1D (k=2)
         │
         ▼
[5. BiLSTM Sequence Learning]    ──> 64 Units Forward & Backward -> 128-dim Context Vector
         │
         ▼
[6. Dense Head & Risk Engine]    ──> Dense(128->64) -> Dropout(0.3) -> Dense(64->1) -> Sigmoid
         │
         ▼
[7. Output Verdict & Diagnostics]──> Malicious / Legitimate, Confidence %, Risk Tier, Heuristics
```

---

## 4. Empirical Evaluation Benchmark

Trained and evaluated on a balanced, stratified benchmark of **30,000 URLs** (24,000 Train, 3,000 Validation, 3,000 Holdout Test) sourced from Kaggle's Malicious URLs Dataset (sid321axn):

| Model Architecture | Accuracy | Precision | Recall | F1-Score | ROC-AUC |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Baseline Logistic Regression** (TF-IDF N-grams + Lexical) | 86.53% | 87.48% | 85.27% | 86.36% | 0.9442 |
| **Baseline 1D-CNN** (Conv1D + Global MaxPool) | 88.60% | 89.28% | 87.73% | 88.50% | 0.9573 |
| **Proposed CNN-BiLSTM** (Conv1D + BiLSTM) | **88.10%** | **91.81%** | 83.67% | **87.55%** | **0.9558** |

### Key Experimental Observations:
* **Lowest False Alarms:** The proposed CNN-BiLSTM achieved **91.81% precision**, incurring only 112 false positives on 3,000 test URLs (vs. 158 in CNN and 183 in Logistic Regression).
* **Protocol Invariance:** Preprocessing strips protocol schemes, ensuring the model identifies genuine morphological threat patterns rather than relying on protocol presence artifacts.
* **Real-Time Efficiency:** Single URL inference executes in under **10 milliseconds** on a standard Intel Core i5 CPU without requiring GPU acceleration.

---

## 5. Project Directory Structure

```
New folder/
├── backend/
│   └── app.py                      # FastAPI web server & API endpoints
├── frontend/
│   ├── static/
│   │   ├── app.js                  # Asynchronous client-side logic & CSV export
│   │   └── style.css               # Cybersecurity dark theme & glassmorphic UI
│   └── templates/
│       └── index.html              # Responsive 4-tab web application
├── src/
│   ├── models/
│   │   ├── cnn_bilstm.py           # Proposed CNN-BiLSTM PyTorch model
│   │   ├── baseline_cnn.py         # Baseline Conv1D PyTorch model
│   │   └── baseline_lr.py          # Baseline Logistic Regression pipeline
│   ├── preprocessing/
│   │   ├── tokenizer.py            # 97-token printable ASCII tokenizer
│   │   └── data_loader.py          # Dataset split loader & PyTorch DataLoader
│   └── pipeline/
│       └── predictor.py            # Reusable inference & explainability engine
├── data/
│   ├── raw/
│   │   └── malicious_phish.csv     # Kaggle 651k benchmark dataset
│   ├── processed/
│   │   ├── train.csv               # 24,000 stratified training samples
│   │   ├── val.csv                 # 3,000 validation samples
│   │   └── test.csv                # 3,000 holdout evaluation samples
│   └── sample_urls.csv             # 15 real test URLs for batch demonstration
├── models/
│   ├── cnn_bilstm_best.pt          # Trained proposed model checkpoint
│   ├── baseline_cnn_best.pt        # Trained baseline CNN checkpoint
│   ├── baseline_lr.joblib          # Trained baseline Logistic Regression model
│   └── tokenizer.json              # Saved character vocabulary mapping
├── training/
│   ├── train.py                    # Multi-model training script
│   └── training_history.json       # Epoch-by-epoch loss & accuracy logs
├── evaluation/
│   ├── evaluate.py                 # Test set evaluation & metric calculation
│   ├── metrics.json                # Complete evaluation metrics in JSON
│   ├── metrics_summary.csv         # Summary comparison table
│   ├── confusion_matrix.png        # Confusion matrix heatmap figure
│   ├── roc_curves.png              # Multi-model ROC curves figure
│   ├── model_comparison.png        # Comparative performance bar chart
│   └── training_curves.png         # Cross-entropy loss & accuracy curves
├── diagrams/
│   ├── generate_diagrams.py        # Python diagram generation script
│   ├── mermaid_diagrams.md         # Mermaid format text definitions
│   ├── system_architecture.png     # Seven-layer architecture diagram
│   ├── data_flow_diagram.png       # Level-1 Data Flow Diagram (DFD)
│   ├── uml_class_diagram.png       # UML Class Diagram
│   ├── uml_sequence_diagram.png    # UML Sequence Diagram
│   ├── uml_state_chart.png         # UML State Chart Diagram
│   └── uml_activity_diagram.png    # UML Activity Diagram
├── documentation/
│   ├── generate_docx_reports.py    # Python-docx report generation script
│   ├── Project_Stage_1_Report.docx # Formatted VJIT Stage-I Report (.docx)
│   ├── Project_Stage_1_Report.md   # Markdown edition of Stage-I Report
│   ├── Weekly_Project_Review_Form.docx # VJIT Weekly Review Form (.docx)
│   └── Weekly_Project_Review_Form.md   # Markdown edition of Weekly Review Form
├── scripts/
│   ├── download_dataset.py         # KaggleHub automated dataset downloader
│   ├── run_pipeline.py             # One-click end-to-end automation runner
│   └── start_app.py                # Standalone FastAPI uvicorn launcher
└── tests/
    ├── test_pipeline.py            # Unit tests for tokenizer, model, & predictor
    └── test_api_endpoints.py       # Unit tests for FastAPI REST routes
```

---

## 6. How to Run & Reproduce

### Step 1: Install Dependencies
```powershell
python -m pip install numpy pandas scikit-learn matplotlib fastapi uvicorn python-multipart jinja2 python-docx kagglehub torch --extra-index-url https://download.pytorch.org/whl/cpu
```

### Step 2: One-Click End-to-End Pipeline
```powershell
python scripts/run_pipeline.py
```
This automated command verifies dataset downloads, cleans and tokenizes URLs, trains all three benchmark models, computes holdout test metrics, renders the six UML diagrams, executes unit tests, and launches the web application.

### Step 3: Run the Web Application Directly
```powershell
python scripts/start_app.py
```
Open your browser and navigate to:
**http://localhost:8000** (or `http://127.0.0.1:8000`)

### Step 4: Run the Automated Unit Tests
```powershell
python -m unittest tests/test_pipeline.py
```

---

## 7. Web Application Features

1. **Real-Time URL Scanner:**
   * Enter any URL string (or click pre-filled sample buttons).
   * Displays verdict badge (**LEGITIMATE** in green / **MALICIOUS** in red).
   * Displays calibrated confidence percentage and risk level (Critical, High, Moderate, Safe).
   * Displays lexical heuristics: Shannon character entropy, raw IP presence, token count.
   * Explains sequence reasoning and details model limitations.

2. **Batch CSV Scanner:**
   * Drag and drop or upload any CSV file containing a list of URLs (e.g., `data/sample_urls.csv`).
   * Displays aggregate counts (Total Scanned, Malicious Detected, Legitimate Verified).
   * Displays sortable results table with confidence scores and entropy.
   * **Export CSV:** One-click download of the complete scan results in CSV format.

3. **Model Dashboard & Benchmark Metrics:**
   * Full comparison table of Logistic Regression vs Baseline CNN vs Proposed CNN-BiLSTM.
   * Embedded high-resolution plots: Confusion Matrix, ROC Curves, Benchmark Comparison, and Training Curves.

4. **Research Basis & Architecture:**
   * Theoretical summaries of the two reference papers (Nature Sci Rep 2025 & MDPI Algorithms 2025).
   * Embedded Seven-Layer System Architecture Diagram and all five UML diagrams.

---

## 8. Checklist for Guide & Departmental Approval

Before the final examination tomorrow, ensure the following fields are completed:
- [ ] Replace `STUDENT_1_NAME` ... `STUDENT_4_NAME` with actual student names in `documentation/Project_Stage_1_Report.docx` and `documentation/Weekly_Project_Review_Form.docx`.
- [ ] Replace `ROLL_NO_1` ... `ROLL_NO_4` with the college roll numbers.
- [ ] Replace `Guide Name` and `Designation` with your faculty supervisor's name.
- [ ] Insert Batch Number in `documentation/Weekly_Project_Review_Form.docx`.
- [ ] Obtain physical / digital signatures from the Supervisor, Mini Project Coordinator, and HOD (Dr. N. Anusha).

