from schemas.query import QueryRequest

def build_dsl(context, field_map) -> QueryRequest:
    return QueryRequest(
        index="wazuh-alerts",
        filters={"src_ip": context.ip},
        time_range={"from": "now-" + context.interval, "to": "now"}
    )
