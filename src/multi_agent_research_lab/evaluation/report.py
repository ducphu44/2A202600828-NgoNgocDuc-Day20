"""Benchmark report rendering."""

from multi_agent_research_lab.core.schemas import BenchmarkMetrics


def render_markdown_report(metrics: list[BenchmarkMetrics]) -> str:
    lines = [
        "# Benchmark Report: Single-Agent vs Multi-Agent", 
        "", 
        "Báo cáo đo lường hiệu năng hệ thống sử dụng OpenAI (gpt-4o-mini).",
        "",
        "| Run | Latency (s) | Cost (USD) | Quality | Citation Cov. | Failure Rate | Notes |", 
        "|---|---:|---:|---:|---:|---:|---|"
    ]
    for item in metrics:
        cost = "" if item.estimated_cost_usd is None else f"{item.estimated_cost_usd:.4f}"
        quality = "" if item.quality_score is None else f"{item.quality_score:.1f}"
        cov = "" if item.citation_coverage is None else f"{item.citation_coverage:.2f}"
        fail = "" if item.failure_rate is None else f"{item.failure_rate:.2f}"
        lines.append(f"| {item.run_name} | {item.latency_seconds:.2f} | {cost} | {quality} | {cov} | {fail} | {item.notes} |")
    return "\n".join(lines) + "\n"
