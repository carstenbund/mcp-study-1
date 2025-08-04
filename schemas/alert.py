from pydantic import BaseModel

class Alert(BaseModel):
    id: str
    rule: str
    description: str
    timestamp: str
    src_ip: str | None = None
    dst_ip: str | None = None
