from .types import OpenRouterReasoningType
from .errors import OpenRouterReasoningTypeError
from cecilia.integrations.openrouter import TextReasoning, SummaryReasoning, EncryptedReasoning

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

        elif type == OpenRouterReasoningType.SUMMARY:
            return SummaryReasoning.model_validate({
                **reasoning_data,
                "summary": text or ''
            })

        elif type == OpenRouterReasoningType.ENCRYPTED_DATA:
            return EncryptedReasoning.model_validate({
                **reasoning_data,
                "data": encrypted_data
            })

        raise OpenRouterReasoningTypeError()