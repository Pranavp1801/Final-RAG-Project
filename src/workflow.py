from langgraph.graph import StateGraph
from src.retriever import get_retriever
from src.llm import generate_answer
from src.routing import route_decision
from src.hitl import human_intervention


# 🔹 STEP 1: PROCESS NODE (RETRIEVAL + FILTERING)
def process_node(state):
    query = state["query"]
    db = get_retriever()

    # Get docs with similarity scores
    docs_with_scores = db.similarity_search_with_score(query, k=3)

    filtered_docs = []

    print("\n--- Retrieval Scores ---")
    for doc, score in docs_with_scores:
        print("Score:", score)

        # 🔥 IMPORTANT: filter threshold
        if score < 1.1:
            filtered_docs.append(doc)

    print("\nFiltered docs:", len(filtered_docs))

    return {
        "query": query,
        "docs": filtered_docs
    }


# 🔹 STEP 2: GENERATE NODE
def generate_node(state):
    answer = generate_answer(state["query"], state["docs"])

    return {
        "query": state["query"],
        "docs": state["docs"],
        "answer": answer
    }


# 🔹 STEP 3: BUILD GRAPH
def build_graph():
    graph = StateGraph(dict)

    # Nodes
    graph.add_node("process", process_node)
    graph.add_node("generate", generate_node)
    graph.add_node("hitl", human_intervention)

    # Entry point
    graph.set_entry_point("process")

    # 🔥 Conditional routing AFTER filtering
    graph.add_conditional_edges(
        "process",
        route_decision,
        {
            "generate": "generate",
            "hitl": "hitl"
        }
    )

    return graph.compile()