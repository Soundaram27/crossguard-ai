
import streamlit as st

st.set_page_config(
    page_title="CROSSGUARD AI",
    page_icon="🚦",
    layout="wide"
)

st.title("CROSSGUARD AI")
st.subheader("AI-Powered Smart Crossing Risk Detection")

st.markdown("""
Detect Approaching Danger. Warn Before the Collision.
""")

st.divider()

st.header("Road Safety Monitoring Dashboard")

uploaded_video = st.file_uploader(
    "Upload a road video",
    type=["mp4", "avi", "mov"]
)

if uploaded_video:
    st.success("Video uploaded successfully!")
    st.video(uploaded_video)

st.info("AI detection and risk analysis will be integrated next.")
