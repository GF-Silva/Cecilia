from cecilia.models import Attachment
import pytest
from datetime import datetime, UTC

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
