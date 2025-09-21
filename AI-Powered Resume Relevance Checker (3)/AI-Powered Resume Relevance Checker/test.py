#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Enhanced diagnostic test for Streamlit
"""

import streamlit as st
import sys
import platform
import time
from datetime import datetime

# Force page config at the very top
st.set_page_config(
    page_title="Diagnostic Test",
    page_icon="🔧",
    layout="wide"
)

# Debug information
st.title("🔧 Streamlit Diagnostic Test")
st.write("If you can see this, Streamlit is working! 🎉")

# Current time to show it's live
st.write(f"⏰ Current time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")

# System information
st.subheader("📊 System Information")
col1, col2 = st.columns(2)

with col1:
    st.write("**Python Version:**", sys.version)
    st.write("**Platform:**", platform.system())
    st.write("**Machine:**", platform.machine())

with col2:
    st.write("**Streamlit Version:**")
    try:
        import streamlit as st_version
        st.write(st_version.__version__)
    except:
        st.write("Cannot determine version")

# Interactive elements test
st.subheader("🎮 Interactive Elements Test")

# Button test
if st.button("🚀 Click Me!"):
    st.success("✅ Button works!")
    st.balloons()

# Input test
name = st.text_input("Enter your name:", "Test User")
st.write(f"Hello, **{name}**! 👋")

# Selectbox test
option = st.selectbox(
    "Choose an option:",
    ["Option 1", "Option 2", "Option 3"]
)
st.write(f"You selected: **{option}**")

# Chart test
st.subheader("📈 Chart Test")
try:
    import pandas as pd
    import numpy as np
    
    # Generate sample data
    chart_data = pd.DataFrame(
        np.random.randn(20, 3),
        columns=['A', 'B', 'C']
    )
    
    st.line_chart(chart_data)
    st.success("✅ Charts working!")
    
except ImportError as e:
    st.error(f"❌ Missing library: {e}")
except Exception as e:
    st.error(f"❌ Chart error: {e}")

# File upload test
st.subheader("📁 File Upload Test")
uploaded_file = st.file_uploader("Upload any file for testing")
if uploaded_file:
    st.success(f"✅ File uploaded: {uploaded_file.name}")

# Progress bar test
st.subheader("⏳ Progress Bar Test")
if st.button("Start Progress Test"):
    progress_bar = st.progress(0)
    status_text = st.empty()
    
    for i in range(100):
        progress_bar.progress(i + 1)
        status_text.text(f'Progress: {i+1}%')
        time.sleep(0.01)
    
    status_text.text('✅ Progress test complete!')

# Sidebar test
with st.sidebar:
    st.header("📋 Sidebar Test")
    st.write("If you see this, sidebar works!")
    
    st.metric("Test Metric", "100%", "10%")
    
    if st.button("Sidebar Button"):
        st.success("Sidebar button works!")

# Footer
st.markdown("---")
st.markdown("""
<div style='text-align: center; padding: 20px;'>
    <h3>🎯 Diagnostic Complete!</h3>
    <p>If you can see all the elements above, Streamlit is working correctly!</p>
    <p><strong>Next step:</strong> Replace this test file with your main application.</p>
</div>
""", unsafe_allow_html=True)

# Auto-refresh indicator
st.markdown(f"<small>Last updated: {datetime.now().strftime('%H:%M:%S')}</small>", unsafe_allow_html=True)