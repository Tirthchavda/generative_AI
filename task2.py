import os
import re
from typing import TypedDict
from langchain_openai import ChatOpenAI
from langgraph.graph import StateGraph, START, END
from dotenv import load_dotenv
import os

load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

llm = ChatOpenAI(model="gpt-4o-mini", temperature=0.3)

class BlogState(TypedDict):
    topic: str
    plan: str
    draft: str
    feedback: str
    revisions: int
    exported_file: str

# Agent 1: Planner
def planner(state: BlogState) -> dict:
    print(" [Planner] Blog ka outline bana raha hai...")
    prompt = (
        f"Create a clear, structured blog post outline for the topic: '{state['topic']}'. "
        "Include a catchy title, key headings, and bullet points for what to cover."
    )
    response = llm.invoke(prompt)
    return {"plan": response.content}


# Agent 2: Writer
def writer(state: BlogState) -> dict:
    rev = state.get("revisions", 0)
    print(f" [Writer] Blog likh raha hai (Draft #{rev + 1})...")
    
    prompt = (
        f"Write an engaging, well-formatted blog post in Markdown on the topic: '{state['topic']}'.\n\n"
        f"Follow this outline:\n{state['plan']}\n\n"
        f"Reviewer feedback to address (if any):\n{state.get('feedback', 'None')}"
    )
    response = llm.invoke(prompt)
    return {
        "draft": response.content,
        "revisions": rev + 1
    }


# Agent 3: Reviewer
def reviewer(state: BlogState) -> dict:
    print("[Reviewer] Draft check kar raha hai...")
    prompt = (
        "Review the following blog post draft for clarity, flow, and completeness. "
        "If it is ready to publish, reply with the exact word 'APPROVED' at the start. "
        "Otherwise, give 2-3 short, actionable fixes needed:\n\n"
        f"{state['draft']}"
    )
    response = llm.invoke(prompt)
    return {"feedback": response.content}


# Agent 4: Exporter (Push / Save Blog)
def exporter(state: BlogState) -> dict:
    print(" [Exporter] Final blog ko export kar raha hai...")
    
    safe_name = re.sub(r'[^a-zA-Z0-9]+', '_', state['topic'].lower()).strip('_')
    filename = f"{safe_name}_blog.md"
    
    with open(filename, "w", encoding="utf-8") as f:
        f.write(state["draft"])
        
    print(f"Blog successfully export ho gaya: {filename}")
    return {"exported_file": filename}



def route_after_review(state: BlogState) -> str:
    if "APPROVED" in state.get("feedback", "").upper() or state.get("revisions", 0) >= 3:
        return "export"
    return "revise"

graph = StateGraph(BlogState)

# Nodes add karein
graph.add_node("planner", planner)
graph.add_node("writer", writer)
graph.add_node("reviewer", reviewer)
graph.add_node("exporter", exporter)

graph.add_edge(START, "planner")
graph.add_edge("planner", "writer")
graph.add_edge("writer", "reviewer")

graph.add_conditional_edges(
    "reviewer",
    route_after_review,
    {
        "revise": "writer",
        "export": "exporter"
    }
)

graph.add_edge("exporter", END)

app = graph.compile()

if __name__ == "__main__":
    initial_state = {
        "topic": "Future of AI Agents in India",
        "revisions": 0
    }
    
    result = app.invoke(initial_state)
    
    print("\n" + "="*40)
    print("FINAL RESULT SUMMARY")
    print("="*40)
    print(f"Topic: {result['topic']}")
    print(f"Total Revisions: {result['revisions']}")
    print(f"Final Feedback: {result['feedback']}")
    print(f"Saved File: {result['exported_file']}")