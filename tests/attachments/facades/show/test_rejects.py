import pytest
from cecilia.core.exceptions import SimulatedError

def test_rejects_users_without_chat_permission(attachment_show_facade):
    show_facade = attachment_show_facade()
    show_facade.chat_service.show.return_value = show_facade.gen_chat
    show_facade.chat_access_policy.can_access.side_effect = SimulatedError()

    with pytest.raises(SimulatedError):
        show_facade.show_facade(
            user_id=show_facade.gen_chat.user_id,
            chat_id=show_facade.gen_chat.id,
            message_id=show_facade.gen_message.id,
            attachment_id=show_facade.gen_attachment.id
        )

    show_facade.chat_service.show.assert_called_once_with(id=show_facade.gen_chat.id)
    show_facade.chat_access_policy.can_access.assert_called_once_with(
        requester_user_id=show_facade.gen_chat.user_id,
        chat_user_id=show_facade.gen_chat.user_id
    )

    show_facade.message_service.show.assert_not_called()
    show_facade.message_access_policy.can_access.assert_not_called()
    show_facade.attachment_service.show.assert_not_called()
    show_facade.attachment_access_policy.can_access.assert_not_called()

def test_rejects_users_without_message_permission(attachment_show_facade):
    show_facade = attachment_show_facade()
    show_facade.chat_service.show.return_value = show_facade.gen_chat
    show_facade.message_service.show.return_value = show_facade.gen_message
    show_facade.message_access_policy.can_access.side_effect = SimulatedError()

    with pytest.raises(SimulatedError):
        show_facade.show_facade(
            user_id=show_facade.gen_chat.user_id,
            chat_id=show_facade.gen_chat.id,
            message_id=show_facade.gen_message.id,
            attachment_id=show_facade.gen_attachment.id
        )

    show_facade.chat_service.show.assert_called_once_with(id=show_facade.gen_chat.id)
    show_facade.chat_access_policy.can_access.assert_called_once_with(
        requester_user_id=show_facade.gen_chat.user_id,
        chat_user_id=show_facade.gen_chat.user_id
    )

    show_facade.message_service.show.assert_called_once_with(id=show_facade.gen_message.id, chat_id=show_facade.gen_chat.id)
    show_facade.message_access_policy.can_access.assert_called_once_with(
        requester_user_id=show_facade.gen_chat.user_id,
        requester_chat_id=show_facade.gen_chat.id, 
        message_user_id=show_facade.gen_chat.user_id,
        message_chat_id=show_facade.gen_message.chat_id
    )

    show_facade.attachment_service.show.assert_not_called()
    show_facade.attachment_access_policy.can_access.assert_not_called()

def test_rejects_users_without_attachment_permission(attachment_show_facade):
    show_facade = attachment_show_facade()
    show_facade.chat_service.show.return_value = show_facade.gen_chat
    show_facade.message_service.show.return_value = show_facade.gen_message
    show_facade.attachment_service.show.return_value = show_facade.gen_attachment
    show_facade.attachment_access_policy.can_access.side_effect = SimulatedError()

    with pytest.raises(SimulatedError):
        show_facade.show_facade(
            user_id=show_facade.gen_chat.user_id,
            chat_id=show_facade.gen_chat.id,
            message_id=show_facade.gen_message.id,
            attachment_id=show_facade.gen_attachment.id
        )

    show_facade.chat_service.show.assert_called_once_with(id=show_facade.gen_chat.id)
    show_facade.chat_access_policy.can_access.assert_called_once_with(
        requester_user_id=show_facade.gen_chat.user_id,
        chat_user_id=show_facade.gen_chat.user_id
    )

    show_facade.message_service.show.assert_called_once_with(id=show_facade.gen_message.id, chat_id=show_facade.gen_chat.id)
    show_facade.message_access_policy.can_access.assert_called_once_with(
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
