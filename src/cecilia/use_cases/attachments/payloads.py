from pydantic import BaseModel, ConfigDict, BeforeValidator
import uuid
from typing import BinaryIO, Annotated, IO, Any
from io import BufferedIOBase
from tempfile import SpooledTemporaryFile
from cecilia.core.exceptions import RuleError

def validate_file_type(stream: Any) -> IO[bytes] | BinaryIO | BufferedIOBase | SpooledTemporaryFile:
    if not hasattr(stream, 'read') or not hasattr(stream, 'seek'):
        raise RuleError(message='The input on the file field is not a valid file')
    
    return stream

FileStream = Annotated[Any, BeforeValidator(validate_file_type)]

class AttachmentShowPayload(BaseModel):
    user_id: int
    chat_id: uuid.UUID
    message_id: int
    attachment_id: int

class File(BaseModel):
    model_config = ConfigDict(arbitrary_types_allowed=True)
    id: int
    stream: FileStream
    filename: str | None = None

class AttachmentCreatePayload(BaseModel):
    user_id: int
    chat_id: uuid.UUID
    message_id: int
    files: list[File]

class AttachmentUpdatePayload(BaseModel):
    user_id: int
    chat_id: uuid.UUID
    message_id: int
    attachment_id: int
    file: FileStream
    filename: str | None = None
