# 🌍 EcoRoute AI — Supply Chain Climate & Geopolitical Risk Mitigator

EcoRoute AI is an autonomous, multi-agent logistics intelligence dashboard built for the **Google Cloud & Kaggle 5-Day Intensive AI Agents Course Capstone Project**.

Instead of relying on fragile single-prompt chatbots that suffer from data hallucinations, EcoRoute AI implements a highly specialized orchestration graph of dedicated agent personas. The system consumes live, deterministic tool data to proactively identify climate anomalies at global shipping vectors, cross-reference them against internal private corporate inventory databases, and safely stage automated mitigation protocols under strict enterprise security constraints.

---

## 🏗️ System Architecture & Multi-Agent Flow

![EcoRoute AI System Architecture](./architecture.png)

The workflow consists of an isolated sequential execution chain where specialized personas process distinct responsibilities:

1. **🕵️ Scout Agent (The Environmental Monitor):** Actively checks global shipping vectors. It consumes live public weather feeds to compute wind-speeds and climate anomalies.
2. **📊 Impact Assessment Agent (The Database Auditor):** Awakened only when a logistical climate disruption is flagged. It functions as a secure read-only interface to verify corporate supply line vulnerabilities.
3. **🤝 Procurement Optimizer (The Corporate Negotiator):** Assesses threat parameters, cross-references regional data to track alternative domestic vendor coordinates, and generates optimized mitigation strategies.

---

## 🚀 Core Architectural Technical Requirements

This implementation directly satisfies the evaluation criteria outlined in the Capstone Rubric:
* **Multi-Agent System Personas:** Utilizes isolated programmatic layers with unique system prompts to maintain absolute separation of duties and completely avoid runtime AI hallucination loops.
* **Deterministic Tool Integrations:** Features clear external data integrations, passing clean geospatial climates and local text matrix objects directly into the runtime context block.
* **Human-in-the-Loop Safeguard Gate:** Introduces an enterprise-grade sandboxed active security layer blocking the model from auto-transmitting unchecked external corporate payloads without manual credential validation.

---

## 🛠️ Free-Tier Tech Stack Implementation

Built entirely with zero financial requirements or premium paid developer credential accounts:
* **Core Language Model Engine:** `gemini-2.5-flash` via the official Google GenAI SDK.
* **Web Client Frontend:** Streamlit micro-framework for instant reactive browser state management.
* **Live Environmental Tools:** Linked straight to Open-Meteo's public geolocation API (100% free, no sign-up or paid tracking tokens needed).
* **Private Inventory Mock DB:** Represented locally via `company_bom.json` to safely model data access loops.

---

## 💻 Local Installation & Execution Guide

Follow these steps to launch the system locally on your environment in under 60 seconds:

### 1. Clone and Navigate to the Work Space
```bash
git clone https://github.com/ehtishamhusain/ecoroute-ai.git
cd ecoroute-ai
```
### 2. Environment Package Provisioning
Install the required application dependencies natively using pip:

```bash
pip install streamlit google-genai requests
```
### 3. Verify Mock Database Placement
Ensure the company_bom.json asset matches your system file layout in the root folder alongside app.py. The structural layout follows this format:

```json
{
  "active_shipments": [
    {
      "shipment_id": "SHIP-101",
      "component": "Semiconductor Chips",
      "current_port": "Port of Tokyo",
      "destination": "Los Angeles",
      "status": "In Transit"
    }
  ]
}
```
### 4. Boot Up the Dashboard App Client
Execute the interface wrapper engine directly from your terminal console:

```bash
streamlit run app.py
```
### 5. Access and Authenticate
Your internet browser will display the dashboard screen at http://localhost:8501.

Enter your free Google AI Studio API Key securely in the dedicated authentication sidebar block.

Pick a targeted maritime port vector from the control options drop-down menu and trigger "Run Multi-Agent Audit".

---

## 🛡️ Enterprise Production Security Safeguards
Autonomous software pipelines deployed on enterprise corporate domains present operational vulnerabilities if left unmonitored. EcoRoute AI models an industrial mitigation standard for this specific challenge.

The Procurement Optimizer Agent is sandboxed from directly making active network transmission calls. Instead, it generates a data dictionary mapping {alternative_vendor, priority_level, email_payload}. The system runtime is programmatically pushed into a HALT lock, displaying interactive UI overrides (✅ Approve & Send Email / ❌ Reject Plan) on the web client interface. This ensures total management transparency and explicit human sign-off before any external communication leaves the local server runtime.

---

## 🖼️ Bringing the Flowchart to Life on Your Profile
You will notice a line inside the prompt text: ![EcoRoute AI System Architecture](./architecture.png).

To make this diagram appear on your GitHub repo page:

1. Draw a quick flow diagram of your system (you can use a free visual tool like Canva, Miro, or even sketch a clean chart out).
2. Save your graphic as a standard PNG image and name it exactly: `architecture.png`.
3. Place that `architecture.png` file directly inside your `ecoute_ai` folder right next to your `app.py` script.

When you push your files to GitHub, the image will automatically link up and display as a visual flowchart right in the center of your repository landing page!
