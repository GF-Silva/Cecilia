import pytest
from cecilia.core.exceptions import SimulatedError

def test_raises_chat_not_found_error(attachment_create_facade):
    create_facade = attachment_create_facade()
    create_facade.chat_service.show.side_effect = SimulatedError()

    with pytest.raises(SimulatedError):
        create_facade.create_facade(
            user_id=create_facade.user_id,
            chat_id=create_facade.gen_chat.id,
            message_id=create_facade.gen_message.id
        )

    create_facade.chat_service.show.assert_called_once_with(id=create_facade.gen_chat.id)
    create_facade.chat_access_policy.can_modify.assert_not_called()
    create_facade.message_service.show.assert_not_called()
    create_facade.message_access_policy.can_modify.assert_not_called()
    create_facade.attachment_access_policy.can_create.assert_not_called()

def test_raises_message_not_found_error(attachment_create_facade):
    create_facade = attachment_create_facade()
    create_facade.chat_service.show.return_value = create_facade.gen_chat
    create_facade.message_service.show.side_effect = SimulatedError()

    with pytest.raises(SimulatedError):
        create_facade.create_facade(
            user_id=create_facade.user_id,
            chat_id=create_facade.gen_chat.id,
            message_id=create_facade.gen_message.id
        )

    create_facade.chat_service.show.assert_called_once_with(id=create_facade.gen_chat.id)
    create_facade.chat_access_policy.can_modify.assert_called_once_with(
        requester_user_id=create_facade.gen_chat.user_id,
        chat_user_id=create_facade.gen_chat.user_id
    )
    create_facade.message_service.show.assert_called_once_with(
        id=create_facade.gen_message.id, 
        chat_id=create_facade.gen_chat.id
    )
    create_facade.message_access_policy.can_modify.assert_not_called()
    create_facade.attachment_access_policy.can_create.assert_not_called()