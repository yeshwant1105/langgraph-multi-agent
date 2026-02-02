from langchain_ollama import ChatOllama

llm = ChatOllama(model="llama3")

def coder(state):
    user_input = state["input"]

    response = llm.invoke(
        f"Write clean, well-commented code for: {user_input}"
    )

    return {
        "input": user_input,
        "output": response.content
    }
