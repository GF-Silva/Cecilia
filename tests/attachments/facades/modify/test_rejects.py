import pytest
from cecilia.core.exceptions import SimulatedError

def test_rejects_users_without_chat_modify_permission(attachment_modify_facade):
    modify_facade = attachment_modify_facade()
    modify_facade.chat_service.show.return_value = modify_facade.gen_chat
    modify_facade.chat_access_policy.can_modify.side_effect = SimulatedError()

    with pytest.raises(SimulatedError):
        modify_facade.modify_facade(
            user_id=modify_facade.user_id, 
            chat_id=modify_facade.gen_chat.id, 
            message_id=modify_facade.gen_message.id, 
            attachment_id=modify_facade.gen_attachment.id
        )

    modify_facade.chat_service.show.assert_called_once_with(id=modify_facade.gen_chat.id)
    modify_facade.chat_access_policy.can_modify.assert_called_once_with(
        requester_user_id=modify_facade.gen_chat.user_id,
        chat_user_id=modify_facade.gen_chat.user_id
    )

    modify_facade.message_service.show.assert_not_called()
    modify_facade.message_access_policy.can_modify.assert_not_called()
    modify_facade.attachment_service.show.assert_not_called()
    modify_facade.attachment_access_policy.can_modify.assert_not_called()

def test_rejects_users_without_message_modify_permission(attachment_modify_facade):
    modify_facade = attachment_modify_facade()
    modify_facade.chat_service.show.return_value = modify_facade.gen_chat
    modify_facade.message_service.show.return_value = modify_facade.gen_message
    modify_facade.message_access_policy.can_modify.side_effect = SimulatedError()

    with pytest.raises(SimulatedError):
        modify_facade.modify_facade(
            user_id=modify_facade.user_id, 
            chat_id=modify_facade.gen_chat.id, 
            message_id=modify_facade.gen_message.id, 
            attachment_id=modify_facade.gen_attachment.id
        )

    modify_facade.chat_service.show.assert_called_once_with(id=modify_facade.gen_chat.id)
    modify_facade.chat_access_policy.can_modify.assert_called_once_with(
        requester_user_id=modify_facade.gen_chat.user_id,
        chat_user_id=modify_facade.gen_chat.user_id
    )

    modify_facade.message_service.show.assert_called_once_with(id=modify_facade.gen_message.id, chat_id=modify_facade.gen_chat.id)
    modify_facade.message_access_policy.can_modify.assert_called_once_with( # TODO: requester -> requested
        requester_user_id=modify_facade.user_id,
        requester_chat_id=modify_facade.gen_chat.id,
        requester_is_user=True,
        message_user_id=modify_facade.gen_chat.user_id,
        message_chat_id=modify_facade.gen_message.chat_id,
        message_is_user=modify_facade.gen_message.is_user
    )

    modify_facade.attachment_service.show.assert_not_called()
    modify_facade.attachment_access_policy.can_modify.assert_not_called()

def test_rejects_users_without_attachment_modify_permission(attachment_modify_facade):
    modify_facade = attachment_modify_facade()
    modify_facade.chat_service.show.return_value = modify_facade.gen_chat
    modify_facade.message_service.show.return_value = modify_facade.gen_message
    modify_facade.attachment_service.show.return_value = modify_facade.gen_attachment
    modify_facade.attachment_access_policy.can_modify.side_effect = SimulatedError()

    with pytest.raises(SimulatedError):
        modify_facade.modify_facade(
            user_id=modify_facade.user_id, 
            chat_id=modify_facade.gen_chat.id, 
            message_id=modify_facade.gen_message.id, 
            attachment_id=modify_facade.gen_attachment.id
        )

    modify_facade.chat_service.show.assert_called_once_with(id=modify_facade.gen_chat.id)
    modify_facade.chat_access_policy.can_modify.assert_called_once_with(
        requester_user_id=modify_facade.gen_chat.user_id,
        chat_user_id=modify_facade.gen_chat.user_id
    )

    modify_facade.message_service.show.assert_called_once_with(id=modify_facade.gen_message.id, chat_id=modify_facade.gen_chat.id)
    modify_facade.message_access_policy.can_modify.assert_called_once_with( # TODO: requester -> requested
        requester_user_id=modify_facade.user_id,
        requester_chat_id=modify_facade.gen_chat.id,
        requester_is_user=True,
        message_user_id=modify_facade.gen_chat.user_id,
        message_chat_id=modify_facade.gen_message.chat_id,
        message_is_user=modify_facade.gen_message.is_user
    )

    modify_facade.attachment_service.show.assert_called_once_with(id=modify_facade.gen_attachment.id, message_id=modify_facade.gen_message.id)
    modify_facade.attachment_access_policy.can_modify.assert_called_once_with(
        requester_user_id=modify_facade.gen_chat.user_id,
        attachment_user_id=modify_facade.gen_chat.user_id,
        is_user=True,
        message_is_user=modify_facade.gen_message.is_user
    )
