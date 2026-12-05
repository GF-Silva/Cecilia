import pytest
from typing import Any
from dataclasses import dataclass

from cecilia.models import Attachment, Chat, Message, AttachmentPublic
from cecilia.use_cases import AttachmentShowPayload, AttachmentShowUseCase

@dataclass
class AttachmentShowUseCaseFixture:
    gen_chat: Chat
    gen_message: Message
    gen_attachment: Attachment
    gen_attachment_public: AttachmentPublic
    attachment_show_facade: Any
    show_use_case: AttachmentShowUseCase
    payload: AttachmentShowPayload

@pytest.fixture
def attachment_show_use_case(attachment, chat, message, mocker):
    def _factory(
        gen_chat: Chat | None = None,
        gen_message: Message | None = None,
        gen_attachment: Attachment | None = None
    ):
        # Generarions
        gen_chat = gen_chat or chat()
        gen_message = gen_message or message(chat_id=gen_chat.id, is_user=True)
        assert gen_message.id
        gen_attachment = gen_attachment or attachment()
        assert gen_attachment.id
        gen_attachment_public = AttachmentPublic.model_validate(gen_attachment.model_dump())
        mock_attachment_show_facade = mocker.MagicMock()
    
        # Instancing
        show_use_case = AttachmentShowUseCase(attachment_show_facade=mock_attachment_show_facade)
    
        # Testing
        payload = AttachmentShowPayload(
            user_id=gen_chat.user_id,
            chat_id=gen_chat.id,
            message_id=gen_message.id,
            attachment_id=gen_attachment.id
        )

        return AttachmentShowUseCaseFixture(
            payload=payload,
            show_use_case=show_use_case,
            gen_attachment_public=gen_attachment_public,
            attachment_show_facade=mock_attachment_show_facade,
            gen_attachment=gen_attachment,
            gen_chat=gen_chat,
            gen_message=gen_message
        )

    return _factory