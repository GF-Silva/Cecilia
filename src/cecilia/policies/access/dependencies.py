from .attachments import AttachmentsAccessPolicy
from .chats import ChatAccessPolicy
from .messages import MessageAccessPolicy
from fastapi import Depends
from typing import Annotated

def get_attachment_access_policy():
    return AttachmentsAccessPolicy()

def get_chat_access_policy():
    return ChatAccessPolicy()

def get_message_access_policy():
    return MessageAccessPolicy()

AttachmentAccessPolicyDep = Annotated[AttachmentsAccessPolicy, Depends(get_attachment_access_policy)]
MessageAccessPolicyDep = Annotated[MessageAccessPolicy, Depends(get_message_access_policy)]
ChatAccessPolicyDep = Annotated[ChatAccessPolicy, Depends(get_chat_access_policy)]