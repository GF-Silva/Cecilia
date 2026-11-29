from cecilia.integrations import R2IntegrationDep
from cecilia.services import AttachmentServiceDep
from cecilia.extractors import FileMetadataExtractorDep
from cecilia.facades import AttachmentCreateFacadeDep, AttachmentShowFacadeDep
from cecilia.dispatchers import AttachmentValidationPolicyDispatcherDep
from .create import AttachmentCreateUseCase
from .delete import AttachmentDeleteUseCase
from .show import AttachmentShowUseCase
from typing import Annotated
from fastapi import Depends

def get_attachment_delete_use_case(
    r2_integration: R2IntegrationDep,
    attachment_service: AttachmentServiceDep
):
    return # TODO: Re-add it AttachmentDeleteUseCase(r2_integration=r2_integration, attachments_service=attachment_service)

def get_create(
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

def get_show(
    show_facade: AttachmentShowFacadeDep
):
    return AttachmentShowUseCase(attachment_show_facade=show_facade)

AttachmentDeleteUseCaseDep = Annotated[AttachmentDeleteUseCase, Depends(get_attachment_delete_use_case)]
AttachmentCreateUseCaseDep = Annotated[AttachmentCreateUseCase, Depends(get_create)]
AttachmentShowUseCaseDep = Annotated[AttachmentShowUseCase, Depends(get_show)]