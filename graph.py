from langgraph.graph import StateGraph, END
from state import AgentState
from nodes import (
    safety_check,
    normal_chat,
    human_approval
)

workflow = StateGraph(AgentState)

workflow.add_node("safety_check", safety_check)
workflow.add_node("normal_chat", normal_chat)
workflow.add_node("human_approval", human_approval)

workflow.set_entry_point("safety_check")


# First routing
def route_safety(state):
    if state["category"] == "sensitive":
        return "human"

    return "safe"


workflow.add_conditional_edges(
    "safety_check",
    route_safety,
    {
        "safe": "normal_chat",
        "human": "human_approval"
    }
)


# Second routing after approval
def route_approval(state):
    if state.get("approved"):
        return "approved"

    return "blocked"


workflow.add_conditional_edges(
    "human_approval",
    route_approval,
    {
        "approved": "normal_chat",
        "blocked": END
    }
)

workflow.add_edge("normal_chat", END)

app = workflow.compile()