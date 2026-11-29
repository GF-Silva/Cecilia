from .validation_policy_dispatcher import AttachmentValidationPolicyDispatcher
from cecilia.policies import AttachmentAudioValidationPolicyDep, AttachmentImageValidationPolicyDep
from typing import Annotated
from fastapi import Depends

def get_validation_policy_dispatcher(
    attachment_image_validation_policy: AttachmentImageValidationPolicyDep, 
    attachment_audio_validation_policy: AttachmentAudioValidationPolicyDep
):
    return AttachmentValidationPolicyDispatcher(
        attachment_image_validation_policy=attachment_image_validation_policy,
        attachment_audio_validation_policy=attachment_audio_validation_policy
    )

AttachmentValidationPolicyDispatcherDep = Annotated[AttachmentValidationPolicyDispatcher, Depends(get_validation_policy_dispatcher)]