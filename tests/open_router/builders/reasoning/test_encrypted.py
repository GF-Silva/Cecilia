from cecilia.builders import OpenRouterReasoningBuilder, OpenRouterReasoningType
from cecilia.integrations import EncryptedReasoning
import pytest

@pytest.mark.parametrize(
    'format, index, reasoning_id, encrypted_data',
    [
        ('anthropic-claude-v1', 0, None, 'A_GIANT_FUCKING_THING'),
        ('unknown', 0, None, 'Im_not_writing_this_shit'),
        ("google-gemini-v1", 0, None, 'THIS_DATA_IS_GIANT')
    ]
)
def test_success(format: str, index: int, reasoning_id: str | None, encrypted_data: str):
    builder = OpenRouterReasoningBuilder()
    
    result = builder(
        type=OpenRouterReasoningType.ENCRYPTED_DATA,
        format=format,
        reasoning_id=reasoning_id,
        index=index,
        encrypted_data=encrypted_data
    )

    assert isinstance(result, EncryptedReasoning)
    assert result.type == 'reasoning.encrypted'
    assert result.format == format
    assert result.id == reasoning_id
    assert result.index == index
    assert result.data == encrypted_data