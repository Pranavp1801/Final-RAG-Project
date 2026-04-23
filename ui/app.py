
import sys
import os

# Add project root to Python path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
import streamlit as st
from src.rag_pipeline import run_pipeline

st.title("RAG Customer Support Bot")

query = st.text_input("Ask your question")

if query:
    answer = run_pipeline(query)
    st.write(answer)