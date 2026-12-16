"""Vercel Python catch-all API entrypoint for SARVASHREST AI."""
import sys
from pathlib import Path

# Vercel project root is /frontend; the backend package lives one level above.
REPOSITORY_ROOT = Path(__file__).resolve().parents[2]
if str(REPOSITORY_ROOT) not in sys.path:
    sys.path.insert(0, str(REPOSITORY_ROOT))

from backend.app.main import app
