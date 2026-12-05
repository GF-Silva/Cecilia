import pytest
from dataclasses import dataclass
from typing import Any

from cecilia.models import Attachment, Message, Chat
from cecilia.use_cases import AttachmentUpdatePayload, AttachmentUpdateUseCase
from cecilia.extractors import FileMetadata
from tests.fixtures.files import FileData

# TODO: Separate the fixtures into different folders

@dataclass
class UpdateUseCaseFixture:
    user_id: int
    gen_message: Message
    gen_chat: Chat
    gen_old_attachment: Attachment
    gen_new_attachment: Attachment
    gen_old_file: FileData
    gen_new_file: FileData
    payload: AttachmentUpdatePayload
    validation_policy_dispatcher: Any
    file_metadata_extractor: Any
    modify_facade: Any
    service: Any
    r2_integration: Any
    update_use_case: AttachmentUpdateUseCase

@pytest.fixture
def attachment_update_use_case(mocker, chat, message, attachment, file):
    def _factory(
        user_id: int = 1,
        gen_old_file: FileData | None = None,
        gen_new_file: FileData | None = None,
        gen_chat: Chat | None = None,
        gen_message: Message | None = None,
        gen_old_attachment: Attachment | None = None,
        payload: AttachmentUpdatePayload | None = None,
        gen_new_attachment: Attachment | None = None 
    ) -> UpdateUseCaseFixture:
        gen_old_file = gen_old_file or next(file(
            mime_type='image/png',
            type='png'
        ))
        gen_new_file = gen_new_file or next(file(
            mime_type='audio/mpeg',
            type='mp3'
        ))
        gen_chat = gen_chat or chat(user_id=1)
        gen_message = gen_message or message(chat_id=gen_chat.id, is_user=True)
        assert gen_message.id
        gen_old_attachment = gen_old_attachment or attachment(
            mime_type=gen_old_file.mime_type,
            message_id=gen_message.id,
            size=gen_old_file.size,
            public_filename=gen_old_file.public_filename,
            is_valid=True
        )
        assert gen_old_attachment.id
        payload = payload or AttachmentUpdatePayload(
            user_id=user_id,
            chat_id=gen_chat.id,
            message_id=gen_message.id,
            attachment_id=gen_old_attachment.id,
            file=gen_new_file.stream,
            filename=gen_new_file.public_filename
        )
        gen_new_attachment = gen_new_attachment or Attachment.model_validate({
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
        mock_r2_integration = mocker.AsyncMock()

        gen_new_file.stream.seek(0)
        gen_old_file.stream.seek(0)
        update_use_case = AttachmentUpdateUseCase(
            validation_policy_dispatcher=mock_validation_policy_dispatcher,
            file_metadata_extractor=mock_file_metadata_extractor,
            modify_facade=mock_modify_facade,
            service=mock_service,
            r2_integration=mock_r2_integration
        )

        return UpdateUseCaseFixture(
            user_id=user_id,
            gen_message=gen_message,
            gen_chat=gen_chat,
            gen_old_attachment=gen_old_attachment,
            gen_new_attachment=gen_new_attachment,
            gen_old_file=gen_old_file,
            gen_new_file=gen_new_file,
            payload=payload,
            modify_facade=mock_modify_facade,
            validation_policy_dispatcher=mock_validation_policy_dispatcher,
            file_metadata_extractor=mock_file_metadata_extractor,
            service=mock_service,
            update_use_case=update_use_case,
            r2_integration=mock_r2_integration
        )

    return _factory
