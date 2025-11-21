"""
Security Operations Dashboard
Streamlit Frontend for Security Toolkit

Run with: streamlit run app.py
"""
import streamlit as st
import pandas as pd
import plotly.express as px
from datetime import datetime
import time
from security import SecurityChecker, FileMonitor, ProcessMonitor, IncidentScenarios

# Page config
st.set_page_config(
    page_title="Security Operations Dashboard",
    page_icon="🛡️",
    layout="wide"
)

# Custom CSS
st.markdown("""
    <style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        color: #1f77b4;
        text-align: center;
        padding: 1rem 0;
    }
    </style>
""", unsafe_allow_html=True)

# Initialize session
if 'last_scan' not in st.session_state:
    st.session_state.last_scan = None

# Sidebar navigation
with st.sidebar:
    st.title("🛡️ Security Ops")
    st.markdown("---")
    
    page = st.radio(
        "Navigation",
        ["🏠 Dashboard", "🔍 System Checks", "📁 File Monitor", "⚙️ Processes", "🚨 IR Scenarios"]
    )
    
    st.markdown("---")
    st.markdown(f"**Last Scan:** {st.session_state.last_scan or 'Never'}")
    
    if st.button("🔄 Refresh All", use_container_width=True):
        st.session_state.last_scan = datetime.now().strftime("%H:%M:%S")
        st.rerun()

# Page: Dashboard
if page == "🏠 Dashboard":
    st.markdown('<div class="main-header">🛡️ Security Operations Dashboard</div>', unsafe_allow_html=True)
    
    col1, col2, col3, col4 = st.columns(4)
    
    checker = SecurityChecker()
    results = checker.run_all_checks()
    passed = sum(1 for r in results.values() if r['passed'])
    total = len(results)
    
    with col1:
        st.metric("Security Score", f"{(passed/total)*100:.0f}%")
    
    with col2:
        import psutil
        cpu = psutil.cpu_percent(interval=1)
        st.metric("CPU Usage", f"{cpu}%")
    
    with col3:
        mem = psutil.virtual_memory()
        st.metric("Memory", f"{mem.percent:.1f}%")
    
    with col4:
        st.metric("Processes", len(psutil.pids()))
    
    st.markdown("---")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("🔍 System Health")
        for check_name, result in results.items():
            st.write(f"**{check_name}**: {result['status']}")
            st.caption(result['details'])
    
    with col2:
        st.subheader("📊 Resource Usage")
        
        cpu_data = pd.DataFrame({
            'Metric': ['Used', 'Available'],
            'Value': [cpu, 100-cpu]
        })
        fig = px.pie(cpu_data, values='Value', names='Metric', title='CPU')
        st.plotly_chart(fig, use_container_width=True)

# Page: System Checks
elif page == "🔍 System Checks":
    st.title("🔍 System Security Checks")
    
    if st.button("▶️ Run Security Scan", type="primary"):
        with st.spinner("Running checks..."):
            checker = SecurityChecker()
            results = checker.run_all_checks()
            st.session_state.last_scan = datetime.now().strftime("%H:%M:%S")
            time.sleep(1)
        
        st.success("✅ Scan completed!")
        
        for check_name, result in results.items():
            with st.expander(f"{result['status']} {check_name}"):
                st.write(f"**Status:** {result['status']}")
                st.write(f"**Details:** {result['details']}")

# Page: File Monitor
elif page == "📁 File Monitor":
    st.title("📁 File Integrity Monitoring")
    
    monitor = FileMonitor()
    
    if st.button("🔍 Scan Files"):
        st.rerun()
    
    with st.spinner("Scanning..."):
        results = monitor.scan_files()
    
    df = pd.DataFrame(results)
    st.dataframe(df, use_container_width=True)
    
    st.metric("Files Monitored", len(results))

# Page: Processes
elif page == "⚙️ Processes":
    st.title("⚙️ Process Monitoring")
    
    monitor = ProcessMonitor()
    auto_refresh = st.checkbox("Auto-refresh (5s)")
    
    if auto_refresh:
        time.sleep(5)
        st.rerun()
    
    processes = monitor.get_processes()
    df = pd.DataFrame(processes)
    st.dataframe(df, use_container_width=True)
    
    col1, col2 = st.columns(2)
    with col1:
        st.metric("Total Processes", len(processes))
    with col2:
        suspicious = sum(1 for p in processes if '⚠️' in p['Status'])
        st.metric("Suspicious", suspicious)

# Page: IR Scenarios
elif page == "🚨 IR Scenarios":
    st.title("🚨 Incident Response Scenarios")
    
    scenarios = IncidentScenarios()
    all_scenarios = scenarios.get_all_scenarios()
    
    scenario_name = st.selectbox("Select Scenario", list(all_scenarios.keys()))
    scenario = all_scenarios[scenario_name]
    
    st.markdown(f"**Severity:** {scenario['severity']}")
    st.markdown(f"**Description:** {scenario['description']}")
    
    if st.button("🚀 Start Drill", type="primary"):
        st.balloons()
        st.success("Drill started!")
    
    st.markdown("---")
    st.subheader("📝 Response Steps")
    
    for step in scenario['steps']:
        col1, col2 = st.columns([10, 1])
        with col1:
            st.markdown(f"**{step}**")
        with col2:
            st.checkbox("✓", key=f"step_{step}", label_visibility="collapsed")

# Footer
st.markdown("---")
st.markdown("🛡️ Security Operations Dashboard | Built with Streamlit", unsafe_allow_html=True)
