from langchain_ollama import ChatOllama

llm = ChatOllama(
    model="llama3.1:8b",
    temperature=0
)

prompt = """
You are an AI QA assistant.

RAG stands for Retrieval-Augmented Generation
in Artificial Intelligence.

Explain RAG in exactly two simple sentences.
Do not give any other meaning.
"""

response = llm.invoke(prompt)

print("AI RESPONSE:")
print(response.content)