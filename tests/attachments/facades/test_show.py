from cecilia.facades import AttachmentShowFacade
from cecilia.models import Attachment

def test_success(mocker, chat, message, attachment):
    gen_chat=chat(user_id=1)
    gen_message=message(chat_id=gen_chat.id)
    gen_attachment=attachment(
        message_id=gen_message.id, 
        mime_type='audio/mpeg', 
        size=3_900_000,
        public_filename='file to test this',
        is_valid=True
    )

    mock_chat_service = mocker.MagicMock()
    mock_chat_service.show.return_value = gen_chat
    mock_chat_access_policy = mocker.MagicMock()

    mock_message_service = mocker.MagicMock()
    mock_message_service.show.return_value = gen_message
    mock_message_access_policy = mocker.MagicMock()
    
    mock_attachment_service = mocker.MagicMock()
    mock_attachment_service.show.return_value = gen_attachment
    mock_attachment_access_policy = mocker.MagicMock()

    show_facade = AttachmentShowFacade(
        chat_service=mock_chat_service,
        chat_access_policy=mock_chat_access_policy,
        message_service=mock_message_service,
        message_access_policy=mock_message_access_policy,
        attachment_service=mock_attachment_service,
        attachment_access_policy=mock_attachment_access_policy
    )

    result = show_facade(
        user_id=gen_chat.user_id,
        chat_id=gen_chat.id,
        message_id=gen_message.id,
        attachment_id=gen_attachment.id
    )
    assert isinstance(result, Attachment)

    mock_chat_service.show.assert_called_once_with(id=gen_chat.id) # TODO: Pass the user_id
    mock_chat_access_policy.can_access.assert_called_once_with( # TODO: requester -> requested
        requester_user_id=gen_chat.user_id,
        chat_user_id=gen_chat.user_id
    )

    mock_message_service.show.assert_called_once_with(id=gen_message.id, chat_id=gen_chat.id)
    mock_message_access_policy.can_access.assert_called_once_with( # TODO: requester -> requested
        requester_user_id=gen_chat.user_id,
        requester_chat_id=gen_chat.id, 
        message_user_id=gen_chat.user_id,
        message_chat_id=gen_message.chat_id
    )

    mock_attachment_service.show.assert_called_once_with(id=gen_attachment.id, message_id=gen_message.id)
    mock_attachment_access_policy.can_access.assert_called_once_with(
        requester_user_id=gen_chat.user_id,
        attachment_user_id=gen_chat.user_id
    )