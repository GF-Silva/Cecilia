from .types import OpenRouterReasoningType
from cecilia.integrations.openrouter import TextReasoning

class OpenRouterReasoningBuilder:
    def __call__(
        self,
        type: OpenRouterReasoningType,
        format: str,
        reasoning_id: str | None = None,
        index: int | None = None,
        text: str | None = None,
        signature: str | None = None,
        encrypted_data: str | None = None
    ):
        reasoning_data = {
            "format": format,
            "id": reasoning_id,
            "index": index
        }
        
        if type == OpenRouterReasoningType.TEXT:
            return TextReasoning.model_validate({
                **reasoning_data,
                "text": text,
                "signature": signature
            })