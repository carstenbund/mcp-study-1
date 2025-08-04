from schemas.alert import Alert
from schemas.context import InvestigationContext
from tools.llm_wrapper import query_llm

def extract_context(alert: Alert) -> InvestigationContext:
    prompt = f"""Analyze the following Wazuh alert and determine what context is needed:
{alert.model_dump_json(indent=2)}
Provide IP and investigation time window."""
    response = query_llm(prompt)
    return InvestigationContext(**response)
