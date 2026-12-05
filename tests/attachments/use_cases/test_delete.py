from cecilia.use_cases import AttachmentDeleteUseCase, AttachmentShowPayload
from cecilia.models import AttachmentPublic
from cecilia.core.exceptions import SimulatedError
import pytest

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

async def test_delete_rejects_if_facade_error(attachment_delete_use_case):
    # Generarions
    delete_use_case = attachment_delete_use_case()
    delete_use_case.attachment_modify_facade.side_effect = SimulatedError()

    # Testing
    payload = AttachmentShowPayload(
        user_id=delete_use_case.gen_chat.user_id,
        chat_id=delete_use_case.gen_chat.id,
        message_id=delete_use_case.gen_message.id,
        attachment_id=delete_use_case.gen_attachment.id
    )
    with pytest.raises(SimulatedError):
        await delete_use_case.delete_use_case(payload)

    delete_use_case.attachment_service.invalidate.assert_not_called()
    delete_use_case.attachment_modify_facade.assert_called_once_with(
        chat_id=delete_use_case.gen_chat.id,
        message_id=delete_use_case.gen_message.id,
        user_id=delete_use_case.gen_chat.user_id,
        attachment_id=delete_use_case.gen_attachment.id
    )
    delete_use_case.r2_integration.delete_file.assert_not_called()