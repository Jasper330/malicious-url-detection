import os
import sys
import uvicorn

if __name__ == "__main__":
    # Ensure current directory is root
    sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    print("=" * 70)
    print("Starting Malicious URL Detection Web Application (FastAPI)")
    print("Host: http://127.0.0.1:8000")
    print("Accessible via browser at: http://localhost:8000")
    print("=" * 70)
    uvicorn.run("backend.app:app", host="127.0.0.1", port=8000, reload=False, log_level="info")

