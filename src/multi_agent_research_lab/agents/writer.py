"""Writer agent skeleton."""

from multi_agent_research_lab.agents.base import BaseAgent
from multi_agent_research_lab.core.state import ResearchState


class WriterAgent(BaseAgent):
    """Produces final answer from research and analysis notes."""

    name = "writer"

    def run(self, state: ResearchState) -> ResearchState:
        from multi_agent_research_lab.services.llm_client import LLMClient
        
        llm = LLMClient()
        prompt = f"Write a comprehensive response for the query '{state.request.query}'.\nResearch:\n{state.research_notes}\nAnalysis:\n{state.analysis_notes}"
        response = llm.complete(system_prompt="You are a professional writer.", user_prompt=prompt)
        
        state.final_answer = response.content
        return state
