memory_buffer = []

def memory_agent(state):
    memory_buffer.append(state["input"])
    memory_buffer.append(state["output"])

    return {
        "memory": memory_buffer[-6:]
    }
