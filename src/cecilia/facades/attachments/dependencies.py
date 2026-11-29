from .modify import AttachmentModifyFacade
from .create import AttachmentCreateFacade
from .show import AttachmentShowFacade
from cecilia.services import ChatServiceDep, MessageServiceDep, AttachmentServiceDep
from cecilia.policies import AttachmentAccessPolicyDep, MessageAccessPolicyDep, ChatAccessPolicyDep
from fastapi import Depends
from typing import Annotated

def get_modify_facade(
    attachment_access_policy: AttachmentAccessPolicyDep, 
    message_access_policy: MessageAccessPolicyDep, 
    chat_access_policy: ChatAccessPolicyDep, 
    attachment_service: AttachmentServiceDep, 
    chat_service: ChatServiceDep, 
    message_service: MessageServiceDep
):
    return AttachmentModifyFacade(
        attachment_access_policy=attachment_access_policy,
        message_access_policy=message_access_policy,
        chat_access_policy=chat_access_policy,
        attachment_service=attachment_service,
        chat_service=chat_service,
        message_service=message_service
    )

def get_show_facade(
    attachment_access_policy: AttachmentAccessPolicyDep, 
    message_access_policy: MessageAccessPolicyDep, 
    chat_access_policy: ChatAccessPolicyDep, 
    attachment_service: AttachmentServiceDep, 
    chat_service: ChatServiceDep, 
    message_service: MessageServiceDep
):
    return AttachmentShowFacade(
        attachment_access_policy=attachment_access_policy,
        message_access_policy=message_access_policy,
        chat_access_policy=chat_access_policy,
        attachment_service=attachment_service,
        chat_service=chat_service,
        message_service=message_service
    )

def get_create_facade(
    attachment_access_policy: AttachmentAccessPolicyDep, 
    message_access_policy: MessageAccessPolicyDep, 
    chat_access_policy: ChatAccessPolicyDep, 
    attachment_service: AttachmentServiceDep, 
    chat_service: ChatServiceDep, 
    message_service: MessageServiceDep
):
    return AttachmentCreateFacade(
        attachment_access_policy=attachment_access_policy,
        message_access_policy=message_access_policy,
        chat_access_policy=chat_access_policy,
        attachment_service=attachment_service,
        chat_service=chat_service,
        message_service=message_service
    )

AttachmentModifyFacadeDep = Annotated[AttachmentModifyFacade, Depends(get_modify_facade)]
AttachmentCreateFacadeDep = Annotated[AttachmentCreateFacade, Depends(get_create_facade)]
AttachmentShowFacadeDep = Annotated[AttachmentShowFacade, Depends(get_show_facade)]