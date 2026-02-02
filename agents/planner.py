def planner(state):
    user_input = state["input"].lower()

    if "code" in user_input or "program" in user_input:
        next_agent = "coder"
    else:
        next_agent = "researcher"

    return {
        "input": state["input"],
        "next": next_agent
    }
