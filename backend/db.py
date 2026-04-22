# backend/db.py – MongoDB connection utility
import os
from pathlib import Path
from dotenv import load_dotenv
from pymongo import MongoClient

# Load .env from the backend folder (local development)
_env_path = Path(__file__).resolve().parent / ".env"
load_dotenv(_env_path)

_client = None


def _get_secret(key: str, fallback_env: str = None, default=None):
    """Try Streamlit secrets first, then environment variables."""
    try:
        import streamlit as st
        return st.secrets[key]
    except (KeyError, FileNotFoundError, AttributeError):
        pass
    return os.getenv(fallback_env or key, default)


def get_client():
    """Return a cached MongoClient instance."""
    global _client
    if _client is None:
        # Try MONGO_URI (secrets.toml key) then MONGODB_URI (.env key)
        uri = _get_secret("MONGO_URI", fallback_env="MONGODB_URI")
        if not uri:
            raise RuntimeError(
                "MongoDB URI not set – add MONGO_URI to Streamlit secrets "
                "(Settings → Secrets on Streamlit Cloud) or set MONGODB_URI "
                "in backend/.env for local development."
            )
        _client = MongoClient(uri)
    return _client


def get_db():
    """Return the pymongo Database for Module A6."""
    db_name = _get_secret("MONGODB_DB_NAME", default="a6_clinical_alerts")
    return get_client()[db_name]
