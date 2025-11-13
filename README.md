# AAIF-Ethical-CyberDefense
Official repository for the Agentic AI Framework (AAIF): a governance-aware, policy-driven architecture for ethical cyber defense. Includes dataset preprocessing, model training, policy integration, and reproducibility scripts.

# Agentic AI Framework (AAIF) for Ethical Cyber Defense

This repository hosts the full implementation of the **Agentic AI Framework (AAIF)**, a policy-aware, governance-integrated system designed for ethically accountable cyber defense. The project operationalizes the NIST AI Risk Management Framework (AI RMF 2.0) within machine learning-based intrusion detection.

## 📘 Citation
If you use this framework in your research, please cite:
> Adabara, I., Olaniyi, S. B., Nuhu, A. S., Ibrahim, D. Y., & Maninti, V. (2025). *Design of an Agentic AI Framework for Policy-Aware and Ethical Cyber Defense.*

## 🧠 Framework Overview
The AAIF integrates:
- Machine Learning / Deep Learning models for network intrusion detection
- YAML-based ethical governance policies aligned with NIST AI RMF 2.0
- Audit and traceability layers for explainable and compliant AI behavior

## 📂 Project Structure
See `/notebooks` for training and inference scripts, and `/governance/policies` for policy configuration examples.

## ⚙️ Reproducibility
Create the environment using:
```bash
conda env create -f environment.yml
conda activate aaif-env
AAIF-Ethical-CyberDefense/
├── data/
│   ├── raw/                 # Unprocessed CICIDS2017 data
│   ├── processed/           # Cleaned and feature-engineered data
│   └── splits/              # Train/test partitions
├── models/                  # Trained model checkpoints
├── governance/
│   └── policies/            # YAML & JSON governance rules
├── notebooks/
│   ├── 01_load_preprocess.ipynb
│   ├── 02_train_baselines.ipynb
│   ├── 03_train_dnn.ipynb
│   ├── 04_agentic_inference.ipynb
│   └── 05_eval_metrics.ipynb
├── environment.yml          # Conda reproducibility file
├── LICENSE                  # MIT license file
├── README.md                # Repository overview
└── requirements.txt         # (optional)

python notebooks/05_eval_metrics.ipynb

📊 Dataset

CICIDS2017 dataset is publicly available at:
https://www.unb.ca/cic/datasets/ids-2017.html


---

### 🧬 **Step 5: Update Your Paper**

Once the repository is public, replace this line in your manuscript:

> 🔗 https://github.com/YourRepositoryLinkHere  
with  
> 🔗 https://github.com/ibrahimadabara01/AAIF-Ethical-CyberDefense

This will make your *Reproducibility and Artifact Availability* section fully compliant with **Frontiers**, **IEEE**, and **Elsevier Open Science** requirements.

---

Would you like me to generate the **`README.md`** and **`environment.yml`** files for upload directly to your repository (based on your AAIF setup)? I can make them ready for push.
