from cecilia.models import Attachment
from cecilia.core.exceptions import NotFoundError
import pytest

def test_success(attachment_show_facade):
    show_facade = attachment_show_facade()
    show_facade.chat_service.show.return_value = show_facade.gen_chat
    show_facade.message_service.show.return_value = show_facade.gen_message
    show_facade.attachment_service.show.return_value = show_facade.gen_attachment

    result = show_facade.show_facade(
        user_id=show_facade.gen_chat.user_id,
        chat_id=show_facade.gen_chat.id,
        message_id=show_facade.gen_message.id,
        attachment_id=show_facade.gen_attachment.id
    )
    assert isinstance(result, Attachment)

    show_facade.chat_service.show.assert_called_once_with(id=show_facade.gen_chat.id) # TODO: Pass the user_id
    show_facade.chat_access_policy.can_access.assert_called_once_with( # TODO: requester -> requested
        requester_user_id=show_facade.gen_chat.user_id,
        chat_user_id=show_facade.gen_chat.user_id
    )

    show_facade.message_service.show.assert_called_once_with(id=show_facade.gen_message.id, chat_id=show_facade.gen_chat.id)
    show_facade.message_access_policy.can_access.assert_called_once_with( # TODO: requester -> requested
        requester_user_id=show_facade.gen_chat.user_id,
        requester_chat_id=show_facade.gen_chat.id, 
        message_user_id=show_facade.gen_chat.user_id,
        message_chat_id=show_facade.gen_message.chat_id
    )

    show_facade.attachment_service.show.assert_called_once_with(id=show_facade.gen_attachment.id, message_id=show_facade.gen_message.id)
    show_facade.attachment_access_policy.can_access.assert_called_once_with(
        requester_user_id=show_facade.gen_chat.user_id,
        attachment_user_id=show_facade.gen_chat.user_id
    )

def test_returns_chat_not_found(attachment_show_facade):
    show_facade = attachment_show_facade()
    show_facade.chat_service.show.side_effect = NotFoundError(resource='chats', item=show_facade.gen_chat.id)

    with pytest.raises(NotFoundError) as exception:
        show_facade.show_facade(
            user_id=show_facade.gen_chat.user_id,
            chat_id=show_facade.gen_chat.id,
            message_id=show_facade.gen_message.id,
            attachment_id=show_facade.gen_attachment.id
        )
    assert exception.value.resource == 'chats'
    
    show_facade.chat_service.show.assert_called_once_with(id=show_facade.gen_chat.id)
    show_facade.chat_access_policy.can_access.assert_not_called()
    show_facade.message_service.show.assert_not_called()
    show_facade.message_access_policy.can_access.assert_not_called()
    show_facade.attachment_service.show.assert_not_called()
    show_facade.attachment_access_policy.can_access.assert_not_called()

def test_returns_message_not_found(attachment_show_facade):
    show_facade = attachment_show_facade()
    show_facade.chat_service.show.return_value = show_facade.gen_chat
    show_facade.message_service.show.side_effect = NotFoundError(resource='messages', item=show_facade.gen_message.id)

    with pytest.raises(NotFoundError) as exception:
        show_facade.show_facade(
            user_id=show_facade.gen_chat.user_id,
            chat_id=show_facade.gen_chat.id,
            message_id=show_facade.gen_message.id,
            attachment_id=show_facade.gen_attachment.id
        )
    assert exception.value.resource == 'messages'

    show_facade.chat_service.show.assert_called_once_with(id=show_facade.gen_chat.id) 
    show_facade.chat_access_policy.can_access.assert_called_once_with(
        requester_user_id=show_facade.gen_chat.user_id,
        chat_user_id=show_facade.gen_chat.user_id
    )
    show_facade.message_service.show.assert_called_once_with(id=show_facade.gen_message.id, chat_id=show_facade.gen_chat.id)
    show_facade.message_access_policy.can_access.assert_not_called()
    show_facade.attachment_service.show.assert_not_called()
    show_facade.attachment_access_policy.can_access.assert_not_called()

def test_returns_attachment_not_found(attachment_show_facade):
    show_facade = attachment_show_facade()
    show_facade.chat_service.show.return_value = show_facade.gen_chat
    show_facade.message_service.show.return_value = show_facade.gen_message
    show_facade.attachment_service.show.side_effect = NotFoundError(resource='attachments', item=show_facade.gen_attachment.id)

    with pytest.raises(NotFoundError) as exception:
        show_facade.show_facade(
            user_id=show_facade.gen_chat.user_id,
            chat_id=show_facade.gen_chat.id,
            message_id=show_facade.gen_message.id,
            attachment_id=show_facade.gen_attachment.id
        )
    assert exception.value.resource == 'attachments'

    show_facade.chat_service.show.assert_called_once_with(id=show_facade.gen_chat.id) 
    show_facade.chat_access_policy.can_access.assert_called_once_with(
        requester_user_id=show_facade.gen_chat.user_id,
        chat_user_id=show_facade.gen_chat.user_id
    )
    show_facade.message_service.show.assert_called_once_with(id=show_facade.gen_message.id, chat_id=show_facade.gen_chat.id)
    show_facade.message_access_policy.can_access.assert_called_once_with( # TODO: requester -> requested
        requester_user_id=show_facade.gen_chat.user_id,
        requester_chat_id=show_facade.gen_chat.id, 
        message_user_id=show_facade.gen_chat.user_id,
        message_chat_id=show_facade.gen_message.chat_id
    )
    show_facade.attachment_service.show.assert_called_once_with(id=show_facade.gen_attachment.id, message_id=show_facade.gen_message.id)
    show_facade.attachment_access_policy.can_access.assert_not_called()
