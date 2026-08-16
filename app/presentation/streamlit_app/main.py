import streamlit as st
import plotly.graph_objects as go
from utils import (
    load_css, metric_card, horizontal_bar, circular_progress,
    quick_action, resume_list_item, interview_list_item,
    quote_block, top_bar, custom_sidebar
)

# Page configuration
st.set_page_config(
    page_title="ATS + Interview Trainer Dashboard",
    page_icon="📄",
    layout="wide",
    initial_sidebar_state="collapsed" # We are using a custom sidebar
)

# Load CSS
st.markdown(load_css("style.css"), unsafe_allow_html=True)

# Custom Sidebar
with st.sidebar:
    st.markdown(custom_sidebar(), unsafe_allow_html=True)

# Top Bar
st.markdown(top_bar("Sparsh Bhardwaj", "S"), unsafe_allow_html=True)

# Icons (SVG paths for the metric cards)
icon_ats = '<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"></path><polyline points="14 2 14 8 20 8"></polyline><line x1="16" y1="13" x2="8" y2="13"></line><line x1="16" y1="17" x2="8" y2="17"></line><polyline points="10 9 9 9 8 9"></polyline></svg>'
icon_resumes = '<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"></path><polyline points="14 2 14 8 20 8"></polyline><polyline points="9 15 11 17 15 13"></polyline></svg>'
icon_interviews = '<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 11.5a8.38 8.38 0 0 1-.9 3.8 8.5 8.5 0 0 1-7.6 4.7 8.38 8.38 0 0 1-3.8-.9L3 21l1.9-5.7a8.38 8.38 0 0 1-.9-3.8 8.5 8.5 0 0 1 4.7-7.6 8.38 8.38 0 0 1 3.8-.9h.5a8.48 8.48 0 0 1 8 8v.5z"></path><circle cx="12" cy="12" r="1"></circle><circle cx="16" cy="12" r="1"></circle><circle cx="8" cy="12" r="1"></circle></svg>'
icon_score = '<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M20 21v-2a4 4 0 0 0-4-4H8a4 4 0 0 0-4 4v2"></path><circle cx="12" cy="7" r="4"></circle></svg>'

# --- KPI Cards Row ---
c1, c2, c3, c4 = st.columns(4)
with c1:
    st.markdown(metric_card("ATS Score", '82 <span style="font-size:16px; color:#a0aec0; font-weight:500;">/ 100</span>', '<span style="color:#16a34a;">Good Score</span>', icon_ats, "bg-purple-light"), unsafe_allow_html=True)
with c2:
    st.markdown(metric_card("Resumes Analyzed", "3", "This Month", icon_resumes, "bg-green-light"), unsafe_allow_html=True)
with c3:
    st.markdown(metric_card("Interviews Practiced", "12", "This Month", icon_interviews, "bg-blue-light"), unsafe_allow_html=True)
with c4:
    st.markdown(metric_card("Average Score", "76%", "In Interviews", icon_score, "bg-orange-light"), unsafe_allow_html=True)

st.write("") # Spacer

# --- Middle Row ---
col_ats, col_trend, col_actions = st.columns([1.2, 1.5, 0.8])

with col_ats:
    st.markdown('<div class="section-container">', unsafe_allow_html=True)
    st.markdown('<div class="section-title">ATS Score Overview</div>', unsafe_allow_html=True)
    
    # Internal columns for the ATS overview
    in_c1, in_c2 = st.columns([0.8, 1.2])
    with in_c1:
        st.markdown(circular_progress(82), unsafe_allow_html=True)
    with in_c2:
        st.markdown(horizontal_bar("Keyword Match", 88), unsafe_allow_html=True)
        st.markdown(horizontal_bar("Skills Match", 84), unsafe_allow_html=True)
        st.markdown(horizontal_bar("Experience Relevance", 75), unsafe_allow_html=True)
        st.markdown(horizontal_bar("Education", 90), unsafe_allow_html=True)
        st.markdown(horizontal_bar("Formatting", 80), unsafe_allow_html=True)
        st.markdown(horizontal_bar("Overall Structure", 75), unsafe_allow_html=True)
    
    st.markdown('</div>', unsafe_allow_html=True)

with col_trend:
    st.markdown('<div class="section-container" style="padding-bottom: 0px;">', unsafe_allow_html=True)
    st.markdown("""
        <div class="section-title">
            Score Trend
            <select style="border: 1px solid #edf2f7; border-radius: 6px; padding: 4px 8px; font-size: 12px; color: #4a5568; outline: none;">
                <option>Last 30 Days</option>
            </select>
        </div>
    """, unsafe_allow_html=True)
    
    # Create line chart with Plotly
    x_data = ['May 05', 'May 12', 'May 19', 'May 26', 'Jun 02']
    y_data = [45, 60, 70, 78, 82]
    
    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=x_data, y=y_data,
        mode='lines+markers+text',
        text=['', '', '', '', '82'], # Only show text for the last one
        textposition='top center',
        textfont=dict(color='white', size=10),
        marker=dict(size=8, color='#7c3aed'),
        line=dict(color='#7c3aed', width=2),
    ))
    
    # Customize layout to match the image
    fig.update_layout(
        margin=dict(l=0, r=0, t=10, b=0),
        height=220,
        plot_bgcolor='white',
        paper_bgcolor='white',
        xaxis=dict(showgrid=True, gridcolor='#f1f5f9', tickfont=dict(color='#94a3b8', size=11)),
        yaxis=dict(showgrid=True, gridcolor='#f1f5f9', range=[0, 100], tickvals=[0, 25, 50, 75, 100], tickfont=dict(color='#94a3b8', size=11)),
    )
    
    st.plotly_chart(fig, use_container_width=True, config={'displayModeBar': False})
    
    st.markdown('</div>', unsafe_allow_html=True)

with col_actions:
    st.markdown('<div class="section-container">', unsafe_allow_html=True)
    st.markdown('<div class="section-title">Quick Actions</div>', unsafe_allow_html=True)
    
    icon_upload = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"></path><polyline points="17 8 12 3 7 8"></polyline><line x1="12" y1="3" x2="12" y2="15"></line></svg>'
    icon_analyze = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><line x1="18" y1="20" x2="18" y2="10"></line><line x1="12" y1="20" x2="12" y2="4"></line><line x1="6" y1="20" x2="6" y2="14"></line></svg>'
    icon_check = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M22 11.08V12a10 10 0 1 1-5.93-9.14"></path><polyline points="22 4 12 14.01 9 11.01"></polyline></svg>'
    icon_practice = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 11.5a8.38 8.38 0 0 1-.9 3.8 8.5 8.5 0 0 1-7.6 4.7 8.38 8.38 0 0 1-3.8-.9L3 21l1.9-5.7a8.38 8.38 0 0 1-.9-3.8 8.5 8.5 0 0 1 4.7-7.6 8.38 8.38 0 0 1 3.8-.9h.5a8.48 8.48 0 0 1 8 8v.5z"></path></svg>'
    
    st.markdown(quick_action("Upload Resume", icon_upload, "btn-purple"), unsafe_allow_html=True)
    st.markdown(quick_action("Analyze Resume", icon_analyze, "btn-blue"), unsafe_allow_html=True)
    st.markdown(quick_action("Check ATS Score", icon_check, "btn-green"), unsafe_allow_html=True)
    st.markdown(quick_action("Practice Interview", icon_practice, "btn-orange"), unsafe_allow_html=True)
    
    st.markdown('</div>', unsafe_allow_html=True)

# --- Bottom Row ---
col_resumes, col_practice, col_quote = st.columns([1.2, 1.5, 0.8])

with col_resumes:
    st.markdown('<div class="section-container">', unsafe_allow_html=True)
    st.markdown("""
        <div class="section-title">
            Recent Resumes
            <span style="font-size: 13px; color: #7c3aed; font-weight: 500; cursor: pointer;">View All</span>
        </div>
    """, unsafe_allow_html=True)
    
    st.markdown(resume_list_item("Sparsh_Bhardwaj_Resume.pdf", "02 Jun 2025", 82), unsafe_allow_html=True)
    st.markdown(resume_list_item("Software_Developer_Resume.pdf", "25 May 2025", 78), unsafe_allow_html=True)
    st.markdown(resume_list_item("Computer_Science_Resume.pdf", "18 May 2025", 65), unsafe_allow_html=True)
    
    st.markdown('</div>', unsafe_allow_html=True)

with col_practice:
    st.markdown('<div class="section-container">', unsafe_allow_html=True)
    st.markdown("""
        <div class="section-title">
            Recent Interview Practice
            <span style="font-size: 13px; color: #7c3aed; font-weight: 500; cursor: pointer;">View All</span>
        </div>
    """, unsafe_allow_html=True)
    
    st.markdown(interview_list_item("DSA", "bg-orange-light", "Data Structures - Easy", "02 Jun 2025", "10", 80), unsafe_allow_html=True)
    st.markdown(interview_list_item("Java", "bg-blue-light", "Java - OOPs Concepts", "29 May 2025", "8", 75), unsafe_allow_html=True)
    st.markdown(interview_list_item("HR", "bg-purple-light", "HR Interview Questions", "25 May 2025", "6", 70), unsafe_allow_html=True)
    
    st.markdown('</div>', unsafe_allow_html=True)

with col_quote:
    # We don't put this in a section-container, quote_block has its own styling
    st.markdown(quote_block("The only way to do great work is to love what you do.", "Steve Jobs"), unsafe_allow_html=True)

# --- Footer ---
st.markdown("""
<div style="text-align: center; margin-top: 40px; padding-bottom: 20px; font-size: 13px; color: #94a3b8;">
    © 2025 ATS + Interview Trainer. All rights reserved.
</div>
""", unsafe_allow_html=True)
