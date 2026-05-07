from state import CodeReviewState

from dotenv import load_dotenv
import os

load_dotenv()

from langchain_groq import ChatGroq
llm = ChatGroq(
    api_key=os.getenv("GROQ_API_KEY"),
    model="llama-3.3-70b-versatile"
)

# Node 1 - Code padh aur bugs dhundho
def read_and_analyze_node(state: CodeReviewState):
    print("🔍 Analyzing code...")
    result = llm.invoke(f"""Analyze this code and list bugs ONLY in this format:
Bug 1: <one line>
Bug 2: <one line>
Code:
{state['code']}""")
    state["bugs"] = result.content
    state["iterations"] = state.get("iterations", 0) + 1
    return state

# Node 2 - Bugs fix karo
def fix_bugs_node(state: CodeReviewState):
    print("Fixing bugs...")
    result = llm.invoke(f"""Fix these bugs and return ONLY the corrected code, no explanation:
{state['bugs']}""")
    state["fix"] = result.content
    return state


def final_review_node(state: CodeReviewState):
    print("Writing final review...")
    result = llm.invoke(f"""Write a short 3-4 line summary of what was wrong and what was fixed:
Bugs: {state['bugs']}
Fix: {state['fix']}""")
    state["review"] = result.content
    return state