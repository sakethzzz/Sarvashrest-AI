"""Vercel Python catch-all API entrypoint for SARVASHREST AI."""
import sys
from pathlib import Path

# Vercel executes this function from /var/task; add the sibling api/ package root.
API_ROOT = Path(__file__).resolve().parent
if str(API_ROOT) not in sys.path:
    sys.path.insert(0, str(API_ROOT))

from app.main import app
