import streamlit as st
import time
import random

# 1. Page Configuration
st.set_page_config(
    page_title="AI Business Factory Dashboard",
    page_icon="🏭",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for a sleek, modern UI
st.markdown("""
<style>
    .agent-card {
        padding: 15px;
        border-radius: 10px;
        margin-bottom: 10px;
        border: 1px solid #e0e0e0;
        text-align: center;
    }
    .status-idle { background-color: #f0f2f6; color: #555; }
    .status-working { background-color: #ffe0b2; color: #e65100; font-weight: bold; }
    .status-review { background-color: #b3e5fc; color: #01579b; }
    .status-complete { background-color: #c8e6c9; color: #1b5e20; font-weight: bold; }
    
    .section-title {
        font-size: 20px;
        font-weight: bold;
        margin-bottom: 15px;
        padding-bottom: 5px;
        border-bottom: 2px solid #4A90E2;
    }
</style>
""", unsafe_with_html=True)

# 2. Mock State Management (Simulating the 16 Agents)
if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "assistant", "avatar": "🤖", "content": "System Initialized. I am the Commander Agent. Waiting for your orders to build today's business."}
    ]

# Define all 16 agents and mock their default statuses
agents_list = {
    "Creators": [
        {"name": "Market Researcher", "status": "Idle"},
        {"name": "Product Architect", "status": "Idle"},
        {"name": "Brand & Content", "status": "Idle"},
        {"name": "Technical Builder", "status": "Idle"},
        {"name": "Launch Specialist", "status": "Idle"}
    ],
    "Backoffice Data": [
        {"name": "Data Analyst 1", "status": "Idle"},
        {"name": "Data Analyst 2", "status": "Idle"},
        {"name": "Data Analyst 3", "status": "Idle"},
        {"name": "Data Analyst 4", "status": "Idle"},
        {"name": "Data Analyst 5", "status": "Idle"}
    ],
    "Backoffice Quality & Performance": [
        {"name": "QA Auditor 1", "status": "Idle"},
        {"name": "QA Auditor 2", "status": "Idle"},
        {"name": "QA Auditor 3", "status": "Idle"},
        {"name": "Optimizer 1", "status": "Idle"},
        {"name": "Optimizer 2", "status": "Idle"}
    ]
}

# --- 3. LAYOUT DESIGN (3 Columns) ---
left_col, center_col, right_col = st.columns([1.2, 2, 1], gap="medium")

# =====================================================================
# LEFT PANEL: Live Command Chatbox
# =====================================================================
with left_col:
    st.markdown('<div class="section-title">💬 Commander Chatbox</div>', unsafe_with_html=True)
    
    # Chat container with fixed height simulation
    chat_placeholder = st.container(height=500)
    with chat_placeholder:
        for msg in st.session_state.messages:
            with st.chat_message(msg["role"], avatar=msg.get("avatar")):
                st.write(msg["content"])
                
    # Chat Input
    if user_input := st.chat_input("Order your Commander agent here..."):
        # Add user message
        st.session_state.messages.append({"role": "user", "avatar": "👤", "content": user_input})
        
        # Trigger dynamic statuses to show live "work" occurring
        for section in agents_list:
            for agent in agents_list[section]:
                agent["status"] = random.choice(["Working", "Reviewing"])
        
        # Simulated Commander immediate acknowledgment
        commander_reply = f"Acknowledged. Initiating factory protocols for: '{user_input}'. Allocating Backoffice support and dispatching Creator Agents."
        st.session_state.messages.append({"role": "assistant", "avatar": "🤖", "content": commander_reply})
        st.rerun()

# =====================================================================
# CENTER PANEL: Live Factory Floor Status (16 Agents Matrix)
# =====================================================================
with center_col:
    st.markdown('<div class="section-title">🏭 Live Factory Floor (16 Agents)</div>', unsafe_with_html=True)
    
    # Tier 1: The Orchestrator
    st.write("### Tier 1: The Commander")
    cmd_status = "Working" if len(st.session_state.messages) > 1 else "Idle"
    cmd_class = "status-working" if cmd_status == "Working" else "status-idle"
    st.markdown(f'<div class="agent-card {cmd_class}">👑 Commander Agent ({cmd_status})</div>', unsafe_with_html=True)
    st.write("---")
    
    # Tier 2: The 5 Creators
    st.write("### Tier 2: Core Business Creators")
    c_cols = st.columns(5)
    for idx, agent in enumerate(agents_list["Creators"]):
        status_class = "status-working" if agent["status"] != "Idle" else "status-idle"
        with c_cols[idx]:
            st.markdown(f'<div class="agent-card {status_class}">🛠️<br><b>{agent["name"]}</b><br><small>{agent["status"]}</small></div>', unsafe_with_html=True)
            
    st.write("---")
    
    # Tier 3: The 10 Backoffice Agents
    st.write("### Tier 3: Backoffice Support Layer")
    
    st.write("#### Data Analysts (Paired to Creators)")
    d_cols = st.columns(5)
    for idx, agent in enumerate(agents_list["Backoffice Data"]):
        status_class = "status-review" if agent["status"] != "Idle" else "status-idle"
        with d_cols[idx]:
            st.markdown(f'<div class="agent-card {status_class}">📊<br><b>{agent["name"]}</b><br><small>{agent["status"]}</small></div>', unsafe_with_html=True)
            
    st.write("#### Quality Assurance & Optimization")
    q_cols = st.columns(5)
    for idx, agent in enumerate(agents_list["Backoffice Quality & Performance"]):
        status_class = "status-review" if agent["status"] != "Idle" else "status-idle"
        with q_cols[idx]:
            st.markdown(f'<div class="agent-card {status_class}">🔍<br><b>{agent["name"]}</b><br><small>{agent["status"]}</small></div>', unsafe_with_html=True)

# =====================================================================
# RIGHT PANEL: Output & Download Repository
# =====================================================================
with right_col:
    st.markdown('<div class="section-title">📦 Business Output Asset</div>', unsafe_with_html=True)
    
    if len(st.session_state.messages) > 1:
        st.success("✅ Business Generation Package Ready!")
        
        st.write("### Included Deliverables:")
        st.markdown("""
        * 📁 **`01_market_research.pdf`**
        * 📁 **`02_product_spec.json`**
        * 📁 **`03_landing_page_assets/`**
        * 📁 **`04_source_code.zip`**
        * 📁 **`05_marketing_campaign.txt`**
        """)
        
        # Download button
        st.download_button(
            label="📥 Download Full Business ZIP",
            data="Mock build assets content",
            file_name="daily_business_package.zip",
            mime="application/zip",
            use_container_width=True
        )
    else:
        st.info("Waiting for your command to generate daily business assets.")