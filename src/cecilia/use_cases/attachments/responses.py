from pydantic import BaseModel
from cecilia.models import AttachmentPublic

class AttachmentCreateFailedFileResponse(BaseModel):
    id: int
    filename: str | None = None

class AttachmentCreateResponse(BaseModel):
    failed_files: list[AttachmentCreateFailedFileResponse] | None = None
    successful_files: list[AttachmentPublic] | None = None
