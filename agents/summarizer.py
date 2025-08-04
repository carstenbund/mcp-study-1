from tools.llm_wrapper import query_llm

def summarize_results(docs):
    return query_llm(f"""Summarize the following documents for threat investigation:
{docs}""")
