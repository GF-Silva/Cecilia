from cecilia.integrations import R2IntegrationDep
from cecilia.validators import FileValidatorDep
from cecilia.services import AttachmentServiceDep
from cecilia.extractors import FileMetadataExtractorDep
from cecilia.facades import AttachmentCreateFacadeDep
from cecilia.dispatchers import AttachmentValidationPolicyDispatcherDep
from .create_old import CreateAttachmentsUseCase
from .create import AttachmentCreateUseCase
from .delete import AttachmentDeleteUseCase
from typing import Annotated
from fastapi import Depends

def get_attachment_delete_use_case(
    r2_integration: R2IntegrationDep,
    attachment_service: AttachmentServiceDep
):
    return # TODO: Re-add it AttachmentDeleteUseCase(r2_integration=r2_integration, attachments_service=attachment_service)

def get_create_attachments_use_case(
    attachment_service: AttachmentServiceDep,
    r2_integration: R2IntegrationDep,
    file_validator: FileValidatorDep
):
    return CreateAttachmentsUseCase(
        attachment_service=attachment_service, 
        r2_integration=r2_integration,
        file_validator=file_validator
    )

def get_create_use_case(
    create_facade: AttachmentCreateFacadeDep, 
    file_metada_extractor: FileMetadataExtractorDep, 
    validation_policy_dispatcher: AttachmentValidationPolicyDispatcherDep, 
    service: AttachmentServiceDep, 
    r2_integration: R2IntegrationDep
):
    return AttachmentCreateUseCase(
        create_facade=create_facade,
        file_metada_extractor=file_metada_extractor,
        validation_policy_dispatcher=validation_policy_dispatcher,
        service=service,
        r2_integration=r2_integration
    )

CreateAttachmentsUseCaseDep = Annotated[CreateAttachmentsUseCase, Depends(get_create_attachments_use_case)]
AttachmentDeleteUseCaseDep = Annotated[AttachmentDeleteUseCase, Depends(get_attachment_delete_use_case)]
AttachmentCreateUseCaseDep = Annotated[AttachmentCreateUseCase, Depends(get_create_use_case)]