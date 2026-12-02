import pytest
from cecilia.facades import AttachmentShowFacade
from cecilia.models import Message, Attachment, Chat
from typing import Any
from dataclasses import dataclass

@dataclass
class AttachmentShowFacadeFixture:
    user_id: int
    gen_chat: Chat
    gen_message: Message
    gen_attachment: Attachment
    show_facade: AttachmentShowFacade
    chat_service: Any
    chat_access_policy: Any
    message_service: Any
    message_access_policy: Any
    attachment_service: Any
    attachment_access_policy: Any

@pytest.fixture
def attachment_show_facade(mocker, chat, message, attachment):
    def _factory(
        user_id: int = 1,
        gen_chat: Chat | None = None,
        gen_message: Message | None = None,
        gen_attachment: Attachment | None = None
    ) -> AttachmentShowFacadeFixture:
        gen_chat=gen_chat or chat(user_id=user_id)
        gen_message=gen_message or message(chat_id=gen_chat.id)
        gen_attachment=gen_attachment or attachment(
            message_id=gen_message.id, 
            mime_type='audio/mpeg', 
            size=3_900_000,
            public_filename='file to test this',
            is_valid=True
        )
    
        mock_chat_service = mocker.MagicMock()
        mock_chat_access_policy = mocker.MagicMock()
        mock_message_service = mocker.MagicMock()
        mock_message_access_policy = mocker.MagicMock()
        mock_attachment_service = mocker.MagicMock()
        mock_attachment_access_policy = mocker.MagicMock()
    
        show_facade = AttachmentShowFacade(
            chat_service=mock_chat_service,
            chat_access_policy=mock_chat_access_policy,
            message_service=mock_message_service,
            message_access_policy=mock_message_access_policy,
            attachment_service=mock_attachment_service,
            attachment_access_policy=mock_attachment_access_policy
        )

        return AttachmentShowFacadeFixture(
            user_id=user_id,
            gen_chat=gen_chat,
            gen_message=gen_message,
            gen_attachment=gen_attachment,
            show_facade=show_facade,
            chat_service=mock_chat_service,
            chat_access_policy=mock_chat_access_policy,
            message_service=mock_message_service,
            message_access_policy=mock_message_access_policy,
            attachment_service=mock_attachment_service,
            attachment_access_policy=mock_attachment_access_policy
        )

    return _factory