from pydantic import BaseModel

class InvestigationContext(BaseModel):
    ip: str
    interval: str  # e.g., '24h'
