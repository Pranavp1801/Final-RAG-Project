def human_intervention(state):
    print("\n⚠️ No confident answer found.")
    response = input("Enter human response: ")
    return {
    "query": state["query"],
    "docs": state.get("docs", []),
    "answer": response
	}