# 🎧 AI Customer Support Ticket Triage & SLA Routing Engine

An enterprise-grade, modular **Natural Language Processing (NLP) & Helpdesk Operations** platform built with **Python**, **Scikit-Learn**, **Pandas**, **Matplotlib**, and **Streamlit**. Modeled after modern customer operations platforms such as *Freshdesk AI* and *Zendesk Intelligent Triage*, this system automates incoming support ticket classification, urgency prioritization, **Service Level Agreement (SLA)** deadline tracking, and first-response drafting.

---

## ✨ Key Capabilities
- **Dual-Head NLP Classification:** Deploys two specialized **TF-IDF (1–2 n-gram) + Logistic Regression** pipelines to simultaneously predict **Department Routing** and **Ticket Priority (`P1`–`P3`)** along with calibrated probability confidence scores.
- **Automated SLA & Response Engine:** Maps predicted priority tiers to strict resolution deadlines (`2h`, `8h`, `24h`) and generates context-aware agent response templates ready for immediate dispatch.
- **Interactive Live Queue & Batch CSV Audit:** Process incoming tickets into a live session queue or upload bulk helpdesk CSV logs to classify hundreds of tickets and export routed results.
- **Operations Analytics Dashboard:** Visualizes ticket volume distribution across departments and priority tiers to assist support leads with workforce allocation.

---

## 🚦 SLA & Routing Matrix

| Department Queue | Typical Issue Scope | Priority Tiers Handled | Target SLA Window |
| :--- | :--- | :--- | :--- |
| **Billing & Refunds** | Double charges, failed UPI/card payments, GST invoices, refunds | `P1 - Critical` to `P3 - Normal` | **2 hrs** (P1) / **8 hrs** (P2) / **24 hrs** (P3) |
| **Technical Bug** | App crashes, HTTP 500 API errors, UI/browser defects | `P1 - Critical` to `P3 - Normal` | **2 hrs** (P1) / **8 hrs** (P2) / **24 hrs** (P3) |
| **Account & Security** | Compromised accounts, suspicious logins, 2FA/OTP failures | `P1 - Critical` to `P3 - Normal` | **2 hrs** (P1) / **8 hrs** (P2) / **24 hrs** (P3) |
| **Delivery & Logistics** | Missing packages, damaged items, hub delays, address edits | `P1 - Critical` to `P3 - Normal` | **2 hrs** (P1) / **8 hrs** (P2) / **24 hrs** (P3) |

---

## 📂 Project Architecture

```text
ai-support-ticket-triage/
├── data/
│   ├── __init__.py             # Data package initializer
│   └── ticket_generator.py     # Multi-department synthetic helpdesk dataset generator
├── src/
│   ├── __init__.py             # Core NLP & SLA package initializer
│   ├── nlp_classifier.py       # Dual TF-IDF + Logistic Regression classification pipelines
│   └── sla_engine.py           # SLA deadline calculator & agent draft reply generator
├── tests/
│   └── test_triage.py          # Automated pytest unit tests for NLP & SLA logic
├── app.py                      # Interactive Enterprise Helpdesk Triage Dashboard
├── requirements.txt            # Python dependencies
└── README.md                   # Project documentation
