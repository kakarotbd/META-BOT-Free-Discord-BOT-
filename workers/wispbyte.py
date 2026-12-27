"""Wispbyte entry point for the shared persistent Discord worker."""
import asyncio
import sys
from pathlib import Path

# Wispbyte may execute this file directly, which puts the workers/ directory
# rather than the project root at sys.path[0]. Add the root first so our local
# workers package wins over any unrelated package named "workers" on the host.
PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from workers.runner import run_forever


asyncio.run(run_forever("wispbyte"))
