"""Run the FastAPI backend with correct module path handling.

Run this script from the project root:
    python run_server.py

This ensures "models" and "backend" packages are importable even when running
from root without modifying PYTHONPATH.

For HuggingFace Spaces, set PORT=7860 (default).
For local development, PORT defaults to 8080.
For Render, PORT is set automatically via environment variables.
"""

import os
import sys

# Ensure the project root is on sys.path
ROOT = os.path.dirname(os.path.abspath(__file__))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

import uvicorn

if __name__ == "__main__":
    # Port configuration: HuggingFace Spaces (7860), Render (auto), Local (8080)
    port = int(os.environ.get("PORT", 7860))
    
    # Detect environment
    is_production = os.environ.get("RENDER") is not None or os.environ.get("SPACE_ID") is not None
    reload = not is_production  # Disable reload in production
    
    uvicorn.run(
        "backend.app:app",
        host="0.0.0.0",
        port=port,
        reload=reload,
        log_level="info"
    )
