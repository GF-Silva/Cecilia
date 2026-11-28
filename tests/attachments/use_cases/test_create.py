from cecilia.use_cases import AttachmentCreatePayload, AttachmentCreateResponse
from cecilia.core.exceptions import SimulatedError
import pytest

# TODO: Does not proccess if facade raises error;

async def test_create_success(attachment_create_use_case):
    # Configs | Gens
    create_use_case_fixture = attachment_create_use_case()

    # Testing
    result = await create_use_case_fixture.create_use_case(payload=AttachmentCreatePayload(
        user_id=create_use_case_fixture.user_id,
        chat_id=create_use_case_fixture.gen_chat.id,
        message_id=create_use_case_fixture.gen_message.id,
        files=create_use_case_fixture.files_payload
    ))

    assert isinstance(result, AttachmentCreateResponse)

    create_use_case_fixture.create_facade.assert_called_once_with(
        user_id=create_use_case_fixture.user_id,
        chat_id=create_use_case_fixture.gen_chat.id,
        message_id=create_use_case_fixture.gen_message.id
    )
    create_use_case_fixture.file_metada_extractor.assert_called()
    assert create_use_case_fixture.file_metada_extractor.call_count == len(create_use_case_fixture.gen_files)
    create_use_case_fixture.validation_policy_dispatcher.assert_called()
    assert create_use_case_fixture.validation_policy_dispatcher.call_count == len(create_use_case_fixture.gen_files)
    create_use_case_fixture.service.create_list.assert_called_once()
    create_use_case_fixture.r2_integration.create_file.assert_called()
    assert create_use_case_fixture.r2_integration.create_file.call_count == len(create_use_case_fixture.gen_files)

async def test_create_stops_if_facade_error(attachment_create_use_case):
    # Configs | Gens
    create_use_case_fixture = attachment_create_use_case()
    create_use_case_fixture.create_facade.side_effect = SimulatedError()

    # Testing
    with pytest.raises(SimulatedError):
        await create_use_case_fixture.create_use_case(payload=AttachmentCreatePayload(
            user_id=create_use_case_fixture.user_id,
            chat_id=create_use_case_fixture.gen_chat.id,
            message_id=create_use_case_fixture.gen_message.id,
            files=create_use_case_fixture.files_payload
        ))

    create_use_case_fixture.create_facade.assert_called_once_with(
        user_id=create_use_case_fixture.user_id,
        chat_id=create_use_case_fixture.gen_chat.id,
        message_id=create_use_case_fixture.gen_message.id
    )
    create_use_case_fixture.file_metada_extractor.assert_not_called()
    create_use_case_fixture.validation_policy_dispatcher.assert_not_called()
    create_use_case_fixture.service.create_list.assert_not_called()
    create_use_case_fixture.r2_integration.create_file.assert_not_called()

async def test_create_saves_only_valid_files(mocker, attachment_create_use_case):
    # Configs | Gens
    create_use_case_fixture = attachment_create_use_case(invalid_files_range=1)

    # Testing
    await create_use_case_fixture.create_use_case(payload=AttachmentCreatePayload(
        user_id=create_use_case_fixture.user_id,
        chat_id=create_use_case_fixture.gen_chat.id,
        message_id=create_use_case_fixture.gen_message.id,
        files=create_use_case_fixture.files_payload
    ))

    create_use_case_fixture.create_facade.assert_called_once_with(
        user_id=create_use_case_fixture.user_id,
        chat_id=create_use_case_fixture.gen_chat.id,
        message_id=create_use_case_fixture.gen_message.id
    )

    create_use_case_fixture.file_metada_extractor.assert_has_calls([
        mocker.call(file=file.stream) 
        for file in create_use_case_fixture.gen_files
    ])
    
    create_use_case_fixture.validation_policy_dispatcher.assert_has_calls(
        mocker.call(
            mime_type=gen_file.mime_type,
            file=gen_file.stream,
            size=gen_file.size
        ) for gen_file in create_use_case_fixture.gen_files
    )
    create_use_case_fixture.service.create_list.assert_called_once()
    create_use_case_fixture.r2_integration.create_file.assert_called()
    assert create_use_case_fixture.r2_integration.create_file.call_count == len(create_use_case_fixture.gen_valid_files)

async def test_create_returns_invalid_files(attachment_create_use_case):
    # Configs | Gens
    create_use_case_fixture = attachment_create_use_case(invalid_files_range=1)

    # Testing
    result = await create_use_case_fixture.create_use_case(payload=AttachmentCreatePayload(
        user_id=create_use_case_fixture.user_id,
        chat_id=create_use_case_fixture.gen_chat.id,
        message_id=create_use_case_fixture.gen_message.id,
        files=create_use_case_fixture.files_payload
    ))

    assert isinstance(result, AttachmentCreateResponse)
    assert result.failed_files
    assert result.successful_files
    assert len(result.successful_files) == len(create_use_case_fixture.gen_valid_files)
    assert len(result.failed_files) == len(create_use_case_fixture.gen_invalid_files)
