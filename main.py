from dotenv import load_dotenv
load_dotenv()

from langgraph.graph import StateGraph
from agents.planner import planner
from agents.researcher import researcher
from agents.coder import coder
from agents.memory import memory_agent

class AgentState(dict):
    pass

graph = StateGraph(AgentState)

graph.add_node("planner", planner)
graph.add_node("researcher", researcher)
graph.add_node("coder", coder)
graph.add_node("memory", memory_agent)

graph.set_entry_point("planner")

graph.add_conditional_edges(
    "planner",
    lambda state: state["next"],
    {
        "researcher": "researcher",
        "coder": "coder"
    }
)

graph.add_edge("researcher", "memory")
graph.add_edge("coder", "memory")

graph.set_finish_point("memory")

app = graph.compile()

if __name__ == "__main__":
    print("🚀 Running LangGraph Multi-Agent System")

    result = app.invoke(
        {"input": "Explain LangGraph in simple words"}
    )

    print("✅ FINAL RESULT:")
    print(result)
