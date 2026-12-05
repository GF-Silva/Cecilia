from cecilia.builders import OpenRouterReasoningBuilder, OpenRouterReasoningType
from cecilia.integrations import SummaryReasoning
import pytest

@pytest.mark.parametrize(
    'text, format, index, reasoning_id',
    [
        ("The user wants...", 'anthropic-claude-v1', 0, None),
        ("Im reasoning about...", 'unknown', 0, None),
        ("The life is...", "google-gemini-v1", 0, None)
    ]
)
def test_success(text: str, format: str, index: int, reasoning_id: str | None):
    builder = OpenRouterReasoningBuilder()
    
    result = builder(
        type=OpenRouterReasoningType.SUMMARY,
        format=format,
        reasoning_id=reasoning_id,
        index=index,
        text=text
    )

    assert isinstance(result, SummaryReasoning)
    assert result.type == 'reasoning.summary'
    assert result.format == format
    assert result.id == reasoning_id
    assert result.index == index
    assert result.summary == text