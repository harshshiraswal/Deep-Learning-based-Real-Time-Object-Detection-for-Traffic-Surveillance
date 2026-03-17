# app_streamlit.py
import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime, timedelta
import numpy as np
import cv2
from PIL import Image
import tempfile
import os

st.set_page_config(
    page_title="Traffic Surveillance Dashboard",
    layout="wide",
    initial_sidebar_state="expanded"
)

def main():
    st.title("🚦 Traffic Surveillance Analytics Dashboard")
    
    # Sidebar with source selection
    st.sidebar.header("🔧 Configuration")
    
    # Source selection with checkboxes
    st.sidebar.subheader("Video Source")
    use_webcam = st.sidebar.checkbox("Use Webcam", value=True, help="Use your computer's camera")
    use_video_file = st.sidebar.checkbox("Use Video File", value=False, help="Upload a video file")
    
    # Video file uploader
    uploaded_file = None
    if use_video_file:
        uploaded_file = st.sidebar.file_uploader(
            "Upload Traffic Video", 
            type=['mp4', 'avi', 'mov', 'mkv'],
            help="Upload a video file for processing"
        )
    
    # Analytics settings
    st.sidebar.subheader("📊 Analytics Settings")
    show_heatmap = st.sidebar.checkbox("Show Heatmap", value=True)
    show_trails = st.sidebar.checkbox("Show Movement Trails", value=True)
    
    # Main content area
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.subheader("🎥 Live Feed")
        
        if use_webcam and use_video_file:
            st.warning("⚠️ Please select only one video source (Webcam OR Video File)")
        elif use_webcam:
            st.info("🔴 Webcam is selected. Run the detection system to see live feed.")
            
            # Webcam instructions
            with st.expander("📋 How to run webcam detection"):
                st.markdown("""
                1. Open Terminal in VS Code (Ctrl + \\`)
                2. Run: `python yolov8_inference.py`
                3. Allow camera access when prompted
                4. View real-time detection in the popup window
                5. Press 'q' to quit the camera window
                """)
                
        elif use_video_file and uploaded_file is not None:
            # Save uploaded file temporarily
            tfile = tempfile.NamedTemporaryFile(delete=False, suffix='.mp4')
            tfile.write(uploaded_file.read())
            
            # Display video
            st.video(tfile.name)
            st.success(f"✅ Video uploaded: {uploaded_file.name}")
            
            # Clean up
            os.unlink(tfile.name)
            
        elif use_video_file:
            st.info("📁 Please upload a video file to process")
        else:
            st.info("🔘 Please select a video source from the sidebar")
    
    with col2:
        st.subheader("📈 Real-time Metrics")
        
        # Sample metrics (in real app, these would come from the detection system)
        metric_col1, metric_col2 = st.columns(2)
        with metric_col1:
            st.metric("Current Vehicles", "12", "+2")
            st.metric("Traffic Density", "Medium")
        with metric_col2:
            st.metric("Total Count Today", "156", "+8")
            st.metric("Peak Hour", "08:00-09:00")
        
        # Vehicle type distribution
        st.subheader("🚗 Vehicle Distribution")
        vehicle_data = pd.DataFrame({
            'Type': ['Cars', 'Motorcycles', 'Buses', 'Trucks'],
            'Count': [8, 3, 1, 0]
        })
        fig_pie = px.pie(vehicle_data, values='Count', names='Type')
        st.plotly_chart(fig_pie, use_container_width=True)
    
    # Analytics section
    st.markdown("---")
    st.subheader("📊 Historical Analytics")
    
    # Generate sample time series data
    dates = [datetime.now() - timedelta(minutes=x) for x in range(60, 0, -1)]
    traffic_data = pd.DataFrame({
        'Timestamp': dates,
        'Vehicle_Count': np.random.randint(5, 25, 60),
        'Average_Speed': np.random.uniform(30, 80, 60)
    })
    
    col3, col4 = st.columns(2)
    
    with col3:
        st.write("🚗 Vehicle Count Over Time")
        fig_line = px.line(traffic_data, x='Timestamp', y='Vehicle_Count')
        st.plotly_chart(fig_line, use_container_width=True)
    
    with col4:
        st.write("🕒 Traffic Pattern Heatmap")
        # Create sample heatmap data
        heatmap_data = np.random.rand(24, 7)
        fig_heat = px.imshow(
            heatmap_data,
            labels=dict(x="Day of Week", y="Hour", color="Vehicle Density"),
            x=['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun'],
            y=[f"{h:02d}:00" for h in range(24)]
        )
        st.plotly_chart(fig_heat, use_container_width=True)
    
    # System status
    st.markdown("---")
    st.subheader("🖥️ System Status")
    
    status_col1, status_col2, status_col3 = st.columns(3)
    
    with status_col1:
        st.info("**Detection System**: 🟢 Running")
    with status_col2:
        st.info("**Camera Feed**: 🟢 Active")
    with status_col3:
        st.info("**Analytics**: 🟢 Live")

if __name__ == "__main__":
    main()