from cecilia.use_cases import AttachmentShowUseCase, AttachmentShowPayload
from cecilia.models import AttachmentPublic
from cecilia.core.exceptions import SimulatedError
import pytest

# TODO: Create a fixture of it
def test_access_success(attachment_show_use_case):
    show_use_case = attachment_show_use_case()
    show_use_case.attachment_show_facade.return_value = show_use_case.gen_attachment
    result = show_use_case.show_use_case(show_use_case.payload)
    assert result == show_use_case.gen_attachment_public
    assert isinstance(result, AttachmentPublic)
    show_use_case.attachment_show_facade.assert_called_once_with(
        chat_id=show_use_case.gen_chat.id,
        message_id=show_use_case.gen_message.id,
        user_id=show_use_case.gen_chat.user_id,
        attachment_id=show_use_case.gen_attachment.id
    )

def test_access_stops_if_facade_error(mocker, chat, message):
    # Generarions
    gen_chat = chat()
    gen_message = message(chat_id=gen_chat.id, is_user=True)

    # Mock
    mock_attachment_show_facade = mocker.MagicMock()
    mock_attachment_show_facade.side_effect = SimulatedError()

    # Instancing
    show_use_case = AttachmentShowUseCase(attachment_show_facade=mock_attachment_show_facade)

    # Testing
    payload = AttachmentShowPayload(
        user_id=gen_chat.user_id,
        chat_id=gen_chat.id,
        message_id=gen_message.id,
        attachment_id=1
    )
    with pytest.raises(SimulatedError):
        show_use_case(payload)

    mock_attachment_show_facade.assert_called_once_with(
        chat_id=gen_chat.id,
        message_id=gen_message.id,
        user_id=gen_chat.user_id,
        attachment_id=1
    )
