from cecilia.dispatchers import AttachmentValidationPolicyDispatcher
from cecilia.extractors import FileMetadataExtractor
from cecilia.facades import AttachmentModifyFacade
from cecilia.services import AttachmentService
from cecilia.models import AttachmentUpdate, AttachmentPublic
from cecilia.integrations import R2
from .payloads import AttachmentUpdatePayload

class AttachmentUpdateUseCase:
    def __init__(
        self,
        validation_policy_dispatcher: AttachmentValidationPolicyDispatcher,
        file_metadata_extractor: FileMetadataExtractor,
        modify_facade: AttachmentModifyFacade,
        service: AttachmentService,
        r2_integration: R2
    ):
        self.service=service
        self.modify_facade=modify_facade
        self.file_metadata_extractor=file_metadata_extractor
        self.validation_policy_dispatcher=validation_policy_dispatcher
        self.r2_integration=r2_integration

    async def __call__(self, payload: AttachmentUpdatePayload) -> AttachmentPublic:
        db_attachment = self.modify_facade(
            user_id=payload.user_id,
            chat_id=payload.chat_id,
            message_id=payload.message_id,
            attachment_id=payload.attachment_id
        )

        file_metadata = self.file_metadata_extractor(file=payload.file)
        await self.validation_policy_dispatcher(
            mime_type=file_metadata.mime_type,
            file=payload.file,
            size=file_metadata.size
        )

        old_path = db_attachment.path
        db_attachment_updated = self.service.update(
            id=payload.attachment_id, 
            message_id=payload.message_id,
            attachment_update=AttachmentUpdate(
                mime_type=file_metadata.mime_type,
                size=file_metadata.size,
                public_filename=payload.filename if payload.filename else db_attachment.public_filename
            )
        )

        payload.file.seek(0)
        await self.r2_integration.update_file(
            old_path=old_path,
            new_path=db_attachment_updated.path, 
            data=payload.file.read()
        )

        return AttachmentPublic.model_validate(db_attachment_updated.model_dump())