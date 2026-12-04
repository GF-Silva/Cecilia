from cecilia.facades import AttachmentCreateFacade
from cecilia.models import Chat, Message
from typing import Any
from dataclasses import dataclass
import pytest

@dataclass
class AttachmentCreateFacadeFixture:
    create_facade: AttachmentCreateFacade
    user_id: int
    gen_chat: Chat
    gen_message: Message
    chat_service: Any
    chat_access_policy: Any
    message_service: Any
    message_access_policy: Any
    attachment_service: Any
    attachment_access_policy: Any

@pytest.fixture
def attachment_create_facade(mocker, chat, message):
    def _factory(
        user_id: int = 1,
        gen_chat: Chat | None = None,
        gen_message: Message | None = None
    ) -> AttachmentCreateFacadeFixture:
        gen_chat = gen_chat or chat(user_id=user_id)
        gen_message = gen_message or message(chat_id=gen_chat.id)
        mock_chat_service = mocker.MagicMock()
        mock_chat_access_policy = mocker.MagicMock()
        mock_message_service = mocker.MagicMock()
        mock_message_access_policy = mocker.MagicMock()
        mock_attachment_service = mocker.MagicMock()
        mock_attachment_access_policy = mocker.MagicMock()

        create_facade = AttachmentCreateFacade(
            attachment_access_policy=mock_attachment_access_policy,
            attachment_service=mock_attachment_service,
            chat_access_policy=mock_chat_access_policy,
            chat_service=mock_chat_service,
            message_access_policy=mock_message_access_policy,
            message_service=mock_message_service
        )
        return AttachmentCreateFacadeFixture(
            create_facade=create_facade,
            chat_service=mock_chat_service,
            chat_access_policy=mock_chat_access_policy,
            message_service=mock_message_service,
            message_access_policy=mock_message_access_policy,
            attachment_service=mock_attachment_service,
            attachment_access_policy=mock_attachment_access_policy,
            user_id=user_id,
            gen_chat=gen_chat,
            gen_message=gen_message
        )

    return _factory