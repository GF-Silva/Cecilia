from datetime import datetime, UTC
import pytest
import uuid
from dataclasses import dataclass
from typing import Any

# TODO: Clenup and remove the FakeRepo
from tests.fakes.repositories import FakeAttachmentRepository
from cecilia.services import AttachmentService
from cecilia.models import Attachment, Message, Chat, AttachmentCreate
from cecilia.use_cases import AttachmentCreateUseCase, File, AttachmentUpdatePayload, AttachmentUpdateUseCase
from cecilia.extractors import FileMetadata
from cecilia.core.exceptions import SimulatedError
from tests.fixtures.files import FileData

# TODO: Separate the fixtures into different folders

@pytest.fixture
def attachment_create():
    def _factory(
        mime_type: str = 'audio/mpeg',
        message_id: int = 1,
        size: int | None = None,
        filename: uuid.UUID | None = None,
        public_filename: str | None = None,
        is_valid: bool | None = None
    ):
        return AttachmentCreate(
            mime_type=mime_type, 
            message_id=message_id, 
            size=size, 
            filename=filename if filename is not None else uuid.uuid7(),
            public_filename=public_filename,
            is_valid=is_valid
        )
    
    return _factory

@pytest.fixture
def attachment(attachment_create):
    def _factory(
        created_at: datetime | None = None,
        id: int = 1,
        **kwargs
    ):
        return Attachment(
            **attachment_create(**kwargs).model_dump(),
            created_at=created_at if created_at is not None else datetime.now(UTC),
            id=id
        )
    
    return _factory

@pytest.fixture
def attachment_invalid():
    def _factory(db_attachment: Attachment):
        return Attachment.model_validate({
            **db_attachment.model_dump(),
            "is_valid": False
        })

    return _factory

@dataclass
class CreateUseCaseFixture:
    create_use_case: AttachmentCreateUseCase
    gen_files: list
    gen_valid_files: list
    gen_invalid_files: list
    create_facade: Any
    file_metada_extractor: Any
    validation_policy_dispatcher: Any
    service: Any
    r2_integration: Any
    gen_chat: Chat
    gen_message: Message
    user_id: int
    files_payload: list

@pytest.fixture
def attachment_create_use_case(mocker, chat, message, attachment, file):
    def _factory(
        user_id: int = 1,
        gen_chat: Chat | None = None,
        gen_message: Message | None = None,
        gen_valid_files: list | None = None,
        valid_files_range: int = 1,
        gen_invalid_files: list | None = None,
        invalid_files_range: int = 0
    ):
        gen_chat=gen_chat or chat()
        gen_message=gen_message or message()

        gen_valid_files = gen_valid_files or [
            next(file(
                mime_type='image/png',
                type='png'
            )) for _ in range(valid_files_range)
        ]
        gen_invalid_files = gen_invalid_files or [
            next(file(
                mime_type='application/json',
                type='json'
            )) for _ in range(invalid_files_range)
        ]

        gen_files = gen_valid_files + gen_invalid_files

        mock_create_facade = mocker.MagicMock()
        mock_file_metada_extractor = mocker.MagicMock()
        mock_validation_policy_dispatcher = mocker.AsyncMock()
        mock_service = mocker.MagicMock()
        mock_r2_integration = mocker.AsyncMock()

        mock_file_metada_extractor.side_effect = [
            FileMetadata(
                mime_type=gen_file.mime_type,
                size=gen_file.size
            ) for gen_file in gen_files
        ]

        mock_validation_policy_dispatcher.side_effect = [None for _ in gen_valid_files] + [SimulatedError() for _ in gen_invalid_files]

        mock_service.create_list.return_value = [
            attachment(
                id=id,
                mime_type=file.mime_type, 
                size=file.size, 
                message_id=gen_message.id, 
                public_filename=file.public_filename, 
                is_valid=True
            ) for id, file in enumerate(gen_valid_files, 1)
        ]

        files_payload = [
            File(id=i, stream=file.stream, filename=file.public_filename) 
            for i, file in enumerate(gen_files)
        ]

        create_use_case = AttachmentCreateUseCase(
            create_facade=mock_create_facade,
            file_metada_extractor=mock_file_metada_extractor,
            validation_policy_dispatcher=mock_validation_policy_dispatcher,
            service=mock_service,
            r2_integration=mock_r2_integration
        )

        return CreateUseCaseFixture(
            create_use_case=create_use_case,
            gen_files=gen_files,
            gen_invalid_files=gen_invalid_files,
            gen_valid_files=gen_valid_files,
            create_facade=mock_create_facade,
            file_metada_extractor=mock_file_metada_extractor,
            validation_policy_dispatcher=mock_validation_policy_dispatcher,
            service=mock_service,
            r2_integration=mock_r2_integration,
            gen_chat=gen_chat,
            gen_message=gen_message,
            user_id=user_id,
            files_payload=files_payload
        )
    
    return _factory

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
