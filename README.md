# 🧩 Understanding the Usability of Deep Learning Frameworks: A Comprehensive Study

This repository contains the **datasets, scripts, and experimental materials** used in our study on the **usability of deep learning frameworks** — comparing *PyTorch*, *TensorFlow*, and *MindSpore* across multiple usability dimensions.
---

## 📘 Repository Structure

```text
├── Part 1  
│   ├── FSE2026Usability_RQ1.md  
│   ├── commit.py  
│   ├── pytorch_hardware.py  
│   └── pytorch_ops.py  
│  
├── Part 2  
│   ├── mindspore  
│   │   ├── 2023  
│   │   │   ├── Usability_filtered_issues.xlsx  
│   │   │   └── total_issues.xlsx  
│   │   ├── 2024  
│   │   │   ├── Usability_filtered_issues.xlsx  
│   │   │   └── total_issues.xlsx  
│   │   ├── 2025  
│   │   │   ├── Usability_filtered_issues.xlsx  
│   │   │   └── total_issues.xlsx  
│  
│   ├── pytorch  
│   │   ├── 2023  
│   │   │   ├── Usability_filtered_issues.xlsx  
│   │   │   └── total_issues.xlsx  
│   │   ├── 2024  
│   │   │   ├── Usability_filtered_issues.xlsx  
│   │   │   └── total_issues.xlsx  
│   │   ├── 2025  
│   │   │   ├── Usability_filtered_issues.xlsx  
│   │   │   └── total_issues.xlsx  
│  
│   ├── tensorflow  
│   │   ├── 2023  
│   │   │   ├── Usability_filtered_issues.xlsx  
│   │   │   └── total_issues.xlsx  
│   │   ├── 2024  
│   │   │   ├── Usability_filtered_issues.xlsx  
│   │   │   └── total_issues.xlsx  
│   │   ├── 2025  
│   │   │   ├── Usability_filtered_issues.xlsx  
│   │   │   └── total_issues.xlsx  

│  
│   └── tags  
│   │   ├── mindspore  
│   │   │   ├── Functionality bug Tags.txt  
│   │   │   └── Usability Tags.txt  
│   │   ├── pytorch  
│   │   │   ├── Functionality bug Tags.txt  
│   │   │   └── Usability Tags.txt  
│   │   └── tensorflow  
│   │       ├── Functionality bug Tags.txt  
│   │       └── Usability Tags.txt   

│  
├── Part 3  
│   ├── Experiment Guide- MindSpore Usability Testing.md  
│   ├── Experiment Guide- PyTorch Usability Testing.md  
│   ├── Experiment Guide- TensorFlow Usability Testing.md  
│   ├── Time.xlsx  
│   ├── Usability Issues.md  
│   ├── User Experience.xlsx  
│   └── Volunteers.xlsx  
│  
└── README.md  

```

---
## 🧾 Part 1 — Framework Ecosystem Investigation
This part provides the measurement design and empirical data for evaluating deep learning framework usability, detailing the hierarchy of Dimensions, Evaluation Aspects, and Indicators used to assess and compare PyTorch, TensorFlow, and MindSpore across five key perspectives.
### 📂 Repository Structure

| File                          | Description                                                                                                                                                                                   |
| ----------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **`FSE2026Usability_RQ1.md`** | Main documentation of the usability study. Describes all *Dimensions → Aspects → Indicators* with detailed measurements for PyTorch, TensorFlow, and MindSpore.                               |
| **`commit.py`**               | Gitee commit counter. Queries repository commit statistics via the Gitee REST API to measure community activity.                                     |
| **`pytorch_ops.py`**          | Collects the total number of operators from the official PyTorch YAML definition file, providing the operator extensiveness metric.              |
| **`pytorch_hardware.py`**     | Examines hardware-specific operator registration (CUDA / XLA dispatch keys) within PyTorch to compute **hardware coverage** (GPU, TPU / XLA).|

---

### ⚙️ Usage

#### 1. Environment Setup

```bash
# Recommended environment
pip install torch requests pyyaml
```

#### 2. Count PyTorch Operators

```bash
python pytorch_ops.py
```

#### 3. Analyze PyTorch Hardware Coverage

```bash
# Ensure 'native_functions.yaml' is downloaded to the working directory.
# Outputs the number of operators supporting CUDA and XLA (TPU) dispatch backends.
python pytorch_hardware.py
```

#### 4. Measure Gitee Commit Activity

```bash
python commit.py
```

```python
#Adjust parameters in the script:
count_commits_gitee("mindspore", "mindspore", 2025, token="YOUR_TOKEN")
```
---

## 🧾 Part 2 — Framework Community Investigation
This part includes the **total_issues**, the **Usability_filtered_issues**, and the **manual tagging schema** for each framework from 2023–2025.
### 📂 Repository Structure

- Each framework folder (`mindspore`, `pytorch`, `tensorflow`) is organized by year.  
  - `total_issues.xlsx`: all retrieved issues for that year.  
  - `Usability_filtered_issues.xlsx`: issues filtered and identified as usability-related.  
- The `tags` folder provides manually curated labels:  
  - `Functionality bug Tags.txt`  
  - `Usability Tags.txt`


## 🧾 Part 3 — Framework User Study

This part records **user experiments** and **volunteer-based usability validation**, focusing on practical challenges during framework usage.

### 📂 Files and Descriptions

| File | Description |
|------|--------------|
| **Experiment Guide- MindSpore Usability Testing.md** | Experiment guide for MindSpore usability testing. |
| **Experiment Guide- PyTorch Usability Testing.md** | Experiment guide for PyTorch usability testing. |
| **Experiment Guide- TensorFlow Usability Testing.md** | Experiment guide for TensorFlow usability testing. |
| **Usability Issues.md** | Documents all identified usability problems and their detailed descriptions, categorized into three parts based on issue types. Due to the double-blind review policy, all original issue links have been anonymized. |
| **User Experience.xlsx** |Summarize participant feedback under **Using LLM** and **Not Using LLM** conditions for PyTorch, TensorFlow, and MindSpore. |
| **Time.xlsx** | Records the time consumption of participants across three experimental stages — **Environment Setup**, **Model Construction**, and **Execution & Debugging** — under both **Using LLM** and **Not Using LLM** conditions. |
| **Volunteers.xlsx** | Contains demographic and background information of all participants, including **Gender**, **Grade**, **DL Framework**, and **Group** assignments. |

