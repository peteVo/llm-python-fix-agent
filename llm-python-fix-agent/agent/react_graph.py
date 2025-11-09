from langgraph.graph import StateGraph
from fix_agent import fix_code
from sandbox import run_in_sandbox

def build_graph():
    graph = StateGraph()
    graph.add_node("FixCode", fix_code)
    graph.add_node("RunCode", run_in_sandbox)
    graph.set_entry_point("FixCode")
    graph.add_edge("FixCode", "RunCode")
    return graph
