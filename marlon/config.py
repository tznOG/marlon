"""Local configuration; no credentials belong in source control."""

import os
from pathlib import Path
from dotenv import load_dotenv

load_dotenv(Path(__file__).resolve().parent.parent / ".env", override=False)
TOKEN = os.getenv("DISCORD_TOKEN", "")
GROQ_API_KEY = os.getenv("GROQ_API_KEY", "")
MOEDA_EMOJI = os.getenv("MOEDA_EMOJI", "💰")


def _int_env(name, default=0):
    """An integer env var; empty or non-numeric values fall back to the default instead of crashing startup."""
    try:
        return int(os.environ.get(name, "") or default)
    except ValueError:
        return default


ID_CARGO_MEMBRO = _int_env("ID_CARGO_MEMBRO")
ID_CANAL_LOGS = _int_env("ID_CANAL_LOGS")
DATABASE_PATH = os.getenv("DATABASE_PATH", "emblemas.db")
