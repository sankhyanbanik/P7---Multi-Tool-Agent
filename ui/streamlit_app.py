import streamlit as st
import requests
import json
from datetime import datetime


# =========================
# CONFIG
# =========================
API_URL = "http://127.0.0.1:8000/api/query"
HEALTH_URL = "http://127.0.0.1:8000/api/health"


# =========================
# PAGE SETUP
# =========================
st.set_page_config(
    page_title="Multi-Tool Agent",
    page_icon="🤖",
    layout="wide",
)


# =========================
# SIDEBAR
# =========================
st.sidebar.title("⚙️ Settings")

use_direct_routing = st.sidebar.checkbox(
    "Enable Direct Routing (Faster)",
    value=True
)

if st.sidebar.button("Check API Health"):
    try:
        res = requests.get(HEALTH_URL)
        st.sidebar.success(res.json()["message"])
    except:
        st.sidebar.error("API not reachable")


# =========================
# MAIN UI
# =========================
st.title("🤖 Multi-Tool Agent System")

st.markdown("""
Ask questions that require:
- 🌐 Real-time search
- 🧮 Calculations
- ⏰ Date/time
- 📚 General knowledge
""")


# =========================
# SESSION STATE
# =========================
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []


# =========================
# USER INPUT
# =========================
query = st.chat_input("Ask your question...")


# =========================
# HANDLE QUERY
# =========================
if query:
    st.session_state.chat_history.append({
        "role": "user",
        "content": query,
        "time": datetime.now().strftime("%H:%M:%S")
    })

    with st.spinner("Agent is thinking..."):
        try:
            payload = {
                "query": query,
                "use_direct_routing": use_direct_routing
            }

            response = requests.post(API_URL, json=payload)

            if response.status_code == 200:
                data = response.json()

                st.session_state.chat_history.append({
                    "role": "assistant",
                    "content": data["answer"],
                    "tools": data.get("tools_used", []),
                    "confidence": data.get("confidence", ""),
                    "time": datetime.now().strftime("%H:%M:%S")
                })
            else:
                st.session_state.chat_history.append({
                    "role": "assistant",
                    "content": "Error from API",
                    "time": datetime.now().strftime("%H:%M:%S")
                })

        except Exception as e:
            st.session_state.chat_history.append({
                "role": "assistant",
                "content": f"Error: {str(e)}",
                "time": datetime.now().strftime("%H:%M:%S")
            })


# =========================
# DISPLAY CHAT
# =========================
for chat in st.session_state.chat_history:
    if chat["role"] == "user":
        with st.chat_message("user"):
            st.markdown(chat["content"])
            st.caption(chat["time"])

    else:
        with st.chat_message("assistant"):
            st.markdown(chat["content"])
            st.caption(chat["time"])

            # Extra metadata
            if "tools" in chat:
                if chat["tools"]:
                    st.info(f"Tools Used: {', '.join(chat['tools'])}")

            if "confidence" in chat:
                if chat["confidence"]:
                    st.caption(f"Confidence: {chat['confidence']}")