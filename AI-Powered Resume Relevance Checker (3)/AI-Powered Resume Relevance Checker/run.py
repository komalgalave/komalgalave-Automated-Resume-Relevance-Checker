import subprocess
import sys
import os

def install_requirements():
    """Install required packages"""
    print("🔧 Installing requirements...")
    subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])

def run_app():
    """Run the Streamlit application"""
    print("🚀 Starting Resume Relevance Checker...")
    subprocess.run([sys.executable, "-m", "streamlit", "run", "frontend/app.py"])

if __name__ == "__main__":
    if "--install" in sys.argv:
        install_requirements()
    
    run_app()