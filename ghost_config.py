"""
Eidolon - Central Configuration
All runtime behaviour is controlled from here and via environment variables.
"""
import os
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

# Project root 
ROOT_DIR = Path(__file__).parent

# Operational Mode 
# Set GHOST_DEMO_MODE=true in .env for conference demo behaviour:
#   - Rich terminal output of ghost payload
#   - In-memory Qdrant (no Docker needed)
#   - HITL waits for Enter key from audience
DEMO_MODE: bool = os.getenv("GHOST_DEMO_MODE", "false").lower() == "true"

# Service Namespace 
# Used to namespace node IDs across multi-service deployments:  "svc::h_7b9x"
SERVICE_NAMESPACE: str = os.getenv("GHOST_SERVICE", "default-svc")

# Watch Target 
WATCH_PATH: str = os.getenv("GHOST_WATCH_PATH", str(ROOT_DIR / "demo" / "app_test.py"))
WATCH_RECURSIVE: bool = os.getenv("GHOST_WATCH_RECURSIVE", "false").lower() == "true"

# Mapper (Local DB) 
MAPPER_DB_PATH: str = os.getenv("GHOST_MAPPER_DB", str(ROOT_DIR / ".ghost_mapper.db"))
SESSION_KEY_PATH: str = os.getenv("GHOST_SESSION_KEY", str(ROOT_DIR / ".ghost_session_key"))

# HuggingFace 
HF_TOKEN: str = os.getenv("HF_TOKEN", "")

# LLM models via HF Serverless Inference API
# Sizing rationale:
#   Triage  = speed-critical (7B: fast, cheap, sufficient for error classification)
#   Diagnosis = quality-critical (32B: original V1 model, confirmed reliable on HF Pro)
#   Judge   = reliability-critical (Mistral 7B: different family = genuine 2nd opinion, no 504s)
# Override any model via .env: HF_TRIAGE_MODEL=..., HF_DIAGNOSIS_MODEL=..., HF_JUDGE_MODEL=...
HF_TRIAGE_MODEL: str = os.getenv("HF_TRIAGE_MODEL", "Qwen/Qwen2.5-Coder-7B-Instruct")
HF_DIAGNOSIS_MODEL: str = os.getenv("HF_DIAGNOSIS_MODEL", "Qwen/Qwen2.5-Coder-32B-Instruct")
HF_JUDGE_MODEL: str = os.getenv("HF_JUDGE_MODEL", "Qwen/Qwen2.5-7B-Instruct")
# Note: use the non-coder variant as judge - different training objective gives genuine
# second opinion vs the coder-32B diagnosis model. Confirmed chat endpoint on HF Pro.

# Per-role max_tokens limits - prevents overgeneration which wastes time.
# JSON responses are compact; these are generous upper bounds.
HF_TRIAGE_MAX_TOKENS: int = int(os.getenv("HF_TRIAGE_MAX_TOKENS", "512"))    # JSON ~80 tokens
HF_DIAGNOSIS_MAX_TOKENS: int = int(os.getenv("HF_DIAGNOSIS_MAX_TOKENS", "1500")) # 2 hypotheses ~600-800 tokens
HF_JUDGE_MAX_TOKENS: int = int(os.getenv("HF_JUDGE_MAX_TOKENS", "256"))     # verdict + one line

# Embedding model - loaded locally (no API call needed)
HF_EMBEDDING_MODEL: str = os.getenv("HF_EMBEDDING_MODEL", "Salesforce/codet5p-110m-embedding")

# Vector Store (Qdrant) 
QDRANT_HOST: str = os.getenv("QDRANT_HOST", "localhost")
QDRANT_PORT: int = int(os.getenv("QDRANT_PORT", "6333"))
QDRANT_COLLECTION: str = os.getenv("QDRANT_COLLECTION", "ghost_nodes")
QDRANT_VECTOR_DIM: int = 256  # CodeT5+ 110M embedding dim

# In DEMO_MODE, use in-memory Qdrant (no Docker needed)
QDRANT_IN_MEMORY: bool = DEMO_MODE or os.getenv("QDRANT_IN_MEMORY", "false").lower() == "true"

# Graph Store (FalkorDB) 
FALKORDB_HOST: str = os.getenv("FALKORDB_HOST", "localhost")
FALKORDB_PORT: int = int(os.getenv("FALKORDB_PORT", "6379"))
FALKORDB_GRAPH: str = os.getenv("FALKORDB_GRAPH", "ghost_cpg")

# NATS JetStream 
NATS_URL: str = os.getenv("NATS_URL", "nats://localhost:4222")
NATS_SUBJECT: str = "ghost.delta"
NATS_STREAM: str = "GHOST"

# LangSmith Observability 
# Set LANGSMITH_API_KEY in .env - LangGraph auto-enables tracing when present.
# Live trace at: https://smith.langchain.com/  (project: ghost-twin)
LANGSMITH_API_KEY: str = os.getenv("LANGSMITH_API_KEY", "")
LANGSMITH_PROJECT: str = os.getenv("LANGCHAIN_PROJECT", "ghost-twin")
if LANGSMITH_API_KEY:
    os.environ["LANGCHAIN_TRACING_V2"] = "true"
    os.environ["LANGCHAIN_PROJECT"] = LANGSMITH_PROJECT
    os.environ["LANGSMITH_API_KEY"] = LANGSMITH_API_KEY

# MTTD Measurement 
# Prints elapsed seconds from pipeline start → patch synthesis for demo impact.
MTTD_MODE: bool = os.getenv("GHOST_MTTD_MODE", "true").lower() == "true"

# Deduplication 
# Cosine similarity threshold above which an incoming error is considered a duplicate.
DEDUP_SIMILARITY_THRESHOLD: float = float(os.getenv("GHOST_DEDUP_THRESHOLD", "0.92"))

# Agent 
AGENT_MAX_HYPOTHESES: int = int(os.getenv("AGENT_MAX_HYPOTHESES", "2"))
AGENT_CONTEXT_TOP_K: int = int(os.getenv("AGENT_CONTEXT_TOP_K", "5"))
AGENT_GRAPH_DEPTH: int = int(os.getenv("AGENT_GRAPH_DEPTH", "2"))
CONFIDENCE_THRESHOLD_AUTO: float = float(os.getenv("CONFIDENCE_THRESHOLD_AUTO", "0.85"))
CONFIDENCE_THRESHOLD_WARN: float = float(os.getenv("CONFIDENCE_THRESHOLD_WARN", "0.65"))

# Security 
PAYLOAD_SCAN_ENABLED: bool = os.getenv("GHOST_PAYLOAD_SCAN", "true").lower() == "true"

# Web Dashboard Mode 
# Set by launch_web.py automatically. Switches HITL from terminal prompt to
# browser button via HITLBridge. CLI mode is unaffected.
WEB_MODE: bool = os.getenv("GHOST_WEB_MODE", "false").lower() == "true"
