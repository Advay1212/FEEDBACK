import subprocess
import threading
import time
import webbrowser

def run_fastapi():
    """Run FastAPI server"""
    subprocess.run(["python", "-m", "uvicorn", "main:app", "--reload", "--host", "127.0.0.1", "--port", "8000"])

def run_streamlit():
    """Run Streamlit app"""
    time.sleep(3)  # Wait for FastAPI to start
    subprocess.run(["python", "-m", "streamlit", "run", "streamlit_app.py", "--server.port", "8501"])

def open_browser():
    """Open browser after apps start"""
    time.sleep(5)
    webbrowser.open("http://localhost:8501")

if __name__ == "__main__":
    print("🚀 Starting Feedback Analytics Platform...")
    print("📊 FastAPI Backend: http://127.0.0.1:8000")
    print("🎨 Streamlit Frontend: http://localhost:8501")
    
    # Start FastAPI in a separate thread
    fastapi_thread = threading.Thread(target=run_fastapi)
    fastapi_thread.daemon = True
    fastapi_thread.start()
    
    # Start browser opener in a separate thread
    browser_thread = threading.Thread(target=open_browser)
    browser_thread.daemon = True
    browser_thread.start()
    
    # Run Streamlit in main thread
    run_streamlit()