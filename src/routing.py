def route_decision(state):
    docs = state.get("docs", [])

    if not docs or len(docs) == 0:
        return "hitl"

    return "generate"