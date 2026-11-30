from cecilia.integrations import R2IntegrationDep
from cecilia.services import AttachmentServiceDep
from cecilia.extractors import FileMetadataExtractorDep
from cecilia.facades import AttachmentCreateFacadeDep, AttachmentShowFacadeDep, AttachmentModifyFacadeDep
from cecilia.dispatchers import AttachmentValidationPolicyDispatcherDep
from .create import AttachmentCreateUseCase
from .delete import AttachmentDeleteUseCase
from .show import AttachmentShowUseCase
from .update import AttachmentUpdateUseCase
from typing import Annotated
from fastapi import Depends

def get_delete(
    r2_integration: R2IntegrationDep,
    attachment_service: AttachmentServiceDep,
    attachment_modify_facade: AttachmentModifyFacadeDep
):
    return AttachmentDeleteUseCase(
        r2_integration=r2_integration,
        attachments_service=attachment_service,
        attachment_modify_facade=attachment_modify_facade
    )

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

def get_update(
    validation_policy_dispatcher: AttachmentValidationPolicyDispatcherDep, 
    file_metadata_extractor: FileMetadataExtractorDep, 
    modify_facade: AttachmentModifyFacadeDep, 
    service: AttachmentServiceDep, 
    r2_integration: R2IntegrationDep
):
    return AttachmentUpdateUseCase(
        validation_policy_dispatcher=validation_policy_dispatcher,
        file_metadata_extractor=file_metadata_extractor,
        modify_facade=modify_facade,
        service=service,
        r2_integration=r2_integration
    )

AttachmentDeleteUseCaseDep = Annotated[AttachmentDeleteUseCase, Depends(get_delete)]
AttachmentCreateUseCaseDep = Annotated[AttachmentCreateUseCase, Depends(get_create)]
AttachmentShowUseCaseDep = Annotated[AttachmentShowUseCase, Depends(get_show)]
AttachmentUpdateUseCaseDep = Annotated[AttachmentUpdateUseCase, Depends(get_update)]