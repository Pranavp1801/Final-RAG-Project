from langchain_groq import ChatGroq
from dotenv import load_dotenv

load_dotenv()

def generate_answer(query, docs):
    context = "\n".join([doc.page_content for doc in docs])

    prompt = f"""
    Answer ONLY from the context below.
    If not found, say "I don't know".

    Context:
    {context}

    Question:
    {query}
    """

    llm = ChatGroq(
    model="llama-3.1-8b-instant",
    temperature=0
	)

    response = llm.invoke(prompt)
    return response.content