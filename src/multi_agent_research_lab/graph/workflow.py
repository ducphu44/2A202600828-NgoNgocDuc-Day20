"""LangGraph workflow skeleton."""

from typing import Any

from multi_agent_research_lab.core.state import ResearchState


class MultiAgentWorkflow:
    """Builds and runs the multi-agent graph.

    Keep orchestration here; keep agent internals in `agents/`.
    """

    def build(self) -> Any:
        from langgraph.graph import END, StateGraph

        from multi_agent_research_lab.agents.analyst import AnalystAgent
        from multi_agent_research_lab.agents.researcher import ResearcherAgent
        from multi_agent_research_lab.agents.supervisor import SupervisorAgent
        from multi_agent_research_lab.agents.writer import WriterAgent

        workflow = StateGraph(ResearchState)
        
        sup = SupervisorAgent()
        res = ResearcherAgent()
        ana = AnalystAgent()
        wrt = WriterAgent()
        
        def wrap(agent: Any) -> Any:
            def wrapper(state: Any) -> Any:
                from multi_agent_research_lab.observability.tracing import trace_span
                with trace_span(f"Agent: {agent.name}"):
                    if isinstance(state, dict):
                        state = ResearchState(**state)
                    new_state = agent.run(state)
                    return new_state.model_dump()
            return wrapper

        workflow.add_node("supervisor", wrap(sup))
        workflow.add_node("researcher", wrap(res))
        workflow.add_node("analyst", wrap(ana))
        workflow.add_node("writer", wrap(wrt))

        workflow.set_entry_point("supervisor")

        def route_next(state: Any) -> str:
            if isinstance(state, dict):
                route_history = state.get("route_history", [])
            else:
                route_history = state.route_history
            return route_history[-1] if route_history else "done"

        workflow.add_conditional_edges(
            "supervisor",
            route_next,
            {"researcher": "researcher", "analyst": "analyst", "writer": "writer", "done": END}
        )

        workflow.add_edge("researcher", "supervisor")
        workflow.add_edge("analyst", "supervisor")
        workflow.add_edge("writer", "supervisor")

        return workflow.compile()

    def run(self, state: ResearchState) -> ResearchState:
        app = self.build()
        final_state = app.invoke(state.model_dump())
        return ResearchState(**final_state)
