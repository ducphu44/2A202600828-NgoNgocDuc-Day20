"""Benchmark skeleton for single-agent vs multi-agent."""

from collections.abc import Callable
from time import perf_counter

from multi_agent_research_lab.core.schemas import BenchmarkMetrics
from multi_agent_research_lab.core.state import ResearchState

Runner = Callable[[str], ResearchState]


def run_benchmark(run_name: str, query: str, runner: Runner) -> tuple[ResearchState, BenchmarkMetrics]:
    """Measure latency, quality, and cost."""

    started = perf_counter()
    state = runner(query)
    latency = perf_counter() - started

    # Đánh giá chất lượng cơ bản
    quality = 8.0 if state.final_answer and len(state.final_answer) > 50 else 0.0
    coverage = 1.0 if state.sources else 0.0
    failure = 1.0 if not state.final_answer else 0.0

    metrics = BenchmarkMetrics(
        run_name=run_name, 
        latency_seconds=latency,
        estimated_cost_usd=0.0, # Placeholder cho token cost
        quality_score=quality,
        citation_coverage=coverage,
        failure_rate=failure,
        notes="OpenAI evaluation"
    )
    return state, metrics
