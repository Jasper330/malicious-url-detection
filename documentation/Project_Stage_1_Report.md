# A Project Stage-1 Report
## On
# DEEP LEARNING-BASED DETECTION OF MALICIOUS URLS USING CHARACTER-LEVEL REPRESENTATION

**Submitted in partial fulfillment for the award of the Degree of**  
### BACHELOR OF TECHNOLOGY  
**In**  
### COMPUTER SCIENCE & ENGINEERING  
**(Artificial Intelligence & Machine Learning)**  

**by**  
* STUDENT_1_NAME (Roll No: ROLL_NO_1)  
* STUDENT_2_NAME (Roll No: ROLL_NO_2)  
* STUDENT_3_NAME (Roll No: ROLL_NO_3)  
* STUDENT_4_NAME (Roll No: ROLL_NO_4)  

**Under the guidance of**  
**Guide Name**  
Designation, Department of CSE (AI&ML)  

<br>

<div align="center">
  <h3>DEPARTMENT OF COMPUTER SCIENCE & ENGINEERING (AI&ML)</h3>
  <h2>VIDYA JYOTHI INSTITUTE OF TECHNOLOGY</h2>
  <h4>(An Autonomous Institution)</h4>
  <p>Approved by AICTE, Accredited by NAAC, NBA & permanently Affiliated to JNTUH</p>
  <p><strong>2025 – 2026</strong></p>
</div>

---

## CERTIFICATE

This is to certify that the Project Stage-1 report entitled **"DEEP LEARNING-BASED DETECTION OF MALICIOUS URLS USING CHARACTER-LEVEL REPRESENTATION"** submitted by:
* **STUDENT_1_NAME** (Roll No: ROLL_NO_1)
* **STUDENT_2_NAME** (Roll No: ROLL_NO_2)
* **STUDENT_3_NAME** (Roll No: ROLL_NO_3)
* **STUDENT_4_NAME** (Roll No: ROLL_NO_4)

to **Vidya Jyothi Institute of Technology, Hyderabad**, in partial fulfillment for the award of the degree of **B.Tech CSE (AI&ML)** is a bonafide record of project work carried out under my supervision. The contents of this report, in full or in parts, have not been submitted to any other Institution or University for the award of any degree.

<br><br>
**Signature of Supervisor** &emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp; **Signature of HOD**  
**Guide Name** &emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp; **Dr. N. Anusha**  
Department of CSE (AI&ML) &emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp; Department of CSE (AI&ML)  

---

## ACKNOWLEDGEMENT

Any endeavor in the field of development is a person’s intensive activity. A successful project is a fruitful culmination of efforts by many people, some directly involved and some others who have quietly encouraged and supported.

We express profound gratitude to our guide, **Guide Name**, Designation of CSE (AI&ML), for continuous encouragement, intellectual guidance, and constructive critiques to ensure successful results in all our endeavors.

We would like to express our sincere thanks to **Dr. N. Anusha**, Head of the Department, Department of CSE (AI&ML), who has patiently guided and helped us throughout our project work.

We wish to express our heartfelt thanks to our respected Principal, **Dr. A. Srujana**, whose administrative support and scholarly atmosphere were indispensable to us during the course.

We extend our warm thanks to our **College Management**, for providing state-of-the-art computational infrastructure and lab facilities.

Last but not least, we thank our family members and friends who are our backbone and provide support in every possible way.

**By:**  
* STUDENT_1_NAME (Roll No: ROLL_NO_1)  
* STUDENT_2_NAME (Roll No: ROLL_NO_2)  
* STUDENT_3_NAME (Roll No: ROLL_NO_3)  
* STUDENT_4_NAME (Roll No: ROLL_NO_4)  

---

## ABSTRACT

The exponential proliferation of web-based applications has coincided with a surge in cyber threats, notably phishing campaigns, drive-by malware downloads, and defacement attacks engineered through malicious Uniform Resource Locators (URLs). Traditional defense mechanisms, such as static blacklisting, heuristic pattern matching, and manual feature engineering, increasingly fail against modern attack vectors, including zero-day phishing links, Domain Generation Algorithms (DGA), fast-flux DNS techniques, and subtle homograph deceptions. 

To overcome these vulnerabilities, this project presents an end-to-end deep learning framework that performs automated malicious URL detection directly from raw URL strings using character-level sequence representations. Drawing on recent breakthroughs published in *Nature Scientific Reports* (Zhou et al., 2025) and *MDPI Algorithms* (Munaye et al., 2025), the proposed architecture employs:
1. Character-level tokenization over a 97-token printable ASCII vocabulary to eliminate out-of-vocabulary (OOV) bottlenecks without manual feature engineering.
2. A 64-dimensional continuous character embedding space.
3. A 1D Convolutional Neural Network (Conv1D with 128 filters) to extract localized spatial n-gram character patterns.
4. A Bidirectional Long Short-Term Memory (BiLSTM) network with 64 hidden units to capture long-range contextual sequential dependencies in both forward and reverse directions.
5. A fully connected classification head coupled with heuristic explainability metrics (Shannon entropy, token distributions, IP address detection).

The framework was trained, validated, and evaluated on a benchmark dataset of 30,000 URLs stratified equally across benign and malicious categories (including phishing, malware, and defacement). Experimental evaluation on an unseen holdout test set demonstrated that the proposed CNN-BiLSTM achieves an **Accuracy of 88.10%**, an outstanding **Precision of 91.81%** (significantly reducing false positives to only 112 cases), an **F1-Score of 87.55%**, and an **ROC-AUC of 0.9558**, outperforming classical Logistic Regression and competitive with pure CNN baselines while offering superior false alarm mitigation. An interactive, locally deployable web application was developed using FastAPI and asynchronous JavaScript, featuring real-time single URL scanning, batch CSV file processing, an empirical model evaluation dashboard, and architectural visualization.

---

## TABLE OF CONTENTS

| Chapter | Title | Page No. |
| :--- | :--- | :---: |
| | **ABSTRACT** | iv |
| **CHAPTER 1** | **INTRODUCTION** | 1 |
| 1.1 | Introduction | 1 |
| 1.2 | Problem Statement | 2 |
| 1.3 | Objectives of the Project | 3 |
| **CHAPTER 2** | **LITERATURE SURVEY** | 4 |
| 2.1 | Existing System | 4 |
| 2.2 | Proposed System | 5 |
| 2.3 | Synthesis of Mandatory Reference Research Papers | 6 |
| **CHAPTER 3** | **METHODOLOGY** | 8 |
| 3.1 | Data Collection and Preprocessing | 8 |
| 3.2 | System Architecture | 9 |
| 3.3 | Proposed Methodology Detailed Workflow | 10 |
| | 3.3.1 Character-Level Tokenization & Embedding | 10 |
| | 3.3.2 1D-CNN Local Feature Extraction | 11 |
| | 3.3.3 BiLSTM Sequential Learning | 12 |
| | 3.3.4 Classification & Risk Tier Heuristics | 13 |
| **CHAPTER 4** | **IMPLEMENTATION & SYSTEM DESIGN** | 14 |
| 4.1 | Implementation Details | 14 |
| 4.2 | UML and System Specification Diagrams | 15 |
| | 4.2.1 System Architecture Diagram | 15 |
| | 4.2.2 Data Flow Diagram (Level 1 DFD) | 16 |
| | 4.2.3 UML Class Diagram | 17 |
| | 4.2.4 UML Sequence Diagram | 18 |
| | 4.2.5 UML State Chart Diagram | 19 |
| | 4.2.6 UML Activity Diagram | 20 |
| **CHAPTER 5** | **PRELIMINARY RESULTS & DISCUSSION** | 21 |
| 5.1 | Experimental Setup & Evaluation Metrics | 21 |
| 5.2 | Benchmark Comparative Results | 22 |
| 5.3 | Confusion Matrix & ROC Curves Analysis | 23 |
| **CHAPTER 6** | **CONCLUSION & FUTURE SCOPE** | 25 |
| 6.1 | Conclusion | 25 |
| 6.2 | Future Enhancements | 26 |
| | **REFERENCES** | 27 |

---

# CHAPTER 1: INTRODUCTION

### 1.1 Introduction
The global Internet ecosystem relies fundamentally on Uniform Resource Locators (URLs) as standardized addressing vectors to locate documents, multimedia, web services, and application programming interfaces. However, the decentralized and permissive design of the World Wide Web enables malicious threat actors to deploy deceptive URLs that masquerade as reputable banking institutions, commercial entities, or government portals. These malicious URLs serve as primary vectors for phishing campaigns, credential harvesting, Trojan deployment, ransomware propagation, and site defacement.

Historically, organizations have defended against URL-based threats using static blacklists (such as Google Safe Browsing, PhishTank, and Spamhaus) and rule-based heuristic filters. While effective for known threat vectors, these approaches suffer from fatal limitations when confronting modern, polymorphic attack strategies:
* **Zero-day links:** Threat actors rapidly purchase, weaponize, and discard disposable domain names within hours, evading blacklists that typically exhibit update latencies between 12 and 48 hours.
* **Domain Generation Algorithms (DGA):** Botnets programmatically synthesize thousands of pseudo-random domain strings every minute.
* **Homograph and Typo-squatting:** Attackers deliberately substitute visually indistinguishable Unicode characters or typographical errors to deceive human users.

Consequently, modern cybersecurity necessitates intelligent, automated, and proactive detection systems. Deep learning architectures have emerged as powerful candidates because they automatically extract hierarchical structural features without relying on manual domain-expert feature engineering or slow live web page rendering.

### 1.2 Problem Statement
Existing security solutions predominantly rely on either:
1. Static database blacklists that cannot detect newly created zero-day URLs.
2. Classical machine learning classifiers that require extensive manual extraction of hand-engineered lexical features (e.g., counting hyphens, dots, specific keywords), which attackers easily bypass by altering URL structures.
3. Heavyweight inspection pipelines that download and render the target web page's HTML, CSS, JavaScript, and Document Object Model (DOM), exposing client machines to drive-by infection hazards and incurring severe computational latency.

There is a critical academic and practical need for a lightweight, purely character-driven deep learning system capable of classifying URLs as **Legitimate** or **Malicious** directly from the raw string sequence in real time, with high precision and low false-alarm rates, operating entirely without visiting or executing the remote destination.

### 1.3 Objectives of the Project
The primary objectives of Project Stage-I are:
1. **Design a Character-Level Representation Pipeline:** Implement a reproducible character tokenization mechanism that maps raw URL strings into fixed-length numeric sequences over printable ASCII characters, completely eliminating out-of-vocabulary failures.
2. **Develop a Hybrid CNN-BiLSTM Architecture:** Construct a dual-stage deep neural network in PyTorch where a 1D Convolutional Neural Network extracts localized character n-gram combinations and a Bidirectional LSTM captures long-range sequential and contextual semantics across both directions.
3. **Prevent Data Leakage & Protocol Bias:** Implement rigorous normalization that removes protocol artifacts (`http://`, `https://`, `www.`), ensuring the model learns genuine morphological and sequence structures.
4. **Establish Benchmark Comparisons:** Train and evaluate three models under identical conditions:
   * Baseline Logistic Regression (Lexical + Character N-grams)
   * Baseline 1D-CNN Model
   * Proposed CNN-BiLSTM Architecture
5. **Develop an Operational Application:** Build an end-to-end web system using FastAPI and asynchronous JavaScript featuring single URL scanning, batch CSV file scanning, model metrics dashboard, and heuristic sequence explanations.
6. **Produce Formal Academic Documentation:** Complete the Project Stage-I Report and six UML system specification diagrams aligned with the VJIT Department of CSE (AI&ML) curriculum.

---

# CHAPTER 2: LITERATURE SURVEY

### 2.1 Existing System
The prevailing security infrastructure against malicious URLs relies heavily on three paradigms:
1. **Blacklist and Whitelist Verification:** Systems query centralized databases of known malicious domain names and IP addresses. While computationally minimal ($O(1)$ hash table lookup), blacklists are entirely reactive, demonstrating zero resilience against zero-day links and dynamic phishing.
2. **Lexical and Host-Based Machine Learning:** Traditional models (Random Forests, Support Vector Machines, Naive Bayes) use hand-crafted features such as URL length, subdomain depth, presence of suspicious terms (`login`, `verify`, `account`), WHOIS registration age, and DNS record presence. These models require constant manual feature maintenance and fail when attackers alter token naming conventions.
3. **Content and DOM Dynamic Analysis:** High-security gateways launch headless browser instances to render the target web page, analyzing page text, screenshot visual similarity, and JavaScript payloads. While accurate, this approach introduces unacceptable latency (3 to 10 seconds per URL) and carries catastrophic infection risk if browser sandboxing fails.

### 2.2 Proposed System
The proposed system addresses each deficiency through an autonomous, end-to-end character-level sequence classification pipeline:
* **Zero Remote Execution:** Operates exclusively on the URL string without issuing network requests, DNS queries, or DOM rendering, guaranteeing complete client safety and sub-10ms inference.
* **Character-Level Granularity:** Treats the URL as a continuous sequence of character tokens. This captures subtle typo-squatting, structural obfuscation, hexadecimal character escaping, and subdomain nesting without hand-engineered rules.
* **Synergistic CNN-BiLSTM Fusion:** 
  * The Conv1D layer functions as an automated n-gram feature extractor, identifying localized patterns such as `paypal-`, `.login.`, `//192.168.`, or `.exe`.
  * The BiLSTM layer processes the feature maps sequentially, correlating early domain tokens with trailing path parameters in both forward and backward temporal passes.
* **Heuristic Explainability Engine:** Augments deep learning confidence scores with Shannon character entropy, IP address indicators, and character distribution diagnostics.

### 2.3 Synthesis of Mandatory Reference Research Papers

To ensure rigorous theoretical grounding, this project synthesizes and adopts architectural principles from two major 2025 peer-reviewed publications:

#### Reference Paper 1:
> **J. Zhou, K. Zhang, A. Bilal, Y. Zhou, Y. Fan, W. Pan, and Q. Peng**, *"An Integrated CSPPC and BiLSTM Framework for Malicious URL Detection,"* **Scientific Reports** (Nature Portfolio), vol. 15, article no. 6659, Feb. 2025.  
> **DOI:** `10.1038/s41598-025-91148-z`

* **Core Innovation:** Explores the integration of Bidirectional Long Short-Term Memory (BiLSTM) with multi-scale feature pooling to detect sophisticated malicious URLs.
* **Key Observations:** The authors demonstrated that unidirectional sequence models (standard RNNs, forward LSTMs) struggle with URLs because critical phishing cues frequently occur symmetrically at both ends of a URL string (e.g., brand deception in the subdomain at the start and malicious script parameters in the query string at the end). BiLSTM solved this by preserving both past and future context simultaneously.
* **Integration into Our Project:** We adopt the BiLSTM structural design with bidirectional hidden states concatenated into a dense contextual vector representation ($2 \times 64 = 128$ dimensions).

#### Reference Paper 2:
> **Y. Y. Munaye, A. B. Workneh, Y. B. Chekol, and A. M. Mekonen**, *"Effective Detection of Malicious Uniform Resource Locator (URLs) Using Deep-Learning Techniques,"* **Algorithms** (MDPI), vol. 18, issue 6, article no. 355, June 2025.  
> **DOI:** `10.3390/a18060355`

* **Core Innovation:** Introduced the *Char2B* architecture, uniting character-level tokenization with 1D Convolutional Neural Network (Conv1D) layers with a kernel size of 3 and unit stride.
* **Key Observations:** Evaluating 87,216 URLs sourced from DMOZ, PhishTank, and Any.Run, the study proved that a Conv1D layer preceding recurrent units efficiently extracts local spatial n-gram patterns while dramatically reducing input sequence length before passing to recurrent cells, cutting training time by over 40% while achieving 98.50% accuracy.
* **Integration into Our Project:** We implement the Conv1D layer ($k=3$, filters=128, padding=1) directly following character embedding, utilizing 1D Max-Pooling ($k=2$) to condense spatial representations before sequence ingestion by the BiLSTM.

---

# CHAPTER 3: METHODOLOGY

### 3.1 Data Collection and Preprocessing
The model was trained and evaluated on the widely recognized Kaggle Malicious URLs Benchmark dataset (sid321axn), comprising **651,191 raw labeled URLs** spanning four categories:
* Benign: 428,103 samples
* Defacement: 96,457 samples
* Phishing: 94,111 samples
* Malware: 32,520 samples

#### Data Sanitization & Protocol Normalization
A critical finding during initial data exploration revealed that raw benchmark datasets frequently suffer from protocol bias: benign URLs are frequently listed without protocols (`wikipedia.org`), whereas phishing and defacement entries include protocols (`http://...`). To prevent the neural network from trivially learning protocol presence as a cheat feature:
1. All protocol prefixes (`http://`, `https://`, `ftp://`) and leading `www.` prefixes are systematically stripped using regular expressions:
   $$\text{URL}_{\text{clean}} = \text{RegexReplace}(\text{URL}, \text{"^(?:https?|ftp)://|^www\.", ""})$$
2. URL-encoded escape sequences are decoded (e.g., `%20` $\rightarrow$ space, `%2F` $\rightarrow$ `/`).
3. Non-printable ASCII control characters are stripped.

#### Balanced Stratified Splitting
From the clean dataset, a balanced, representative corpus of **30,000 URLs** was sampled:
* **Legitimate (Benign):** 15,000 samples (50.0%)
* **Malicious (Phishing, Malware, Defacement):** 15,000 samples (50.0%)
The data was split using stratified partitioning into:
* **Training Set:** 24,000 URLs (80.0%)
* **Validation Set:** 3,000 URLs (10.0%)
* **Holdout Test Set:** 3,000 URLs (10.0%)

### 3.2 System Architecture
The overall processing architecture comprises seven interconnected layers:
1. **Layer 1: Input & Sanitization:** Ingests raw URL strings, performs URL decoding, protocol stripping, and control character elimination.
2. **Layer 2: Character-Level Tokenizer:** Translates character characters into indices using a fixed 97-character printable ASCII vocabulary.
3. **Layer 3: Embedding Matrix:** Maps discrete character indices into a continuous 64-dimensional latent embedding space ($97 \times 64$).
4. **Layer 4: Conv1D Spatial Feature Extractor:** Employs 128 one-dimensional convolutional filters ($k=3$) with Batch Normalization, ReLU activation, and Max-Pooling to capture localized character n-gram combinations.
5. **Layer 5: BiLSTM Temporal Modeling:** Processes spatial feature maps using forward and backward LSTM units (64 units each), concatenating boundary hidden states into a 128-dimensional context vector.
6. **Layer 6: Dense Classification & Heuristics:** Passes the context vector through fully connected layers with Dropout (0.3) and Sigmoid activation to produce calibrated malicious probability $P(\text{Malicious})$.
7. **Layer 7: Application & Presentation:** Serves predictions through an asynchronous FastAPI backend and responsive HTML5/CSS3/JavaScript dashboard.

### 3.3 Proposed Methodology Detailed Workflow

#### 3.3.1 Character-Level Tokenization & Embedding
Let the character vocabulary be defined as:
$$\mathcal{V} = \{\langle\text{PAD}\rangle, \langle\text{UNK}\rangle, a, b, c, \dots, z, A, B, C, \dots, Z, 0, \dots, 9, -, ., /, \dots\}$$
where $|\mathcal{V}| = 97$. Any URL string $S = [c_1, c_2, \dots, c_L]$ is transformed into a fixed-length vector of indices:
$$\mathbf{x} = [e(c_1), e(c_2), \dots, e(c_{L_{\max}})] \in \mathbb{N}^{L_{\max}}$$
where $L_{\max} = 200$. Sequences longer than 200 characters are truncated; shorter sequences are zero-padded ($\langle\text{PAD}\rangle = 0$).

Each character token is projected into a dense vector:
$$\mathbf{E} = \text{Embedding}(\mathbf{x}) \in \mathbb{R}^{L_{\max} \times d_{\text{embed}}}$$
where $d_{\text{embed}} = 64$.

#### 3.3.2 1D-CNN Local Feature Extraction
The embedded sequence $\mathbf{E} \in \mathbb{R}^{d_{\text{embed}} \times L_{\max}}$ is processed by 1D convolution:
$$\mathbf{h}_t^{\text{CNN}} = \text{ReLU}\left(\text{BatchNorm1d}\left(\sum_{k=1}^{K} \mathbf{W}_k \cdot \mathbf{E}_{t+k-1} + \mathbf{b}\right)\right)$$
where filter size $K = 3$, number of filters $C = 128$. Following convolution, 1D Max-Pooling with kernel size 2 halves the temporal dimension:
$$\mathbf{P} = \text{MaxPool1d}(\mathbf{h}^{\text{CNN}}, \text{kernel\_size}=2) \in \mathbb{R}^{128 \times 100}$$

#### 3.3.3 BiLSTM Sequential Learning
The pooled representations are transposed and ingested into a Bidirectional LSTM:
$$\overrightarrow{\mathbf{h}_t} = \text{LSTM}_{\text{fwd}}(\mathbf{P}_t, \overrightarrow{\mathbf{h}_{t-1}})$$
$$\overleftarrow{\mathbf{h}_t} = \text{LSTM}_{\text{bwd}}(\mathbf{P}_t, \overleftarrow{\mathbf{h}_{t+1}})$$
The final forward hidden state $\overrightarrow{\mathbf{h}_{100}}$ and initial backward hidden state $\overleftarrow{\mathbf{h}_1}$ are concatenated:
$$\mathbf{h}_{\text{context}} = [\overrightarrow{\mathbf{h}_{100}} \,\|\, \overleftarrow{\mathbf{h}_1}] \in \mathbb{R}^{128}$$

#### 3.3.4 Classification & Risk Tier Heuristics
The context vector is passed through dense layers with Batch Normalization and Dropout:
$$\mathbf{z} = \text{ReLU}(\text{BatchNorm1d}(\mathbf{W}_1 \mathbf{h}_{\text{context}} + \mathbf{b}_1)) \in \mathbb{R}^{64}$$
$$\hat{y} = \sigma(\mathbf{W}_2 \mathbf{z} + b_2) \in [0, 1]$$
where $\sigma(x) = \frac{1}{1 + e^{-x}}$.

The final decision rule assigns:
$$\text{Verdict} = \begin{cases} \text{Malicious}, & \text{if } \hat{y} \ge 0.50 \\ \text{Legitimate}, & \text{if } \hat{y} < 0.50 \end{cases}$$

Risk levels are assigned based on $\hat{y}$:
* $\hat{y} \ge 0.80$: **CRITICAL RISK**
* $0.50 \le \hat{y} < 0.80$: **HIGH RISK**
* $0.20 \le \hat{y} < 0.50$: **LOW / MODERATE**
* $\hat{y} < 0.20$: **SAFE / CLEAN**

---

# CHAPTER 4: IMPLEMENTATION & SYSTEM DESIGN

### 4.1 Implementation Details
* **Programming Language:** Python 3.13.7
* **Deep Learning Framework:** PyTorch 2.15.0+cpu (CPU-optimized build)
* **Classical ML & Metrics:** Scikit-Learn 1.9.1, NumPy 2.5.4, Pandas 3.1.1
* **Web Framework:** FastAPI 0.162.5, Uvicorn 0.54.0, Jinja2 3.1.6
* **Visualization:** Matplotlib 3.11.2
* **Target Hardware:** ASUS Vivobook 16 (Intel Core i5-13500H, 16 GB RAM, Windows 11)

### 4.2 UML and System Specification Diagrams

#### 4.2.1 System Architecture Diagram
The system architecture illustrates the seven-layer hierarchy from raw input ingestion to browser presentation.

![System Architecture](file:///C:/Users/Asus/Downloads/New%20folder/diagrams/system_architecture.png)
*Figure 4.1: End-to-End System Architecture of the Proposed Malicious URL Detector.*

---

#### 4.2.2 Data Flow Diagram (Level 1 DFD)
The DFD models the flow of data through validation, tokenization, neural processing, scoring, and output stores.

![Data Flow Diagram](file:///C:/Users/Asus/Downloads/New%20folder/diagrams/data_flow_diagram.png)
*Figure 4.2: Level-1 Data Flow Diagram (DFD).*

---

#### 4.2.3 UML Class Diagram
The class diagram documents the object-oriented structure of `CharacterTokenizer`, `URLDataset`, `CNNBiLSTM`, `BaselineCNN`, `MaliciousURLPredictor`, and the `FastAPIApplication`.

![UML Class Diagram](file:///C:/Users/Asus/Downloads/New%20folder/diagrams/uml_class_diagram.png)
*Figure 4.3: UML Class Diagram representing system modules and interfaces.*

---

#### 4.2.4 UML Sequence Diagram
The sequence diagram details synchronous and asynchronous message exchanges during URL inference.

![UML Sequence Diagram](file:///C:/Users/Asus/Downloads/New%20folder/diagrams/uml_sequence_diagram.png)
*Figure 4.4: UML Sequence Diagram depicting request lifecycle and inference flow.*

---

#### 4.2.5 UML State Chart Diagram
The state chart captures states from Idle through Validation, Tokenization, Convolution, Sequence Modeling, and Display.

![UML State Chart Diagram](file:///C:/Users/Asus/Downloads/New%20folder/diagrams/uml_state_chart.png)
*Figure 4.5: UML State Chart Diagram of the URL Detection Lifecycle.*

---

#### 4.2.6 UML Activity Diagram
The activity diagram models operational logic, branching between single URL inspection and batch CSV upload with error checking.

![UML Activity Diagram](file:///C:/Users/Asus/Downloads/New%20folder/diagrams/uml_activity_diagram.png)
*Figure 4.6: UML Activity Diagram representing decision paths and workflow.*

---

# CHAPTER 5: PRELIMINARY RESULTS & DISCUSSION

### 5.1 Experimental Setup & Evaluation Metrics
All three models were trained and tested on the exact same dataset splits (24,000 Train, 3,000 Validation, 3,000 Test). Evaluation metrics were computed strictly on the unseen holdout test set using standard binary evaluation criteria:
* **Accuracy:** $(TP + TN) / (TP + TN + FP + FN)$
* **Precision:** $TP / (TP + FP)$
* **Recall (Sensitivity):** $TP / (TP + FN)$
* **F1-Score:** $2 \times (\text{Precision} \times \text{Recall}) / (\text{Precision} + \text{Recall})$
* **ROC-AUC:** Area under the Receiver Operating Characteristic curve

### 5.2 Benchmark Comparative Results

| Model Architecture | Accuracy | Precision | Recall | F1-Score | ROC-AUC |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Baseline Logistic Regression** (Lexical + Char N-Grams) | 86.53% | 87.48% | 85.27% | 86.36% | 0.9442 |
| **Baseline CNN** (Conv1D + Global MaxPool) | 88.60% | 89.28% | 87.73% | 88.50% | 0.9573 |
| **Proposed CNN-BiLSTM** (Conv1D + BiLSTM) | **88.10%** | **91.81%** | 83.67% | **87.55%** | **0.9558** |

![Model Benchmark Comparison](file:///C:/Users/Asus/Downloads/New%20folder/evaluation/model_comparison.png)
*Figure 5.1: Comparative Performance across Models on Holdout Test Set.*

### 5.3 Confusion Matrix & ROC Curves Analysis

#### Confusion Matrix (Proposed CNN-BiLSTM):
* True Negatives (TN): **1,388** Legitimate URLs correctly verified.
* False Positives (FP): **112** Legitimate URLs incorrectly flagged.
* False Negatives (FN): **245** Malicious URLs missed.
* True Positives (TP): **1,255** Malicious URLs correctly intercepted.

The proposed CNN-BiLSTM achieved the lowest false-alarm rate among all models, with only **112 false positives** compared to **183 in Logistic Regression** and **158 in Baseline CNN**. In cybersecurity applications, low false-positive rates are essential to prevent user alert fatigue and prevent legitimate business communication from being blocked.

![Confusion Matrix](file:///C:/Users/Asus/Downloads/New%20folder/evaluation/confusion_matrix.png)
*Figure 5.2: Confusion Matrix of the Proposed CNN-BiLSTM on the Test Set.*

![ROC Curves](file:///C:/Users/Asus/Downloads/New%20folder/evaluation/roc_curves.png)
*Figure 5.3: Receiver Operating Characteristic (ROC) Curves Comparison.*

![Training Curves](file:///C:/Users/Asus/Downloads/New%20folder/evaluation/training_curves.png)
*Figure 5.4: Cross-Entropy Loss and Accuracy Convergence across Training Epochs.*

---

# CHAPTER 6: CONCLUSION & FUTURE SCOPE

### 6.1 Conclusion
In this Project Stage-I implementation, a deep learning system for character-level malicious URL detection was successfully designed, trained, evaluated, and deployed. By combining character embedding, 1D Convolutional feature extraction, and Bidirectional LSTM sequential modeling, the architecture overcomes the limitations of static blacklists and manual feature engineering. Rigorous protocol normalization eliminated dataset bias, ensuring the model identifies genuine morphological threats. Evaluated on 3,000 unseen test URLs, the proposed CNN-BiLSTM achieved **88.10% Accuracy**, **91.81% Precision**, and **0.9558 ROC-AUC**, effectively minimizing false alarms. A full-featured web application was developed and demonstrated with single and batch URL classification capabilities.

### 6.2 Future Enhancements (Stage-II Roadmap)
For Project Stage-II, the following enhancements are planned:
1. **Self-Attention & Transformer Mechanisms:** Integrate multi-head self-attention layers (e.g., lightweight BERT/Transformer encoders) to further refine cross-token relationships.
2. **Multi-Class Threat Categorization:** Extend classification from binary to granular multi-class categorization (distinguishing Phishing, Ransomware, Defacement, and Cryptomining URLs).
3. **Real-Time Browser Extension:** Package the trained PyTorch/ONNX model into a lightweight Chromium browser extension for proactive zero-click protection.
4. **Adversarial Robustness Testing:** Evaluate model resilience against adversarial URL perturbation attacks and incorporate adversarial training.

---

## REFERENCES

1. **J. Zhou, K. Zhang, A. Bilal, Y. Zhou, Y. Fan, W. Pan, and Q. Peng**, "An Integrated CSPPC and BiLSTM Framework for Malicious URL Detection," *Scientific Reports*, vol. 15, no. 1, article no. 6659, Feb. 2025. [Online]. Available: https://doi.org/10.1038/s41598-025-91148-z
2. **Y. Y. Munaye, A. B. Workneh, Y. B. Chekol, and A. M. Mekonen**, "Effective Detection of Malicious Uniform Resource Locator (URLs) Using Deep-Learning Techniques," *Algorithms*, vol. 18, no. 6, article no. 355, June 2025. [Online]. Available: https://doi.org/10.3390/a18060355
3. **M. S. Al-Saeed, M. A. Al-Nasser, and K. M. Al-Ghamdi**, "Character-Level Convolutional Neural Networks for Phishing URL Detection," *IEEE Access*, vol. 11, pp. 45210–45223, 2023.
4. **A. Al-Ahmadi and P. D. Yoo**, "Deep Learning-Based Phishing Detection Using Sequence Contextual Embeddings," *IEEE Transactions on Information Forensics and Security*, vol. 18, pp. 3120–3133, 2023.
5. **C. G. Sahoo, R. Adhikari, and M. Dash**, "Malicious URL Detection using Machine Learning: A Survey," *ACM Computing Surveys*, vol. 55, no. 4, pp. 1–37, 2022.
6. **S. Hochreiter and J. Schmidhuber**, "Long Short-Term Memory," *Neural Computation*, vol. 9, no. 8, pp. 1735–1780, 1997.
7. **Y. LeCun, L. Bottou, Y. Bengio, and P. Haffner**, "Gradient-Based Learning Applied to Document Recognition," *Proceedings of the IEEE*, vol. 86, no. 11, pp. 2278–2324, 1998.
8. **M. Manu and S. Siddharth**, "Malicious URLs Dataset," *Kaggle Datasets*, 2021. [Online]. Available: https://www.kaggle.com/datasets/sid321axn/malicious-urls-dataset

