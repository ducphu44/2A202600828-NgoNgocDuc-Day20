"""LLM client abstraction.

Production note: agents should depend on this interface instead of importing an SDK directly.
"""

from dataclasses import dataclass

from openai import OpenAI

from multi_agent_research_lab.core.config import get_settings


@dataclass(frozen=True)
class LLMResponse:
    content: str
    input_tokens: int | None = None
    output_tokens: int | None = None
    cost_usd: float | None = None


class LLMClient:
    """Provider-agnostic LLM client skeleton."""
    
    def __init__(self) -> None:
        self.settings = get_settings()
        raw_client = OpenAI(
            api_key=self.settings.openai_api_key or "local-key",
            base_url=self.settings.openai_base_url
        )
        try:
            from langsmith import wrappers
            self.client = wrappers.wrap_openai(raw_client)
        except ImportError:
            self.client = raw_client

    def complete(self, system_prompt: str, user_prompt: str) -> LLMResponse:
        """Return a model completion."""
        response = self.client.chat.completions.create(
            model=self.settings.openai_model,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ],
            temperature=0.0
        )
        msg = response.choices[0].message.content or ""
        usage = response.usage
        return LLMResponse(
            content=msg,
            input_tokens=usage.prompt_tokens if usage else None,
            output_tokens=usage.completion_tokens if usage else None,
            cost_usd=None
        )
