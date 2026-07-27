# 🔮 Palantir

**A seeing stone for your network — real-time intrusion detection powered by XGBoost**

[![Python 3.8+](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://python.org)
[![C++17](https://img.shields.io/badge/C++-17-blue.svg)](https://isocpp.org/)
[![scikit-learn](https://img.shields.io/badge/scikit--learn-1.0+-orange.svg)](https://scikit-learn.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

---

## 📖 The Vision

> *"The Palantíri were used for communication and to see far-off events."*  
> — J.R.R. Tolkien

In the spirit of Tolkien's seeing stones, **Palantir** gives you vision into your network traffic. It captures packets in real-time, extracts meaningful features, and uses XGBoost to detect malicious activity before it spreads through your network like the shadow of Mordor.

This project combines **Machine Learning** with **Network Traffic Analysis** to:
- ✅ Sniff live packets using libpcap/Scapy
- ✅ Extract 41 features matching NSL-KDD standards
- ✅ Classify traffic as Benign or Malicious (DoS, Probe, R2L, U2R)
- ✅ Log alerts for security monitoring
- ✅ Stay vigilant, even when you're not watching

---

## 🚀 Features

| Feature | Status | Description |
|:---|:---:|:---|
| Live Packet Sniffing | ✅ | Capture traffic in real-time using Scapy/libpcap |
| Feature Extraction | ✅ | Convert raw packets to 41 NSL-KDD features |
| XGBoost Training | ✅ | Hyperparameter-tuned gradient boosting |
| Real-time Prediction | ✅ | < 10ms inference per packet |
| Alert Logging | ✅ | JSON logs with timestamps and attack types |
| C++ Accelerator | 🚧 | Optimized packet parser (in progress) |
| Hardware Ready | 🚧 | Raspberry Pi GPIO support (planned) |
| Web Dashboard | 🚧 | Real-time visualization (planned) |

---

## 📊 Dataset

Palantir is trained on the **NSL-KDD** dataset, the gold standard for intrusion detection benchmarks:

| Metric | Value |
|:---|:---|
| Training samples | 125,973 |
| Test samples | 22,544 |
| Attack categories | DoS, Probe, R2L, U2R |
| Features | 41 (numeric + categorical) |

📥 [Download NSL-KDD](https://www.unb.ca/cic/datasets/nsl.html)

---

## 🛠️ Tech Stack

| Component | Technology | Purpose |
|:---|:---|:---|
| **Core Language** | Python 3.8+ | Main application logic |
| **Performance** | C++17 | Packet parsing/feature extraction |
| **ML Framework** | scikit-learn, XGBoost | Model training & inference |
| **Packet Capture** | Scapy, libpcap | Network sniffing |
| **Data Processing** | pandas, numpy | Feature engineering |
| **Visualization** | matplotlib (optional) | Attack statistics |

---
