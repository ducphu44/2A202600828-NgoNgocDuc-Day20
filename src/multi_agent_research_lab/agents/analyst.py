"""Analyst agent skeleton."""

from multi_agent_research_lab.agents.base import BaseAgent
from multi_agent_research_lab.core.state import ResearchState


class AnalystAgent(BaseAgent):
    """Turns research notes into structured insights."""

    name = "analyst"

    def run(self, state: ResearchState) -> ResearchState:
        from multi_agent_research_lab.services.llm_client import LLMClient
        
        llm = LLMClient()
        prompt = f"Analyze these research notes and identify key claims and insights:\n\n{state.research_notes}"
        response = llm.complete(system_prompt="You are an expert analyst.", user_prompt=prompt)
        
        state.analysis_notes = response.content
        return state
