# 🔮 Palantir

> **An edge-deployable Machine Learning Network Intrusion Detection System (NIDS) powered by XGBoost.**

> *"The Palantíri were seeing stones capable of observing distant lands."*
> Inspired by Tolkien's legendary artifacts of the Middle Earth, Palantir continuously watches beyond the visible horizon—monitoring network traffic, uncovering hidden threats, and revealing malicious activity before it becomes an incident."

---

# 📖 Overview

Palantir is a **real-time Machine Learning Network Intrusion Detection System (NIDS)** designed to monitor live network traffic and detect malicious activity using an XGBoost classifier trained on the **NSL-KDD** benchmark dataset.

Unlike traditional signature-based IDS solutions, Palantir combines packet inspection, feature engineering, and machine learning to identify suspicious network behaviour—even for attacks that do not exactly match known signatures.

The long-term objective is to deploy the entire system on a **Raspberry Pi**, creating a lightweight, low-power edge intrusion detection device suitable for home labs, IoT environments, and small enterprise networks.

---

# ✨ Features

| Feature                        | Status     | Description                                                     |
| ------------------------------ | ---------- | --------------------------------------------------------------- |
| 📡 Live Packet Capture         | 🚧         | Capture packets from a network interface using Scapy or libpcap |
| 🔬 Feature Extraction          | 🚧         | Generate the 41 NSL-KDD network features                        |
| 🤖 Machine Learning            | 🚧         | XGBoost classifier for intrusion detection                      |
| ⚡ Real-Time Inference          | 🚧         | Low-latency prediction pipeline                                 |
| 📊 Exploratory Data Analysis   | ✅          | Completed initial data exploration and analysis                 |
| 🧹 Data Cleaning               | ✅          | Dataset cleaned and prepared for preprocessing                  |
| ⚙️ Data Preprocessing          | 🚧         | Encoding and preprocessing pipeline in progress                 |
| 📈 Hyperparameter Optimisation | ⏳          | Randomised hyperparameter search with cross-validation          |
| 📝 Alert Logging               | ⏳          | JSON-based logging with timestamps and predictions              |
| 🖥️ REST API                   | 📅 Planned | Expose predictions through an API                               |
| 📈 Dashboard                   | 📅 Planned | Live traffic monitoring dashboard                               |
| 🍓 Raspberry Pi Deployment     | 📅 Planned | Edge deployment for continuous monitoring                       |

---

# 🏗️ System Architecture

```text
                     Internet
                         │
                         ▼
                 Packet Capture
             (Scapy / libpcap)
                         │
                         ▼
              Feature Extraction
                  (41 Features)
                         │
                         ▼
                Data Preprocessing
                         │
                         ▼
                XGBoost Classifier
                         │
              ┌──────────┴──────────┐
              ▼                     ▼
          Benign               Malicious
                                      │
                                      ▼
                         Attack Classification
                                      │
                                      ▼
                            Alert & Event Logger
```

---

# 🧠 Machine Learning Pipeline

```text
              NSL-KDD Dataset
                     │
                     ▼
      Exploratory Data Analysis (EDA)
                     │
                     ▼
              Data Cleaning
                     │
                     ▼
            Data Preprocessing
                     │
                     ▼
          Feature Engineering
                     │
                     ▼
      Hyperparameter Optimisation
                     │
                     ▼
            XGBoost Training
                     │
                     ▼
           Model Evaluation
                     │
                     ▼
          Production Deployment
```

---

# 📂 Repository Structure

```text
palantir/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── models/
│
├── notebooks/
│   ├── 01_data_understanding.ipynb
│   ├── 02_preprocessing.ipynb
│   ├── 03_model_training.ipynb
│   └── 04_model_evaluation.ipynb
│
├── reports/
│   ├── figures/
│   └── tables/
│
├── src/
│   ├── capture/
│   ├── features/
│   ├── ml/
│   ├── utils/
│   └── api/
│
├── tests/
│
├── requirements.txt
│
└── README.md
```

---

# 📊 Dataset

Palantir is trained using the **NSL-KDD** dataset, one of the most widely used benchmark datasets for Network Intrusion Detection Systems.

| Metric            | Value                 |
| ----------------- | --------------------- |
| Training Samples  | 125,973               |
| Testing Samples   | 22,544                |
| Input Features    | 41                    |
| Labels            | Normal + Attack Types |
| Attack Categories | DoS, Probe, R2L, U2R  |

Dataset:

https://www.unb.ca/cic/datasets/nsl.html

---

# 🛠️ Technology Stack

| Component                   | Technology          |
| --------------------------- | ------------------- |
| Programming Language        | Python              |
| High Performance Components | C++17               |
| Machine Learning            | XGBoost             |
| ML Utilities                | scikit-learn        |
| Data Processing             | pandas, NumPy       |
| Visualisation               | Matplotlib, Seaborn |
| Packet Capture              | Scapy / libpcap     |
| Model Persistence           | Joblib              |
| Notebook Environment        | Jupyter             |

---

# 📈 Performance Targets

| Metric         | Target   |
| -------------- | -------- |
| Accuracy       | > 99%    |
| Precision      | > 95%    |
| Recall         | > 95%    |
| F1 Score       | > 0.95   |
| Inference Time | < 10 ms  |
| Model Size     | < 100 MB |

---

# 📚 Project Workflow

The project follows a complete machine learning lifecycle.

* ✅ Data exploration and understanding
* ✅ Exploratory Data Analysis (EDA)
* ✅ Data cleaning
* 🚧 Data preprocessing
* ⏳ Feature engineering
* ⏳ Model training
* ⏳ Hyperparameter optimisation
* ⏳ Model evaluation
* ⏳ Model deployment
* ⏳ Real-time intrusion detection

---

# 🚀 Current Progress

| Module                    | Status     |
| ------------------------- | ---------- |
| Dataset Preparation       | ✅          |
| Exploratory Data Analysis | ✅          |
| Data Cleaning             | ✅          |
| Data Preprocessing        | 🚧         |
| Feature Engineering       | ⏳          |
| Model Training            | ⏳          |
| Model Evaluation          | ⏳          |
| Real-Time Detection       | ⏳          |
| Raspberry Pi Deployment   | 📅 Planned |

---

# 🔮 Future Improvements

* SHAP model explainability
* REST API
* Web dashboard
* Docker support
* Continuous model retraining
* Real-time packet visualisation
* SIEM integration
* Multiple network interface support
* GPU training support
* ONNX model export

---

# 🍓 Raspberry Pi Deployment

One of the primary goals of Palantir is deployment as a lightweight **edge intrusion detection system** running on a Raspberry Pi.

The Raspberry Pi is **not intended for model training**. Instead, training is performed on a more powerful workstation, after which the trained model is exported to the Raspberry Pi for inference.

## Development Machine

Responsible for:

* Exploratory Data Analysis
* Data Cleaning
* Data Preprocessing
* Feature Engineering
* Model Training
* Hyperparameter Optimisation
* Model Evaluation
* Model Export

## Raspberry Pi

Responsible for:

* Live packet capture
* Feature extraction
* Data preprocessing
* Real-time XGBoost inference
* Alert generation
* Event logging

```text
                Development PC
                      │
      Train & Export XGBoost Model
                      │
                      ▼
             xgboost_model.pkl
                      │
          Copy to Raspberry Pi
                      │
                      ▼
              Live Network Traffic
                      │
                      ▼
            Packet Capture Engine
                      │
                      ▼
             Feature Extraction
                      │
                      ▼
             Preprocessing Pipeline
                      │
                      ▼
             XGBoost Prediction
                      │
              ┌───────┴────────┐
              ▼                ▼
          Benign           Malicious
                                   │
                                   ▼
                         Alert & Logging
```

To minimise latency and CPU usage, the packet capture and feature extraction components are planned to be implemented in **C++ using libpcap**, while the initial machine learning inference engine will remain in Python. As the project matures, the inference engine may also be migrated to C++ using the native XGBoost C API, enabling a fully native deployment suitable for long-running, resource-constrained edge devices.

---

# 📄 License

This project is licensed under the **MIT License**.

---

# ⭐ Acknowledgements

* University of New Brunswick (UNB) for the NSL-KDD dataset.
* The XGBoost development team.
* The scikit-learn community.
* The open-source networking and cybersecurity community.
* J.R.R. Tolkien, whose Palantíri inspired the project's name and vision.
