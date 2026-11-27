# VIDYA JYOTHI INSTITUTE OF TECHNOLOGY
### (An Autonomous Institution)
[Accredited by NAAC & NBA, Approved by AICTE New Delhi & Permanently Affiliated to JNTUH Hyderabad]

## DEPARTMENT OF CSE (AI & ML)
### PROJECT STAGE I — Weekly Project Review Form

---

| **Field** | **Details** |
| :--- | :--- |
| **Year & Section:** | IV Year B.Tech CSE (AI&ML) - Section A / B |
| **Date:** | 13-11-2026 |
| **Batch No:** | BATCH_NO (e.g., Batch 12) |
| **Project Title:** | **Deep Learning-Based Detection of Malicious URLs Using Character-Level Representation** |
| **Name of the Project Guide:** | Guide Name, Designation |

---

### Batch Student Details

| S.No. | Roll No. | Student Name |
| :---: | :---: | :--- |
| 1 | `ROLL_NO_1` | `STUDENT_1_NAME` |
| 2 | `ROLL_NO_2` | `STUDENT_2_NAME` |
| 3 | `ROLL_NO_3` | `STUDENT_3_NAME` |
| 4 | `ROLL_NO_4` | `STUDENT_4_NAME` |

---

### Progress (By Students)
1. Performed thorough literature survey analyzing foundational 2025 papers (Nature Scientific Reports & MDPI Algorithms) on character-level representations and sequence modeling for malicious URL detection.
2. Acquired and cleaned Kaggle Malicious URLs benchmark dataset (651,191 raw URLs); designed protocol-invariant preprocessing removing `http://`, `https://`, and `www.` to eliminate dataset artifact bias.
3. Implemented character-level tokenizer over 97 printable ASCII characters with truncation and padding ($L_{\max}=200$).
4. Developed and trained three distinct model architectures in PyTorch and Scikit-Learn: Baseline Logistic Regression, Baseline 1D-CNN, and Proposed CNN-BiLSTM.
5. Successfully evaluated models on holdout test set (3,000 URLs), achieving 88.10% accuracy and 91.81% precision with low false alarm rates.
6. Designed and rendered six mandatory UML and architectural specification diagrams.
7. Developed an interactive, locally runnable FastAPI web application supporting real-time single URL scanning, batch CSV file scanning, and evaluation dashboard.

---

### Milestones Reached (By Students)
* **Milestone 1 (Completed):** Problem Formulation, Literature Survey & Feasibility Study.
* **Milestone 2 (Completed):** Dataset Acquisition, Normalization & Character Tokenization.
* **Milestone 3 (Completed):** Model Implementation (CNN-BiLSTM) and Baseline Benchmark Training.
* **Milestone 4 (Completed):** Empirical Evaluation, Confusion Matrix & ROC Curve Generation.
* **Milestone 5 (Completed):** Working Web Application Prototype (FastAPI + Asynchronous UI).
* **Milestone 6 (Completed):** Project Stage-I Draft Report & Weekly Review Documentation.

---

**Students meeting the guide in regular to share the project status?**  
&emsp;&emsp;**[ X ] Yes** &emsp;&emsp;&emsp;&emsp; **[ &nbsp; ] No**

---

### By Project Guide

| Roll No. | Remarks |
| :---: | :--- |
| `ROLL_NO_1` | Good progress in character-level tokenizer design and PyTorch CNN-BiLSTM implementation. |
| `ROLL_NO_2` | Commendable effort in dataset cleaning, protocol normalization, and data loader engineering. |
| `ROLL_NO_3` | Successfully executed baseline model training (Logistic Regression & CNN) and metric evaluation. |
| `ROLL_NO_4` | Well-structured FastAPI backend and responsive web application with batch CSV scanning. |

---

### Suggestions by Project Guide:
1. Proceed with preparation for Stage-I internal examination viva-voce presentation.
2. Emphasize how the character-level CNN-BiLSTM hybrid framework avoids manual feature engineering and defeats zero-day homograph attacks during technical explanations.
3. For Stage-II, explore incorporating self-attention mechanisms and multi-class classification (phishing vs malware vs defacement).

---

<br><br><br>
**Project Guide** &emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp; **Mini Project Coordinator** &emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp; **HOD - CSE (AI&ML)**  
(Guide Name) &emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp;&emsp; **Dr. N. Anusha**

