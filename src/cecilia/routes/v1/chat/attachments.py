from cecilia.models import AttachmentPublic
from cecilia.use_cases import (
    AttachmentCreateUseCaseDep, 
    AttachmentCreatePayload, 
    AttachmentCreateResponse, 
    File as AttachmentFile,
    AttachmentShowPayload,
    AttachmentShowUseCaseDep,
    AttachmentDeleteUseCaseDep,
    AttachmentUpdatePayload,
    AttachmentUpdateUseCaseDep
)
from fastapi import APIRouter, UploadFile, File
from typing import cast
from cecilia.core.responses import BaseResponse
from typing import BinaryIO
import uuid

router = APIRouter(prefix="/attachments", tags=['Attachments'])

@router.post("", response_model=AttachmentCreateResponse)
async def create_attachment(
    user_id: int,
    message_id: int,
    chat_id: uuid.UUID,
    create_use_case: AttachmentCreateUseCaseDep,
    files: list[UploadFile] = File(...)
):
    return await create_use_case(
        payload=AttachmentCreatePayload(
            user_id=user_id,
            chat_id=chat_id,
            message_id=message_id,
            files=[
                AttachmentFile(
                    id=id,
                    stream=cast(BinaryIO, file.file),
                    filename=file.filename
                ) for id, file in enumerate(files)
            ]
        )
    )

@router.patch("/{attachment_id}", response_model=AttachmentPublic)
async def update_attachment(
    attachment_id: int,
    user_id: int,
    message_id: int,
    chat_id: uuid.UUID,
    update_use_case: AttachmentUpdateUseCaseDep,
    file: UploadFile = File(...)
):
    return await update_use_case(
        payload=AttachmentUpdatePayload(
            attachment_id=attachment_id,
            user_id=user_id,
            chat_id=chat_id,
            message_id=message_id,
            file=file.file,
            filename=file.filename
        )
    )

@router.delete("/{attachment_id}", response_model=BaseResponse)
async def delete_attachment(
    chat_id: uuid.UUID,
    user_id: int,
    message_id: int,
    attachment_id: int,
    delete_use_case: AttachmentDeleteUseCaseDep
):
    db_attachment_deleted = await delete_use_case(payload=AttachmentShowPayload(
        chat_id=chat_id,
        user_id=user_id,
        message_id=message_id,
        attachment_id=attachment_id
    ))

    return BaseResponse(
        title='Attachment deleted with success',
        message=f'The attachment {attachment_id} from the message {message_id} was deleted with success',
        values={
            'attachment_id': attachment_id,
            'message_id': message_id,
            'attachment_data': db_attachment_deleted
        }
    )

@router.get("/{attachment_id}", response_model=AttachmentPublic)
def get_attachment_data(
    chat_id: uuid.UUID,
    user_id: int,
    message_id: int,
    attachment_id: int,
    show_use_case: AttachmentShowUseCaseDep
):
    return show_use_case(payload=AttachmentShowPayload(
        chat_id=chat_id,
        user_id=user_id,
        message_id=message_id,
        attachment_id=attachment_id
    ))