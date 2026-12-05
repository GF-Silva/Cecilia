from cecilia.use_cases import AttachmentDeleteUseCase, AttachmentShowPayload
from cecilia.models import AttachmentPublic
from cecilia.core.exceptions import SimulatedError
import pytest

# TODO: Create a fixture of it
async def test_delete_success(attachment_invalid, attachment_delete_use_case):
    delete_use_case = attachment_delete_use_case()
    delete_use_case.attachment_modify_facade.return_value = delete_use_case.gen_attachment
    delete_use_case.attachment_service.invalidate.return_value = attachment_invalid(delete_use_case.gen_attachment)

    # Testing
    payload = AttachmentShowPayload(
        user_id=delete_use_case.gen_chat.user_id,
        chat_id=delete_use_case.gen_chat.id,
        message_id=delete_use_case.gen_message.id,
        attachment_id=delete_use_case.gen_attachment.id
    )
    result = await delete_use_case.delete_use_case(payload)

    assert isinstance(result, AttachmentPublic)
    delete_use_case.attachment_service.invalidate.assert_called_once_with(
        id=delete_use_case.gen_attachment.id, 
        message_id=delete_use_case.gen_message.id
    )
    delete_use_case.attachment_modify_facade.assert_called_once_with(
        chat_id=delete_use_case.gen_chat.id,
        message_id=delete_use_case.gen_message.id,
        user_id=delete_use_case.gen_chat.user_id,
        attachment_id=delete_use_case.gen_attachment.id
    )
    delete_use_case.r2_integration.delete_file.assert_called_once_with(path=delete_use_case.gen_attachment.path)

async def test_delete_rejects_if_facade_error(mocker, attachment, attachment_invalid, chat, message):
    # Generarions
    gen_attachment = attachment()
    gen_chat = chat()
    gen_message = message(chat_id=gen_chat.id, is_user=True)

    # Mock
    mock_attachment_modify_facade = mocker.MagicMock()
    mock_attachment_modify_facade.side_effect = SimulatedError()

    mock_r2_integration = mocker.AsyncMock()
    mock_attachment_service = mocker.MagicMock()

    # Instancing
    delete_use_case = AttachmentDeleteUseCase(
        attachment_modify_facade=mock_attachment_modify_facade,
        r2_integration=mock_r2_integration,
        attachments_service=mock_attachment_service
    )

    # Testing
    payload = AttachmentShowPayload(
        user_id=gen_chat.user_id,
        chat_id=gen_chat.id,
        message_id=gen_message.id,
        attachment_id=gen_attachment.id
    )
    with pytest.raises(SimulatedError):
        await delete_use_case(payload)

    mock_attachment_service.invalidate.assert_not_called()
    mock_attachment_modify_facade.assert_called_once_with(
        chat_id=gen_chat.id,
        message_id=gen_message.id,
        user_id=gen_chat.user_id,
        attachment_id=gen_attachment.id
    )
    mock_r2_integration.delete_file.assert_not_called()