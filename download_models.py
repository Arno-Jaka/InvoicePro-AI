#!/usr/bin/env python3
"""Pre-download the FastEmbed embedding model so the server starts instantly."""

import os
import time
from pathlib import Path

_AI_DIR = Path(__file__).parent
_CACHE_DIR = _AI_DIR / "tmp" / "embedder_cache"
_CACHE_DIR.mkdir(parents=True, exist_ok=True)

os.environ["FASTEMBED_CACHE_PATH"] = str(_CACHE_DIR)

print(f"Downloading embedding model to: {_CACHE_DIR}")
start = time.time()

from agno.knowledge.embedder.fastembed import FastEmbedEmbedder

embedder = FastEmbedEmbedder(id="BAAI/bge-small-en-v1.5")
_ = embedder.get_embedding("warm up")

elapsed = time.time() - start
print(f"Done in {elapsed:.1f}s — model cached at {_CACHE_DIR}")
