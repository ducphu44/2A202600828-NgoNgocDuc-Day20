"""Search client abstraction for ResearcherAgent."""

from multi_agent_research_lab.core.schemas import SourceDocument


class SearchClient:
    """Provider-agnostic search client skeleton."""

    def search(self, query: str, max_results: int = 5) -> list[SourceDocument]:
        import httpx

        from multi_agent_research_lab.core.config import get_settings
        
        settings = get_settings()
        api_key = settings.tavily_api_key
        
        if not api_key:
            return [
                SourceDocument(
                    title="Mock Source 1",
                    url="https://mock1.com",
                    snippet=f"Information related to {query}. AI Agents can perceive their environment and take actions."
                ),
                SourceDocument(
                    title="Mock Source 2",
                    url="https://mock2.com",
                    snippet="Multi-Agent Systems involve multiple agents interacting to solve problems."
                )
            ]
            
        try:
            response = httpx.post(
                "https://api.tavily.com/search",
                json={
                    "api_key": api_key,
                    "query": query,
                    "search_depth": "basic",
                    "max_results": max_results
                },
                timeout=10.0
            )
            response.raise_for_status()
            data = response.json()
            
            results = []
            for item in data.get("results", []):
                results.append(
                    SourceDocument(
                        title=item.get("title", "Untitled"),
                        url=item.get("url", ""),
                        snippet=item.get("content", "")
                    )
                )
            return results
        except Exception as e:
            print(f"[SearchClient] Lỗi khi gọi Tavily: {e}")
            return []
