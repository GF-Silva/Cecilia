from cecilia.use_cases import AttachmentUpdateUseCase, AttachmentUpdatePayload
from cecilia.extractors import FileMetadata
from cecilia.models import AttachmentUpdate, Attachment, AttachmentPublic

async def test_update_success(mocker, chat, message, attachment, file):
    gen_old_file = next(file(
        mime_type='image/png',
        type='png'
    ))
    gen_new_file = next(file(
        mime_type='audio/mpeg',
        type='mp3'
    ))
    user_id = 1
    gen_chat = chat(user_id=1)
    gen_message = message(chat_id=gen_chat.id, is_user=True)
    gen_old_attachment = attachment(
        mime_type=gen_old_file.mime_type,
        message_id=gen_message.id,
        size=gen_old_file.size,
        public_filename=gen_old_file.public_filename,
        is_valid=True
    )
    payload = AttachmentUpdatePayload(
        user_id=user_id,
        chat_id=gen_chat.id,
        message_id=gen_message.id,
        attachment_id=gen_old_attachment.id,
        file=gen_new_file.stream,
        filename=gen_new_file.public_filename
    )
    gen_new_attachment = Attachment.model_validate({
        **gen_old_attachment.model_dump(),
        "mime_type": gen_new_file.mime_type,
        "size": gen_new_file.size,
        'public_filename': gen_new_file.public_filename
    })

    mock_validation_policy_dispatcher=mocker.AsyncMock()
    mock_file_metadata_extractor=mocker.MagicMock()
    mock_file_metadata_extractor.return_value = FileMetadata(
        mime_type=gen_new_file.mime_type,
        size=gen_new_file.size
    )
    mock_modify_facade=mocker.MagicMock()
    mock_modify_facade.return_value = gen_old_attachment
    mock_service=mocker.MagicMock()
    mock_service.update.return_value = gen_new_attachment
    
    update_use_case = AttachmentUpdateUseCase(
        validation_policy_dispatcher=mock_validation_policy_dispatcher,
        file_metadata_extractor=mock_file_metadata_extractor,
        modify_facade=mock_modify_facade,
        service=mock_service
    )

    result = await update_use_case(payload=payload)
    assert isinstance(result, AttachmentPublic)
    assert result == AttachmentPublic.model_validate(gen_new_attachment.model_dump())

    mock_modify_facade.assert_called_once_with(
        user_id=user_id,
        chat_id=gen_chat.id,
        message_id=gen_message.id,
        attachment_id=gen_old_attachment.id
    )
    mock_file_metadata_extractor.assert_called_once_with(file=gen_new_file.stream)
    mock_validation_policy_dispatcher.assert_called_once_with(
        mime_type=gen_new_file.mime_type, 
        file=gen_new_file.stream,
        size=gen_new_file.size
    )
    mock_service.update.assert_called_once_with(
        id=gen_old_attachment.id,
        message_id=gen_old_attachment.message_id,
        attachment_update=AttachmentUpdate(
            mime_type=gen_new_file.mime_type,
            size=gen_new_file.size,
            public_filename=gen_new_file.public_filename
        )
    )
