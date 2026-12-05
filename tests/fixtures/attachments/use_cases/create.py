from cecilia.use_cases import AttachmentCreateUseCase, File
from cecilia.models import Chat, Message
from cecilia.extractors import FileMetadata
from cecilia.core.exceptions import SimulatedError
from dataclasses import dataclass
from typing import Any
import pytest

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
