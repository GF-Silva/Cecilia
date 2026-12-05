import pytest
from cecilia.models import AttachmentCreate
import uuid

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