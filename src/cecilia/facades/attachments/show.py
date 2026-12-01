from cecilia.policies import AttachmentsAccessPolicy, MessageAccessPolicy, ChatAccessPolicy
from cecilia.services import AttachmentService, ChatService, MessageService
import uuid

class AttachmentShowFacade:
    def __init__(
        self,
        attachment_access_policy: AttachmentsAccessPolicy,
        message_access_policy: MessageAccessPolicy,
        chat_access_policy: ChatAccessPolicy,
        attachment_service: AttachmentService,
        chat_service: ChatService,
        message_service: MessageService
    ):
        self.attachment_service = attachment_service
        self.chat_access_policy = chat_access_policy
        self.message_access_policy = message_access_policy
        self.attachment_access_policy = attachment_access_policy
        self.chat_service = chat_service
        self.message_service = message_service

    def __call__(
        self,
        user_id: int,
        chat_id: uuid.UUID,
        message_id: int,
        attachment_id: int
    ):
        db_chat = self.chat_service.show(id=chat_id) # TODO: Pass the user id
        self.chat_access_policy.can_access(requester_user_id=user_id, chat_user_id=db_chat.user_id)

        db_message = self.message_service.show(id=message_id, chat_id=db_chat.id)
        self.message_access_policy.can_access( # TODO: requester -> requested variable names
            requester_user_id=user_id,
            requester_chat_id=chat_id,
            message_user_id=db_chat.user_id,
            message_chat_id=db_message.chat_id
        )

        db_attachment = self.attachment_service.show(id=attachment_id, message_id=message_id)
        self.attachment_access_policy.can_access(requester_user_id=user_id, attachment_user_id=db_chat.user_id)

        return db_attachment
