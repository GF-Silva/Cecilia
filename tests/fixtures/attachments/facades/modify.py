import pytest
from dataclasses import dataclass
from cecilia.facades import AttachmentModifyFacade
from cecilia.policies import AttachmentsAccessPolicy, ChatAccessPolicy, MessageAccessPolicy
from cecilia.services import ChatService, MessageService, AttachmentService
from cecilia.models import Chat, Message, Attachment

@dataclass 
class AttachmentModifyFacadeFixture:
    modify_facade: AttachmentModifyFacade
    chat_access_policy: ChatAccessPolicy
    chat_service: ChatService
    message_access_policy: MessageAccessPolicy
    message_service: MessageService
    attachment_access_policy: AttachmentsAccessPolicy
    attachment_service: AttachmentService
    gen_chat: Chat
    gen_message: Message
    gen_attachment: Attachment
    user_id: int

@pytest.fixture
def attachment_modify_facade(mocker, chat, message, attachment):
    def _factory(
        user_id: int = 1,
        gen_chat: Chat | None = None,
        gen_message: Message | None = None,
        gen_attachment: Attachment | None = None

    ) -> AttachmentModifyFacadeFixture:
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

        modify_facade = AttachmentModifyFacade(
            chat_service=mock_chat_service,
            chat_access_policy=mock_chat_access_policy,
            message_service=mock_message_service,
            message_access_policy=mock_message_access_policy,
            attachment_service=mock_attachment_service,
            attachment_access_policy=mock_attachment_access_policy
        )

        return AttachmentModifyFacadeFixture(
            chat_service=mock_chat_service,
            chat_access_policy=mock_chat_access_policy,
            message_service=mock_message_service,
            message_access_policy=mock_message_access_policy,
            attachment_service=mock_attachment_service,
            attachment_access_policy=mock_attachment_access_policy,
            modify_facade=modify_facade,
            gen_chat=gen_chat,
            gen_message=gen_message,
            gen_attachment=gen_attachment,
            user_id=user_id
        )

    return _factory