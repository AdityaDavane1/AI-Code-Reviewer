from langgraph.graph import StateGraph, END
from state import CodeReviewState
from nodes import read_and_analyze_node, fix_bugs_node, final_review_node


def should_fix_or_review(state: CodeReviewState):
    if "no bugs" in state["bugs"].lower() or state["iterations"] >= 3:
        return "final_review"
    else:
        return "fix_bugs"


graph = StateGraph(CodeReviewState)


graph.add_node("analyze", read_and_analyze_node)
graph.add_node("fix_bugs", fix_bugs_node)
graph.add_node("final_review", final_review_node)


graph.set_entry_point("analyze")


graph.add_conditional_edges(
    "analyze",              
    should_fix_or_review,  
    {
        "fix_bugs": "fix_bugs",       
        "final_review": "final_review" 
    }
)

# Normal edges
graph.add_edge("fix_bugs", "analyze")  
graph.add_edge("final_review", END)    

# Compile
review_app = graph.compile()