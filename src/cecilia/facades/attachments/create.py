from cecilia.policies import AttachmentsAccessPolicy, MessageAccessPolicy, ChatAccessPolicy
from cecilia.services import AttachmentService, ChatService, MessageService
from cecilia.models import Message, Chat
import uuid
from dataclasses import dataclass

@dataclass
class AttachmentCreateFacadeResponse:
    message: Message
    chat: Chat

class AttachmentCreateFacade:
    def __init__(
        self,
        attachment_access_policy: AttachmentsAccessPolicy,
        message_access_policy: MessageAccessPolicy,
        chat_access_policy: ChatAccessPolicy,
        attachment_service: AttachmentService, # TODO: Remove this unecessary shit
        chat_service: ChatService,
        message_service: MessageService
    ):
        self.chat_access_policy = chat_access_policy
        self.message_access_policy = message_access_policy
        self.attachment_access_policy = attachment_access_policy
        self.chat_service = chat_service
        self.message_service = message_service
        self.attachment_service = attachment_service # TODO: Remove this unecessary shit

    def __call__(
        self,
        user_id: int,
        chat_id: uuid.UUID,
        message_id: int,
        is_user: bool = True # TODO: Removes default value
    ) -> AttachmentCreateFacadeResponse:
        # This is just a placeholder class, so the tests works while it is not finished
        db_chat = self.chat_service.show(id=chat_id)
        self.chat_access_policy.can_modify(
            requester_user_id=db_chat.user_id,
            chat_user_id=db_chat.user_id
        )

        db_message = self.message_service.show(id=message_id, chat_id=chat_id)
        self.message_access_policy.can_modify(
            message_chat_id=db_message.chat_id,
            message_is_user=db_message.is_user,
            message_user_id=db_chat.user_id,
            requester_chat_id=chat_id,
            requester_is_user=is_user,
            requester_user_id=user_id
        )

        self.attachment_access_policy.can_create(
            message_is_user=db_message.is_user,
            message_user_id=db_chat.user_id,
            requester_is_user=is_user,
            requester_user_id=user_id
        )

        return AttachmentCreateFacadeResponse(
            message=db_message,
            chat=db_chat
        )
