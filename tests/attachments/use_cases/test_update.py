from cecilia.models import AttachmentUpdate, AttachmentPublic
from cecilia.core.exceptions import SimulatedError
import pytest

async def test_update_success(attachment_update_use_case):
    update_use_case = attachment_update_use_case()

    result = await update_use_case.update_use_case(payload=update_use_case.payload)
    assert isinstance(result, AttachmentPublic)
    assert result == AttachmentPublic.model_validate(update_use_case.gen_new_attachment.model_dump())

    update_use_case.modify_facade.assert_called_once_with(
        user_id=update_use_case.user_id,
        chat_id=update_use_case.gen_chat.id,
        message_id=update_use_case.gen_message.id,
        attachment_id=update_use_case.gen_old_attachment.id
    )
    update_use_case.file_metadata_extractor.assert_called_once_with(file=update_use_case.gen_new_file.stream)
    update_use_case.validation_policy_dispatcher.assert_called_once_with(
        mime_type=update_use_case.gen_new_file.mime_type, 
        file=update_use_case.gen_new_file.stream,
        size=update_use_case.gen_new_file.size
    )
    update_use_case.service.update.assert_called_once_with(
        id=update_use_case.gen_old_attachment.id,
        message_id=update_use_case.gen_old_attachment.message_id,
        attachment_update=AttachmentUpdate(
            mime_type=update_use_case.gen_new_file.mime_type,
            size=update_use_case.gen_new_file.size,
            public_filename=update_use_case.gen_new_file.public_filename
        )
    )
    update_use_case.gen_new_file.stream.seek(0)
    update_use_case.gen_old_file.stream.seek(0)
    update_use_case.r2_integration.update_file.assert_called_once_with(
        old_path=update_use_case.gen_old_attachment.path,
        new_path=update_use_case.gen_new_attachment.path,
        data=update_use_case.gen_new_file.stream.read()
    )

async def test_update_stops_if_facade_error(attachment_update_use_case):
    update_use_case = attachment_update_use_case()
    update_use_case.modify_facade.side_effect = SimulatedError()

    with pytest.raises(SimulatedError):
        await update_use_case.update_use_case(payload=update_use_case.payload)

    update_use_case.modify_facade.assert_called_once_with(
        user_id=update_use_case.user_id,
        chat_id=update_use_case.gen_chat.id,
        message_id=update_use_case.gen_message.id,
        attachment_id=update_use_case.gen_old_attachment.id
    )
    update_use_case.file_metadata_extractor.assert_not_called()
    update_use_case.validation_policy_dispatcher.assert_not_called()
    update_use_case.service.update.assert_not_called()
    update_use_case.r2_integration.update_file.assert_not_called()

async def test_update_refuses_invalid_files(attachment_update_use_case):
    update_use_case = attachment_update_use_case()
    update_use_case.validation_policy_dispatcher.side_effect = SimulatedError()

    with pytest.raises(SimulatedError):
        await update_use_case.update_use_case(payload=update_use_case.payload)

    update_use_case.modify_facade.assert_called_once_with(
        user_id=update_use_case.user_id,
        chat_id=update_use_case.gen_chat.id,
        message_id=update_use_case.gen_message.id,
        attachment_id=update_use_case.gen_old_attachment.id
    )
    update_use_case.file_metadata_extractor.assert_called_once_with(file=update_use_case.gen_new_file.stream)
    update_use_case.validation_policy_dispatcher.assert_called_once_with(
        mime_type=update_use_case.gen_new_file.mime_type, 
        file=update_use_case.gen_new_file.stream,
        size=update_use_case.gen_new_file.size
    )
    update_use_case.service.update.assert_not_called()
    update_use_case.r2_integration.update_file.assert_not_called()
