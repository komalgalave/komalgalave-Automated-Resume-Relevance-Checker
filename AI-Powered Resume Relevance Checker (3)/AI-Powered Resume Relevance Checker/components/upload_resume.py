import streamlit as st
import tempfile
import os
from pathlib import Path

def render_resume_upload():
    """Render the resume upload component"""
    st.subheader("📑 Upload Resume")
    
    uploaded_files = st.file_uploader(
        "Choose resume files",
        type=['pdf', 'docx'],
        accept_multiple_files=True,
        help="Upload PDF or DOCX format resumes"
    )
    
    if uploaded_files:
        st.success(f"✅ {len(uploaded_files)} file(s) uploaded successfully!")
        
        # Show file details
        for file in uploaded_files:
            st.write(f"📄 **{file.name}** ({file.size} bytes)")
        
        # Save files temporarily (for future backend integration)
        saved_paths = []
        for file in uploaded_files:
            # Create uploads directory if it doesn't exist
            upload_dir = Path("uploads/resumes")
            upload_dir.mkdir(parents=True, exist_ok=True)
            
            # Save file
            file_path = upload_dir / file.name
            with open(file_path, "wb") as f:
                f.write(file.getbuffer())
            saved_paths.append(str(file_path))
        
        return uploaded_files, saved_paths
    
    return None, []

def validate_resume_format(file):
    """Validate resume file format and size"""
    max_size = 10 * 1024 * 1024  # 10MB
    
    if file.size > max_size:
        st.error(f"❌ File {file.name} is too large (max 10MB)")
        return False
    
    if file.type not in ['application/pdf', 'application/vnd.openxmlformats-officedocument.wordprocessingml.document']:
        st.error(f"❌ Unsupported file type: {file.type}")
        return False
    
    return True