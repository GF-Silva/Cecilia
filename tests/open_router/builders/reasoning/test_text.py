from cecilia.builders import OpenRouterReasoningBuilder, OpenRouterReasoningType
from cecilia.integrations import TextReasoning
import pytest

@pytest.mark.parametrize(
    'text, format, index, signature, reasoning_id',
    [
        ("The user wants...", 'anthropic-claude-v1', 0, 'GIANT_FUCKING_THING', None),
        ("Im reasoning about...", 'unknown', 0, None, None),
        ("The life is...", "google-gemini-v1", 0, None, None)
    ]
)
def test_success(text: str, format: str, index: int, signature: str | None, reasoning_id: str | None):
    builder = OpenRouterReasoningBuilder()
    
    result = builder(
        type=OpenRouterReasoningType.TEXT,
        format=format,
        reasoning_id=reasoning_id,
        index=index,
        text=text,
        signature=signature
    )

    assert isinstance(result, TextReasoning)
    assert result.type == 'reasoning.text'
    assert result.format == format
    assert result.id == reasoning_id
    assert result.index == index
    assert result.text == text
    assert result.signature == signature