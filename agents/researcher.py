from langchain_ollama import ChatOllama

llm = ChatOllama(model="llama3")

def researcher(state):
    user_input = state["input"]

    response = llm.invoke(
        f"Explain clearly and concisely: {user_input}"
    )

    return {
        "input": user_input,
        "output": response.content
    }
