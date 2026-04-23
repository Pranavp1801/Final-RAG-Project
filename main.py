import sys
import os
sys.path.append(os.path.abspath("src"))

from src.rag_pipeline import run_pipeline

if __name__ == "__main__":
    while True:
        query = input("\nAsk your question (or type 'exit'): ")

        if query.lower() == "exit":
            break

        answer = run_pipeline(query)
        print("\nAnswer:", answer)