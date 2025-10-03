import streamlit as st
import requests
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime
import json

# Configure Streamlit page
st.set_page_config(
    page_title="Feedback Analytics Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# API Base URL
API_BASE_URL = "http://127.0.0.1:8000/api"

# Custom CSS for better styling
st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 2rem;
    }
    .metric-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 1rem;
        border-radius: 10px;
        color: white;
        text-align: center;
        margin: 0.5rem 0;
    }
    .success-message {
        background-color: #d4edda;
        color: #155724;
        padding: 0.75rem;
        border-radius: 0.25rem;
        border: 1px solid #c3e6cb;
    }
    .error-message {
        background-color: #f8d7da;
        color: #721c24;
        padding: 0.75rem;
        border-radius: 0.25rem;
        border: 1px solid #f5c6cb;
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'logged_in' not in st.session_state:
    st.session_state.logged_in = False
if 'user_data' not in st.session_state:
    st.session_state.user_data = None

def login_user(email, password):
    """Login user via API"""
    try:
        response = requests.post(f"{API_BASE_URL}/users/login", 
                               json={"email": email, "password": password})
        if response.status_code == 200:
            return True, response.json()
        else:
            return False, response.json().get('detail', 'Login failed')
    except Exception as e:
        return False, str(e)

def register_user(name, email, password):
    """Register user via API"""
    try:
        response = requests.post(f"{API_BASE_URL}/users/register",
                               json={"name": name, "email": email, "password": password})
        if response.status_code == 200:
            return True, "Registration successful! Please login."
        else:
            return False, response.json().get('detail', 'Registration failed')
    except Exception as e:
        return False, str(e)

def submit_feedback(name, email, message):
    """Submit feedback via API"""
    try:
        response = requests.post(f"{API_BASE_URL}/feedback/",
                               json={"name": name, "email": email, "message": message})
        if response.status_code == 201:
            return True, "Feedback submitted successfully!"
        else:
            return False, response.json().get('detail', 'Submission failed')
    except Exception as e:
        return False, str(e)

def get_all_feedback():
    """Get all feedback via API"""
    try:
        response = requests.get(f"{API_BASE_URL}/feedback/")
        if response.status_code == 200:
            return True, response.json()
        else:
            return False, []
    except Exception as e:
        return False, []

def analyze_csv_file(uploaded_file):
    """Analyze CSV file via API"""
    try:
        files = {"file": uploaded_file}
        response = requests.post(f"{API_BASE_URL}/analyze-feedback/", files=files)
        if response.status_code == 200:
            return True, response.json()
        else:
            return False, response.json().get('detail', 'Analysis failed')
    except Exception as e:
        return False, str(e)

# Main App Logic
def main():
    st.markdown('<h1 class="main-header">📊 Feedback Analytics Dashboard</h1>', unsafe_allow_html=True)
    
    # Sidebar Navigation
    with st.sidebar:
        st.image("https://via.placeholder.com/200x100/1f77b4/ffffff?text=Analytics", width=200)
        st.markdown("### Navigation")
        
        if not st.session_state.logged_in:
            page = st.selectbox("Choose Page", ["Login", "Register"])
        else:
            page = st.selectbox("Choose Page", ["Dashboard", "Submit Feedback", "View Feedback", "Analytics", "Logout"])
    
    # Authentication Pages
    if not st.session_state.logged_in:
        if page == "Login":
            login_page()
        elif page == "Register":
            register_page()
    else:
        # Main App Pages
        if page == "Dashboard":
            dashboard_page()
        elif page == "Submit Feedback":
            submit_feedback_page()
        elif page == "View Feedback":
            view_feedback_page()
        elif page == "Analytics":
            analytics_page()
        elif page == "Logout":
            st.session_state.logged_in = False
            st.session_state.user_data = None
            st.rerun()

def login_page():
    st.header("🔐 Login")
    
    with st.form("login_form"):
        email = st.text_input("Email", placeholder="Enter your email")
        password = st.text_input("Password", type="password", placeholder="Enter your password")
        submit = st.form_submit_button("Login", use_container_width=True)
        
        if submit:
            if email and password:
                success, result = login_user(email, password)
                if success:
                    st.session_state.logged_in = True
                    st.session_state.user_data = result
                    st.success("Login successful!")
                    st.rerun()
                else:
                    st.error(f"Login failed: {result}")
            else:
                st.error("Please fill in all fields")

def register_page():
    st.header("📝 Register")
    
    with st.form("register_form"):
        name = st.text_input("Full Name", placeholder="Enter your full name")
        email = st.text_input("Email", placeholder="Enter your email")
        password = st.text_input("Password", type="password", placeholder="Enter your password")
        confirm_password = st.text_input("Confirm Password", type="password", placeholder="Confirm your password")
        submit = st.form_submit_button("Register", use_container_width=True)
        
        if submit:
            if name and email and password and confirm_password:
                if password == confirm_password:
                    success, message = register_user(name, email, password)
                    if success:
                        st.success(message)
                    else:
                        st.error(f"Registration failed: {message}")
                else:
                    st.error("Passwords do not match")
            else:
                st.error("Please fill in all fields")

def dashboard_page():
    st.header(f"👋 Welcome, {st.session_state.user_data['name']}!")
    
    # Get feedback data for dashboard metrics
    success, feedback_data = get_all_feedback()
    
    if success and feedback_data:
        # Dashboard Metrics
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.markdown(f"""
            <div class="metric-card">
                <h3>{len(feedback_data)}</h3>
                <p>Total Feedback</p>
            </div>
            """, unsafe_allow_html=True)
        
        with col2:
            recent_feedback = len([f for f in feedback_data if f.get('timestamp')])
            st.markdown(f"""
            <div class="metric-card">
                <h3>{recent_feedback}</h3>
                <p>Recent Entries</p>
            </div>
            """, unsafe_allow_html=True)
        
        with col3:
            st.markdown(f"""
            <div class="metric-card">
                <h3>Active</h3>
                <p>System Status</p>
            </div>
            """, unsafe_allow_html=True)
        
        with col4:
            st.markdown(f"""
            <div class="metric-card">
                <h3>Live</h3>
                <p>Data Sync</p>
            </div>
            """, unsafe_allow_html=True)
        
        # Recent Feedback Preview
        st.subheader("📋 Recent Feedback")
        if feedback_data:
            df = pd.DataFrame(feedback_data)
            st.dataframe(df.head(5), use_container_width=True)
        
        # Quick Actions
        st.subheader("⚡ Quick Actions")
        col1, col2, col3 = st.columns(3)
        
        with col1:
            if st.button("📝 Submit New Feedback", use_container_width=True):
                st.switch_page("Submit Feedback")
        
        with col2:
            if st.button("📊 View Analytics", use_container_width=True):
                st.switch_page("Analytics")
        
        with col3:
            if st.button("👥 View All Feedback", use_container_width=True):
                st.switch_page("View Feedback")
    else:
        st.info("No feedback data available yet. Start by submitting some feedback!")

def submit_feedback_page():
    st.header("📝 Submit Feedback")
    
    with st.form("feedback_form"):
        col1, col2 = st.columns(2)
        
        with col1:
            name = st.text_input("Your Name", value=st.session_state.user_data['name'])
        
        with col2:
            email = st.text_input("Your Email", value=st.session_state.user_data.get('email', ''))
        
        message = st.text_area("Feedback Message", placeholder="Share your thoughts, suggestions, or concerns...", height=150)
        
        submit = st.form_submit_button("Submit Feedback", use_container_width=True)
        
        if submit:
            if name and email and message:
                success, result = submit_feedback(name, email, message)
                if success:
                    st.success(result)
                    st.balloons()
                else:
                    st.error(f"Submission failed: {result}")
            else:
                st.error("Please fill in all fields")

def view_feedback_page():
    st.header("👥 All Feedback")
    
    success, feedback_data = get_all_feedback()
    
    if success and feedback_data:
        # Search and Filter
        col1, col2 = st.columns([3, 1])
        
        with col1:
            search_term = st.text_input("🔍 Search feedback", placeholder="Search by name, email, or message...")
        
        with col2:
            st.write("")  # Spacing
            if st.button("🔄 Refresh", use_container_width=True):
                st.rerun()
        
        # Convert to DataFrame
        df = pd.DataFrame(feedback_data)
        
        # Apply search filter
        if search_term:
            mask = df.astype(str).apply(lambda x: x.str.contains(search_term, case=False, na=False)).any(axis=1)
            df = df[mask]
        
        # Display feedback
        st.subheader(f"📊 Showing {len(df)} feedback entries")
        
        for idx, feedback in df.iterrows():
            with st.expander(f"💬 {feedback['name']} - {feedback.get('timestamp', 'No date')}"):
                col1, col2 = st.columns([2, 1])
                
                with col1:
                    st.write(f"**Message:** {feedback['message']}")
                    st.write(f"**Email:** {feedback['email']}")
                
                with col2:
                    st.write(f"**ID:** {feedback['id']}")
                    if 'timestamp' in feedback:
                        st.write(f"**Date:** {feedback['timestamp']}")
    else:
        st.info("No feedback available yet.")

def analytics_page():
    # Center the content
    col1, col2, col3 = st.columns([1, 3, 1])
    
    with col2:
        st.header("📊 Advanced Analytics")
        
        # File Upload Section
        st.subheader("📁 Upload CSV for Analysis")
        uploaded_file = st.file_uploader("Choose a CSV file", type=['csv'])
    
    if uploaded_file is not None:
        # Show file details
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.metric("File Name", uploaded_file.name)
        
        with col2:
            st.metric("File Size", f"{uploaded_file.size} bytes")
        
        with col3:
            if st.button("🔍 Analyze File", use_container_width=True):
                with st.spinner("Analyzing your data..."):
                    success, result = analyze_csv_file(uploaded_file)
                    
                    if success:
                        st.success("Analysis completed successfully!")
                        
                        # Display Analysis Results
                        st.subheader("📈 Analysis Results")
                        
                        # Summary Statistics
                        col1, col2 = st.columns(2)
                        
                        with col1:
                            st.metric("Total Records", result.get('total_records', 0))
                        
                        with col2:
                            st.metric("Columns Analyzed", len(result.get('columns', [])))
                        
                        # Store result in session state for display outside columns
                        st.session_state.analysis_result = result
                        
                        # Charts will be displayed below in full width
                    
                    else:
                        st.error(f"Analysis failed: {result}")
    
    # Live Feedback Analytics
    st.subheader("📊 Live Feedback Analytics")
    
    success, feedback_data = get_all_feedback()
    
    if success and feedback_data:
        df = pd.DataFrame(feedback_data)
        
        # Basic Analytics
        col1, col2 = st.columns(2)
        
        with col1:
            # Feedback over time (if timestamp available)
            if 'timestamp' in df.columns:
                df['timestamp'] = pd.to_datetime(df['timestamp'])
                daily_counts = df.groupby(df['timestamp'].dt.date).size()
                
                fig = px.line(x=daily_counts.index, y=daily_counts.values,
                             title="Feedback Volume Over Time",
                             labels={'x': 'Date', 'y': 'Number of Feedback'})
                st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            # Feedback length distribution
            df['message_length'] = df['message'].str.len()
            fig = px.histogram(df, x='message_length',
                              title="Feedback Message Length Distribution",
                              labels={'x': 'Message Length', 'y': 'Count'})
            st.plotly_chart(fig, use_container_width=True)
        
        # Word Cloud-like analysis
        st.subheader("🔤 Most Common Words")
        all_text = ' '.join(df['message'].astype(str))
        words = all_text.lower().split()
        word_freq = pd.Series(words).value_counts().head(20)
        
        fig = px.bar(x=word_freq.values, y=word_freq.index,
                    orientation='h',
                    title="Top 20 Most Frequent Words",
                    labels={'x': 'Frequency', 'y': 'Words'})
        st.plotly_chart(fig, use_container_width=True)
    
    else:
        st.info("No feedback data available for live analytics.")
    
    # Display AI Analysis outside column structure if available
    if hasattr(st.session_state, 'analysis_result') and st.session_state.analysis_result:
        result = st.session_state.analysis_result
        
        # AI Analysis - Full Width
        if 'analysis' in result:
            st.subheader("🤖 AI-Powered Insights")
            # Clean and format the HTML content
            analysis_content = result['analysis']
            # Fix HTML encoding issues
            analysis_content = analysis_content.replace('&lt;', '<').replace('&gt;', '>')
            analysis_content = analysis_content.replace('</body>', '')
            
            # Add custom CSS for better formatting
            st.markdown("""
            <style>
            .analysis-content {
                background-color: #f8f9fa;
                padding: 20px;
                border-radius: 10px;
                border-left: 4px solid #007bff;
                margin: 10px auto;
                max-width: 1000px;
                text-align: left;
            }
            .analysis-content h3 {
                color: #2c3e50;
                margin-top: 20px;
                margin-bottom: 10px;
            }
            .analysis-content ul {
                margin-left: 20px;
            }
            .analysis-content li {
                margin-bottom: 8px;
                line-height: 1.6;
            }
            .analysis-content p {
                line-height: 1.6;
                margin-bottom: 15px;
            }
            </style>
            """, unsafe_allow_html=True)
            
            # Display the formatted content
            st.markdown(f'<div class="analysis-content">{analysis_content}</div>', unsafe_allow_html=True)
            
            # Charts
            if 'charts' in result and result['charts']:
                st.subheader("📊 Interactive Visualizations")
                
                for chart_name, chart_html in result['charts'].items():
                    st.markdown(f"### {chart_name.replace('_', ' ').title()}")
                    st.components.v1.html(chart_html, height=500)
            
            # Raw Data Preview
            if st.checkbox("Show Raw Analysis Data", key="analysis_raw_data"):
                st.json(result)

if __name__ == "__main__":
    main()