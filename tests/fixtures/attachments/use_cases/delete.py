from cecilia.models import Attachment, Chat, Message
from cecilia.use_cases import AttachmentDeleteUseCase, AttachmentShowPayload
import pytest
from dataclasses import dataclass
from typing import Any

@dataclass
class AttachmentDeleteUseCaseFixture:
    gen_attachment: Attachment
    gen_chat: Chat
    gen_message: Message
    attachment_modify_facade: Any
    r2_integration: Any
    attachment_service: Any
    delete_use_case: AttachmentDeleteUseCase
    payload: AttachmentShowPayload

@pytest.fixture
def attachment_delete_use_case(mocker, attachment, chat, message):
    def _factory(
        gen_attachment: Attachment | None = None,
        gen_chat: Chat | None = None,
        gen_message: Message | None = None
    ) -> AttachmentDeleteUseCaseFixture:
        # Generarions
        gen_chat = gen_chat or chat()
        gen_message = gen_message or message(chat_id=gen_chat.id, is_user=True)
        assert gen_message.id
        gen_attachment = gen_attachment or attachment(message_id=gen_message.id)
        assert gen_attachment.id

        mock_attachment_modify_facade = mocker.MagicMock()
        mock_r2_integration = mocker.AsyncMock()
        mock_attachment_service = mocker.MagicMock()
    
        # Instancing
        delete_use_case = AttachmentDeleteUseCase(
            attachment_modify_facade=mock_attachment_modify_facade,
            r2_integration=mock_r2_integration,
            attachments_service=mock_attachment_service
        )

        payload = AttachmentShowPayload(
            user_id=gen_chat.user_id,
            chat_id=gen_chat.id,
            message_id=gen_message.id,
            attachment_id=gen_attachment.id
        )

        return AttachmentDeleteUseCaseFixture(
            gen_attachment=gen_attachment,
            gen_chat=gen_chat,
            gen_message=gen_message,
            attachment_modify_facade=mock_attachment_modify_facade,
            r2_integration=mock_r2_integration,
            attachment_service=mock_attachment_service,
            delete_use_case=delete_use_case,
            payload=payload
        )

    return _factory