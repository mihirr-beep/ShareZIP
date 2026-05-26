import streamlit as st
import os

# Configuration
UPLOAD_DIR = "temp_uploads"

# Ensure the upload directory exists
if not os.path.exists(UPLOAD_DIR):
    os.makedirs(UPLOAD_DIR)

# Set up the page
st.set_page_config(page_title="ZIP File Share", page_icon="📁", layout="centered")

st.title("📁 Temporary ZIP File Share")
st.write("Upload a `.zip` file to share it temporarily. Anyone with the link can see and download the files below.")

# ==========================================
# 1. FILE UPLOAD SECTION
# ==========================================
st.header("Upload a ZIP File")
uploaded_file = st.file_uploader("Choose a ZIP file", type=["zip"])

if uploaded_file is not None:
    file_path = os.path.join(UPLOAD_DIR, uploaded_file.name)
    
    # Save the file to the local directory
    with open(file_path, "wb") as f:
        f.write(uploaded_file.getbuffer())
        
    st.success(f"Successfully uploaded: {uploaded_file.name}")
    uploaded_file = None # Reset uploader

st.divider()

# ==========================================
# 2. FILE DOWNLOAD SECTION
# ==========================================
st.header("Available Files")
files = os.listdir(UPLOAD_DIR)

if not files:
    st.info("No files are currently available for download.")
else:
    for file_name in files:
        file_path = os.path.join(UPLOAD_DIR, file_name)
        
        # Create columns for a clean layout: Name | Download | Delete
        col1, col2, col3 = st.columns([3, 1, 1])
        
        with col1:
            st.write(f"📦 **{file_name}**")
            
        with col2:
            with open(file_path, "rb") as f:
                st.download_button(
                    label="Download",
                    data=f,
                    file_name=file_name,
                    mime="application/zip",
                    key=f"download_{file_name}"
                )
                
        with col3:
            # Add a delete button to keep the server from filling up
            if st.button("Delete", key=f"delete_{file_name}"):
                os.remove(file_path)
                st.rerun() # Refresh the app to update the file list
