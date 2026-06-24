"""Researcher agent skeleton."""

from multi_agent_research_lab.agents.base import BaseAgent
from multi_agent_research_lab.core.state import ResearchState


class ResearcherAgent(BaseAgent):
    """Collects sources and creates concise research notes."""

    name = "researcher"

    def run(self, state: ResearchState) -> ResearchState:
        from multi_agent_research_lab.services.llm_client import LLMClient
        from multi_agent_research_lab.services.search_client import SearchClient
        
        search_client = SearchClient()
        sources = search_client.search(state.request.query)
        state.sources.extend(sources)
        
        llm = LLMClient()
        source_texts = "\n".join([f"Source: {s.title}\nSnippet: {s.snippet}" for s in state.sources])
        prompt = f"Extract key information from these sources for the query '{state.request.query}':\n\n{source_texts}"
        response = llm.complete(system_prompt="You are a meticulous researcher.", user_prompt=prompt)
        
        state.research_notes = response.content
        return state
