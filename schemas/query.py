from pydantic import BaseModel

class QueryRequest(BaseModel):
    index: str
    filters: dict
    time_range: dict  # {"from": "", "to": ""}
