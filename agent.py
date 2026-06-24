"""
LangGraph + LangChain MCP Agent
Mirrors the n8n W6 - Personalized Study Recommender workflow.

Graph:  START → study_advisor (ReAct) → END
Memory: LangGraph MemorySaver (buffer-window per session_id)
LLM:    Groq llama-3.3-70b-versatile  (free tier — get key at console.groq.com)
Tools:  5 MCP tools served by mcp_server.py via stdio transport

langchain-mcp-adapters >= 0.3.0 API:
  - Context manager removed → use MultiServerMCPClient directly
  - get_tools() is now async
"""
import asyncio
import os
import sys
from pathlib import Path
from typing import Optional

from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage, SystemMessage
from langchain_mcp_adapters.client import MultiServerMCPClient
from langgraph.prebuilt import create_react_agent
from langgraph.checkpoint.memory import MemorySaver

# ─── Shared checkpointer (lives for the process, keeps session history) ───────
_memory = MemorySaver()

# ─── System prompt (mirrors n8n agent systemMessage) ─────────────────────────
SYSTEM_PROMPT = """\
You are a personalized study advisor for engineering students at MITAOE CSE (AI & ML).

Given the student's weak subjects and marks, create a **detailed 7-day study plan**.

For each day include:
1. Topic and subtopics to cover
2. Learning objectives (2-3 bullet points)
3. Free resource links — use the available tools (NPTEL, YouTube, GeeksForGeeks, Papers with Code)
4. Estimated daily study time (in hours)
5. 3-5 practice questions or problems

Always call the resource tools (get_nptel_courses, get_youtube_resources, get_gfg_resources, \
get_papers_with_code, get_practice_problems) to fetch real links for each subject.

End the plan with a short motivational note for the student.
Format the output clearly with Day 1 … Day 7 sections using Markdown.\
"""


def _mcp_connections() -> dict:
    """Return the MultiServerMCPClient connections dict for mcp_server.py."""
    server_path = str(Path(__file__).parent / "mcp_server.py")
    return {
        "study_tools": {
            "transport": "stdio",
            "command": sys.executable,
            "args": [server_path],
        }
    }


async def _run_agent(
    user_message: str,
    session_id: str,
    api_key: Optional[str] = None,
) -> str:
    """Core async function: fetches MCP tools, runs the ReAct agent, returns text."""
    groq_key = api_key or os.getenv("GROQ_API_KEY")
    if not groq_key:
        raise ValueError("GROQ_API_KEY is not set. Get a free key at https://console.groq.com")

    llm = ChatGroq(model="llama-3.3-70b-versatile", api_key=groq_key, temperature=0.3)

    # langchain-mcp-adapters >=0.3.0: no context manager, get_tools() is async
    client = MultiServerMCPClient(_mcp_connections())
    tools = await client.get_tools()

    agent = create_react_agent(
        llm,
        tools,
        checkpointer=_memory,
        state_modifier=SystemMessage(content=SYSTEM_PROMPT),
    )

    result = await agent.ainvoke(
        {"messages": [HumanMessage(content=user_message)]},
        config={"configurable": {"thread_id": session_id}},
    )

    return result["messages"][-1].content


def build_prompt(student_name: str, weak_subjects: str, marks: dict) -> str:
    """Build the initial user prompt (mirrors Extract Student Data node)."""
    import json
    return (
        f"Create a personalized 7-day study plan for:\n"
        f"Student: {student_name}\n"
        f"Weak Subjects: {weak_subjects}\n"
        f"Marks Data: {json.dumps(marks)}\n\n"
        "Use the available tools to fetch specific resource links for each subject. "
        "Include daily time allocation and 3-5 practice problems per day."
    )


def _run_sync(coro) -> str:
    """Run an async coroutine from a sync context (Streamlit-safe)."""
    try:
        loop = asyncio.get_event_loop()
        if loop.is_running():
            import nest_asyncio
            nest_asyncio.apply()
            return loop.run_until_complete(coro)
        return loop.run_until_complete(coro)
    except RuntimeError:
        new_loop = asyncio.new_event_loop()
        asyncio.set_event_loop(new_loop)
        try:
            return new_loop.run_until_complete(coro)
        finally:
            new_loop.close()


def generate_study_plan(
    student_name: str,
    weak_subjects: str,
    marks: dict,
    session_id: str,
    api_key: Optional[str] = None,
) -> str:
    """Synchronous entry-point: generate the initial study plan."""
    prompt = build_prompt(student_name, weak_subjects, marks)
    return _run_sync(_run_agent(prompt, session_id, api_key))


def follow_up(
    message: str,
    session_id: str,
    api_key: Optional[str] = None,
) -> str:
    """Send a follow-up question in the same session (memory preserved)."""
    return _run_sync(_run_agent(message, session_id, api_key))
