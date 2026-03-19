# 🛡️ Financial Fraud Prevention Agent Workflow

An intelligent **Multi-Agent AI System** for real-time financial fraud detection, market manipulation tracking, and AML/KYC compliance assessment — built with **PhiData**, **Groq (Llama3-70B)**, **DuckDuckGo**, and **YFinance**.

---

## 🧠 System Architecture

```
                    ┌──────────────────────────────────┐
                    │   Fraud Prevention Supervisor     │
                    │   (Chief Fraud Prevention AI)     │
                    └────────────┬─────────────────────┘
                                 │ Orchestrates
           ┌─────────────────────┼──────────────────────┐
           │                     │                      │
           ▼                     ▼                      ▼
┌─────────────────┐   ┌──────────────────────┐   ┌──────────────────┐
│  Transaction    │   │  Market Fraud        │   │  Risk &          │
│  Monitor Agent  │   │  Intelligence Agent  │   │  Compliance      │
│                 │   │                      │   │  Agent           │
│ • Velocity Fraud│   │ • Pump & Dump        │   │ • AML/KYC        │
│ • Structuring   │   │ • Wash Trading       │   │ • FATF/OFAC      │
│ • Geo Anomalies │   │ • Ponzi Schemes      │   │ • SAR Triggers   │
│ • Risk Score    │   │ • Phishing Surges    │   │ • Sanctions      │
└────────┬────────┘   └──────────┬───────────┘   └────────┬─────────┘
         │                       │                         │
    DuckDuckGo            DuckDuckGo +               DuckDuckGo
                           YFinance
```

---

## 🤖 Agents Overview

### 1. 🔍 Transaction Monitor Agent
Detects suspicious patterns in financial transactions in real time.

| Capability | Description |
|-----------|-------------|
| Velocity Fraud | Multiple transactions in a short time window |
| Structuring Detection | Transactions just below reporting thresholds (e.g., $9,999) |
| Geographic Anomaly | Transactions from multiple locations simultaneously |
| Card-Not-Present Fraud | IP mismatch, device fingerprint changes |
| Risk Scoring | Outputs Risk Score (0–100) with confidence level |

---

### 2. 📰 Market Fraud Intelligence Agent
Tracks global fraud trends, scam alerts, and market manipulation signals.

| Capability | Description |
|-----------|-------------|
| Pump & Dump Detection | Unusual stock spikes + coordinated promotion |
| Wash Trading | High volume, minimal price change, circular trades |
| Ponzi Scheme Signals | Guaranteed returns, unregistered investments |
| Phishing Monitoring | Surge detection targeting financial institutions |
| Threat Level Rating | 🟢 Low / 🟡 Medium / 🔴 High / 🚨 Critical |

---

### 3. ⚖️ Risk & Compliance Agent
Evaluates AML compliance, KYC risks, and regulatory violations.

| Capability | Description |
|-----------|-------------|
| KYC Assessment | PEP checks, sanctioned individuals, high-risk jurisdictions |
| AML Violations | Cash-intensive activity, unexplained wealth, wire transfers |
| FATF Compliance | Recommendations 10–21 customer due diligence checks |
| OFAC / Interpol | Sanctions and watchlist cross-referencing |
| SAR Trigger Evaluation | Suspicious Activity Report filing assessment |

---

### 4. 🧠 Fraud Prevention Supervisor
Orchestrates all three agents and delivers a unified fraud risk report with an Executive Summary, prioritized alerts, and a full Action Plan.

---

## 🚀 Getting Started

### Prerequisites
- Python 3.8+
- [Groq API Key](https://console.groq.com/)
- [OpenAI API Key](https://platform.openai.com/)

### Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/ankushshrikhande/Fiancial_Fraud_Prevention_Agent_Workflow.git
   cd Fiancial_Fraud_Prevention_Agent_Workflow
   ```

2. Install dependencies:
   ```bash
   pip install phidata groq openai yfinance duckduckgo-search python-dotenv
   ```

3. Create a `.env` file in the root directory:
   ```env
   GROQ_API_KEY=your_groq_api_key_here
   OPENAI_API_KEY=your_openai_api_key_here
   ```

4. Run the agent:
   ```bash
   python fraud_detection_agent.py
   ```

---

## 📦 Tech Stack

| Tool | Purpose |
|------|---------|
| [PhiData](https://www.phidata.com/) | Multi-agent orchestration framework |
| [Groq](https://groq.com/) | Ultra-fast LLM inference (Llama3-70B) |
| [DuckDuckGo](https://duckduckgo.com/) | Real-time web search for fraud intelligence |
| [YFinance](https://pypi.org/project/yfinance/) | Live stock data & company news |
| [python-dotenv](https://pypi.org/project/python-dotenv/) | Secure API key management |

---

## 🧪 Sample Test Scenario

The default prompt simulates a real-world fraud case:

```
- 5 transactions of $9,800 each within 2 hours  →  structuring pattern
- Originating from New York, London & Dubai      →  geographic anomaly
- Account age: 3 months | Avg spend: $500/month  →  behavioral anomaly
- One merchant flagged in recent fraud news      →  blacklist hit
- Full AML/KYC compliance assessment requested
```

You can modify the prompt in `fraud_detection_agent.py` to test your own scenarios.

---

## 📊 Sample Output Format

```
Executive Summary
├── Overall Risk Level : 🚨 CRITICAL
├── Fraud Type         : Structuring + Velocity + Geographic Anomaly
└── Immediate Action   : Freeze account & escalate to compliance team

Fraud Risk Dashboard
┌──────────────────────────────┬────────────┬──────────────────────┬──────────────────────┐
│ Agent                        │ Risk Score │ Key Finding          │ Recommended Action   │
├──────────────────────────────┼────────────┼──────────────────────┼──────────────────────┤
│ Transaction Monitor Agent    │ 94 / 100   │ Structuring pattern  │ Flag & freeze        │
│ Market Fraud Intelligence    │ 🔴 High    │ Merchant blacklisted │ Block merchant       │
│ Risk & Compliance Agent      │ Non-Compliant │ SAR trigger hit   │ File SAR report      │
└──────────────────────────────┴────────────┴──────────────────────┴──────────────────────┘
```

---

## 🛡️ Fraud Types Covered

- ✅ Transaction Structuring
- ✅ Velocity Fraud
- ✅ Geographic / Location Anomalies
- ✅ Card-Not-Present Fraud
- ✅ Pump & Dump Schemes
- ✅ Wash Trading
- ✅ Ponzi Schemes
- ✅ Phishing & Social Engineering
- ✅ Money Laundering (AML)
- ✅ KYC / PEP / Sanctions Violations
- ✅ Suspicious Activity Report (SAR) Triggers

---

## ⚠️ Important Notes

- **Never commit your `.env` file** — add it to `.gitignore`
- This tool is for **educational and research purposes**
- Always consult a licensed compliance officer for real-world financial decisions

---

## 👤 Author

**Ankush Shrikhande**
GitHub: [@ankushshrikhande](https://github.com/ankushshrikhande)

---

## 📄 License

This project is licensed under the MIT License.
