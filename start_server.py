#!/usr/bin/env python3
"""
Startup script for the Travela API server.
This script provides an easy way to start the server with proper configuration.
"""

import uvicorn
import os
import sys
from pathlib import Path


def main():
    # Get the project root directory
    project_root = Path(__file__).parent

    # Change to project root
    os.chdir(project_root)

    # Check if media directories exist, create if not
    media_dir = project_root / "media"
    profiles_dir = media_dir / "profiles"

    media_dir.mkdir(exist_ok=True)
    profiles_dir.mkdir(exist_ok=True)

    print("🚀 Starting Travela API Server...")
    print(f"📁 Project root: {project_root}")
    print(f"📁 Media directory: {media_dir}")
    print("=" * 50)

    # Start the server
    uvicorn.run(
        "app.main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        log_level="info"
    )


if __name__ == "__main__":
    main()

