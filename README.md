# EcoRoute AI 🌍

**EcoRoute AI** is an agentic supply chain climate risk mitigator built for the Google Capstone Course. It helps businesses dynamically detect and mitigate logistics disruptions caused by extreme weather hazards.

The project is built using:
- **Streamlit**: For the interactive web interface.
- **google-genai SDK**: To power autonomous multi-agent analysis with Gemini.
- **Open-Meteo API**: For fetching live weather data at global ports.

## Architecture

EcoRoute AI coordinates three specialized agent personas:
1. **Scout Agent**: Monitors environmental risks by scanning live port weather data.
2. **Impact Assessment Agent**: Audits the local bill of materials (BOM) database to verify shipment exposures.
3. **Procurement Optimizer**: Drafts backup logistics negotiation emails to alternative suppliers when a shipment is compromised.

A strict **Human-in-the-Loop** gate ensures no strategy or email is finalized or transmitted without explicit approval in the user interface.

## Quick Start Setup

### Prerequisites

Make sure you have Python 3.11+ installed.

### Installation

Install the required dependencies using pip:

```bash
pip install streamlit google-genai requests
```

### Running the App

Start the Streamlit application:

```bash
streamlit run app.py
```

### Authentication

Once the application interface opens in your browser, enter your personal **Gemini API Key** in the sidebar to authorize the agent actions. You can obtain a free key from [Google AI Studio](https://aistudio.google.com/).
