import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    APP_ENV = os.getenv("APP_ENV", "local")
    APP_PORT = int(os.getenv("APP_PORT", "5000"))
    MODEL_PROVIDER = os.getenv("MODEL_PROVIDER", "mock")
    ENABLE_AUDIT_LOG = os.getenv("ENABLE_AUDIT_LOG", "true").lower() == "true"
    ENABLE_RAW_AUDIT_LOG = os.getenv("ENABLE_RAW_AUDIT_LOG", "false").lower() == "true"
    ENABLE_GUARDRAILS = os.getenv("ENABLE_GUARDRAILS", "true").lower() == "true"
