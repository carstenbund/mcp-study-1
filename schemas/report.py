from pydantic import BaseModel

class InvestigationReport(BaseModel):
    summary: str
    highlights: list[str]
