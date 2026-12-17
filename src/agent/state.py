"""Shared state that flows through the LangGraph agent."""
from typing import Annotated, Any
from typing_extensions import TypedDict
from langgraph.graph.message import add_messages


class AgentState(TypedDict):
    question: str

    route: str                  

    schema_context: str         
    sql_query: str              
    sql_result: dict         
    sql_attempts: int         
    sql_error: str              

    retrieved_chunks: list[dict]  

    final_answer: str
    sources_used: list[str]     

    messages: Annotated[list, add_messages]
