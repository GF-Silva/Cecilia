from cecilia.builders import OpenRouterReasoningBuilder, OpenRouterReasoningTypeError
import pytest

def test_raises_reasoning_type_error():
    builder = OpenRouterReasoningBuilder()

    with pytest.raises(OpenRouterReasoningTypeError):
        builder(
            type='UNKNOW_TYPE_OF_REASONING', # type: ignore
            format='unknown'
        )
