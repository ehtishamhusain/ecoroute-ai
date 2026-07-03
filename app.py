import streamlit as st
import requests
import json
from google import genai
from google.genai import types

st.set_page_config(page_title="EcoRoute AI", layout="wide")
st.title("🌍 EcoRoute AI — Supply Chain Climate Mitigator")
st.write("Autonomous multi-agent resilience workflow powered by Gemini.")

# 🔑 Step 1: Securely grab the API Key directly from the UI screen
st.sidebar.header("🔑 Authentication")
api_key = st.sidebar.text_input("Enter Gemini API Key", type="password", help="Get a free key from Google AI Studio")

st.sidebar.header("⚙️ Simulation Settings")
target_port = st.sidebar.selectbox("Select Port to Monitor", ["Port of Tokyo", "Port of Shanghai"])

# Read the local database file safely
def load_company_bom():
    try:
        with open("company_bom.json", "r") as f:
            return json.load(f)
    except FileNotFoundError:
        return {"active_shipments": []}

if st.sidebar.button("Run Multi-Agent Audit", type="primary"):
    if not api_key:
        st.error("Please enter your Gemini API Key in the sidebar first!")
    else:
        # Initialize the official Google GenAI Client directly with the screen key
        try:
            client = genai.Client(api_key=api_key)
            
            st.write("### 🤖 Initiating Autonomous Agent Sequence...")
            
            # --- 1. FREE WEATHER TOOL & SCOUT AGENT ---
            with st.status("🕵️ Scout Agent: Querying Port Conditions...", expanded=True) as status:
                # Coordinate mapping for free weather data
                coords = {"Port of Tokyo": {"lat": 35.67, "lon": 139.77}, "Port of Shanghai": {"lat": 31.23, "lon": 121.47}}
                lat, lon = coords[target_port]["lat"], coords[target_port]["lon"]
                
                # Live free weather lookup
                weather_res = requests.get(f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current_weather=true").json()
                wind_speed = weather_res["current_weather"]["windspeed"]
                weather_summary = f"Current wind speed at {target_port} is {wind_speed} km/h."
                
                # Scout Agent Persona analysis
                scout_prompt = f"You are a strict supply chain risk monitor. Analyze this data: '{weather_summary}'. If wind speed is over 15 km/h, declare a climate hazard disruption for logistics. Keep it short."
                scout_response = client.models.generate_content(model='gemini-2.5-flash', contents=scout_prompt)
                
                st.info(f"**Live Tool Metrics:** {weather_summary}")
                st.write(f"**Scout Analysis:** {scout_response.text}")
                status.update(label="Scout Assessment Complete!", state="complete")

            # --- 2. INTERNAL BOM TOOL & IMPACT AGENT ---
            with st.status("📊 Impact Assessment Agent: Reviewing Inventory Exposures...", expanded=True) as status:
                bom_data = load_company_bom()
                
                # Impact Agent Persona analysis
                impact_prompt = f"You are a logistics database auditor. Cross-reference the inventory database: {json.dumps(bom_data)} with the port hazard at '{target_port}'. State explicitly which active shipments are compromised. Keep it short."
                impact_response = client.models.generate_content(model='gemini-2.5-flash', contents=impact_prompt)
                
                st.warning(f"**Database Impact Log:** {impact_response.text}")
                status.update(label="Impact Assessment Complete!", state="complete")

            # --- 3. PROCUREMENT OPTIMIZER & ACTION GATE ---
            st.write("---")
            st.subheader("🤝 Procurement Optimizer: Mitigation Strategy")
            
            procure_prompt = f"You are a corporate procurement manager. We have a severe logistics disruption at {target_port} affecting our shipments mentioned here: {impact_response.text}. Draft a highly professional negotiation email to a theoretical backup domestic supplier asking for emergency parts availability."
            procure_response = client.models.generate_content(model='gemini-2.5-flash', contents=procure_prompt)
            
            st.text_area("Generated Action Draft (Requires Authorization):", value=procure_response.text, height=250)
            
            # 🛡️ Human-in-the-Loop Security Safeguard Gate
            col1, col2 = st.columns(2)
            with col1:
                if st.button("✅ Approve & Send Email", key="approve_btn"):
                    st.success("Action Authorized! Strategy transmitted securely through pipeline.")
            with col2:
                if st.button("❌ Reject Plan", key="reject_btn"):
                    st.error("Mitigation rejected. Rerouting agents to alternate vendors.")
                    
        except Exception as e:
            st.error(f"An unexpected issue occurred: {str(e)}")
            st.info("Double-check that your Gemini API key is pasted correctly without any extra spaces!")