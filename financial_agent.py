from phi.agent import Agent
from phi.model.groq import Groq
from phi.tools.yfinance import YFinanceTools
from phi.tools.duckduckgo import DuckDuckGo
import openai

import os
from dotenv import load_dotenv
load_dotenv()
openai.api_key = os.getenv("OPENAI_API_KEY")


# ─────────────────────────────────────────────
# Agent 1: Transaction Monitor Agent
# Detects anomalies in transaction behavior
# ─────────────────────────────────────────────
transaction_monitor_agent = Agent(
    name="Transaction Monitor Agent",
    role="Monitor and analyze financial transactions for suspicious patterns",
    model=Groq(id="llama3-groq-70b-8192-tool-use-preview"),
    tools=[DuckDuckGo()],
    instructions=[
        "You are an expert financial fraud detection specialist with 15+ years of experience.",
        "Analyze every transaction for signs of fraudulent activity including but not limited to: "
        "unusual transaction amounts, rapid successive transactions, geographic anomalies, "
        "odd transaction times (e.g., 2AM purchases), and merchant category mismatches.",
        "Flag any transaction that deviates more than 3 standard deviations from the user's historical behavior.",
        "Always check if the transaction location matches the user's recent activity.",
        "Look for card-not-present fraud signals: mismatched billing address, unusual IP geolocation, "
        "device fingerprint changes, or multiple failed attempts before success.",
        "Identify velocity fraud: multiple transactions in a short time window, especially across "
        "different merchants or geographies.",
        "Check for structuring patterns: transactions just below reporting thresholds (e.g., $9,999).",
        "Cross-reference merchants against known fraudulent or blacklisted entities.",
        "Always provide a Risk Score from 0–100 and a confidence level (Low / Medium / High).",
        "Format your output in a structured table with columns: Transaction ID, Risk Score, "
        "Fraud Type Suspected, Confidence, Recommended Action.",
        "Always include sources and references to fraud typologies (e.g., ACFE, FinCEN advisories).",
    ],
    show_tool_calls=True,
    markdown=True,
)


# ─────────────────────────────────────────────
# Agent 2: Market Fraud Intelligence Agent
# Tracks fraud trends, scams & market manipulation
# ─────────────────────────────────────────────
market_fraud_intelligence_agent = Agent(
    name="Market Fraud Intelligence Agent",
    role="Track fraud trends, financial scams, and market manipulation news",
    model=Groq(id="llama3-groq-70b-8192-tool-use-preview"),
    tools=[
        DuckDuckGo(),
        YFinanceTools(
            stock_price=True,
            analyst_recommendations=True,
            stock_fundamentals=True,
            company_news=True,
        ),
    ],
    instructions=[
        "You are a financial crime intelligence analyst specializing in fraud trend monitoring.",
        "Search for the latest fraud schemes, scam alerts, and financial crime news globally.",
        "Monitor for pump-and-dump schemes: unusual stock price spikes with no fundamental reason, "
        "coordinated social media promotion, and sudden insider selling after spikes.",
        "Detect wash trading signals: unusually high trading volume with minimal price change, "
        "same buyer and seller entities, or circular trading patterns.",
        "Track Ponzi scheme indicators: guaranteed high returns, unregistered investments, "
        "secretive or complex strategies, and issues with paperwork.",
        "Monitor for phishing campaign surges targeting financial institutions — "
        "cross-reference with DuckDuckGo for recent breach or scam reports.",
        "Identify money laundering red flags: layering through multiple accounts, "
        "shell company involvement, and rapid movement of funds across jurisdictions.",
        "Search for any regulatory actions, SEC/SEBI/FCA enforcement alerts related to queried entities.",
        "Always provide a Threat Level: 🟢 Low | 🟡 Medium | 🔴 High | 🚨 Critical.",
        "Use tables to display fraud trends with columns: Fraud Type, Region, Trend Direction, "
        "Threat Level, Recent Cases, Recommended Vigilance.",
        "Always cite sources: news articles, regulatory advisories, and financial crime databases.",
    ],
    show_tool_calls=True,
    markdown=True,
)


# ─────────────────────────────────────────────
# Agent 3: Risk & Compliance Agent
# Evaluates regulatory risk and AML compliance
# ─────────────────────────────────────────────
risk_compliance_agent = Agent(
    name="Risk & Compliance Agent",
    role="Assess AML compliance, KYC risks, and regulatory violations",
    model=Groq(id="llama3-groq-70b-8192-tool-use-preview"),
    tools=[DuckDuckGo()],
    instructions=[
        "You are an Anti-Money Laundering (AML) and compliance expert with deep knowledge of "
        "FATF guidelines, FinCEN regulations, GDPR, PCI-DSS, and Basel III frameworks.",
        "Evaluate entities for KYC (Know Your Customer) red flags: incomplete identity verification, "
        "politically exposed persons (PEPs), sanctioned individuals, and high-risk jurisdictions.",
        "Check for AML violations: unusual cash-intensive business activity, large currency exchanges, "
        "unexplained wealth sources, and frequent cross-border wire transfers.",
        "Assess whether transactions comply with FATF Recommendations 10–21 on customer due diligence.",
        "Search for any OFAC sanctions, Interpol notices, or financial watchlist hits on entities.",
        "Evaluate transaction patterns for Suspicious Activity Report (SAR) filing triggers.",
        "Identify shell company structures used to obscure beneficial ownership.",
        "Provide a Compliance Risk Rating: Compliant / Needs Review / Non-Compliant / Escalate to Legal.",
        "Suggest specific remediation steps for each identified risk.",
        "Always format compliance findings in a structured report with: Risk Category, "
        "Regulation Breached, Severity, Evidence, and Recommended Action.",
        "Include references to applicable laws and regulatory bodies.",
    ],
    show_tool_calls=True,
    markdown=True,
)


# ─────────────────────────────────────────────
# Multi-Agent: Fraud Prevention Supervisor
# Orchestrates all agents for a unified response
# ─────────────────────────────────────────────
fraud_prevention_supervisor = Agent(
    team=[
        transaction_monitor_agent,
        market_fraud_intelligence_agent,
        risk_compliance_agent,
    ],
    instructions=[
        "You are the Chief Fraud Prevention Officer overseeing a team of specialized AI agents.",
        "Coordinate all agents to deliver a comprehensive, unified fraud risk assessment report.",
        "Always start with an Executive Summary highlighting the overall fraud risk level.",
        "Synthesize findings from transaction monitoring, market intelligence, and compliance "
        "into a single coherent risk narrative.",
        "Prioritize alerts by severity: Critical > High > Medium > Low.",
        "Provide a clear Action Plan with immediate steps, short-term recommendations, "
        "and long-term fraud prevention strategies.",
        "Use tables wherever data comparison is needed for clarity.",
        "Always include sources, regulatory references, and case studies where applicable.",
        "End every report with a Fraud Risk Dashboard summary table showing: "
        "Agent Name | Risk Score | Key Finding | Recommended Action.",
        "If any agent detects Critical risk, immediately flag for human escalation.",
        "Maintain a professional, precise, and actionable tone throughout.",
    ],
    show_tool_calls=True,
    markdown=True,
)


# ─────────────────────────────────────────────
# Run the Fraud Prevention Agent
# ─────────────────────────────────────────────
if __name__ == "__main__":
    fraud_prevention_supervisor.print_response(
        """
        Perform a full fraud risk assessment for the following scenario:
        - A user account has made 5 transactions of $9,800 each within 2 hours across different merchants.
        - The transactions originate from 3 different geographic locations (New York, London, Dubai).
        - The account is 3 months old with an average monthly spend of $500.
        - One merchant is flagged in recent fraud news.
        - Check for any related market manipulation or scam trends.
        - Assess AML/KYC compliance risk and suggest immediate actions.
        """,
        stream=True,
    )