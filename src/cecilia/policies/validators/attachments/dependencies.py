from .audio import AttachmentAudioValidationPolicy
from .image import AttachmentImageValidationPolicy
from cecilia.validators import ImageValidatorDep, AudioValidatorDep
from fastapi import Depends
from typing import Annotated

def get_image_validation_policy(image_validator: ImageValidatorDep):
    return AttachmentImageValidationPolicy(image_validator=image_validator)

def get_audio_validation_policy(audio_validator: AudioValidatorDep):
    return AttachmentAudioValidationPolicy(audio_validator=audio_validator)

AttachmentImageValidationPolicyDep = Annotated[AttachmentImageValidationPolicy, Depends(get_image_validation_policy)]
AttachmentAudioValidationPolicyDep = Annotated[AttachmentAudioValidationPolicy, Depends(get_audio_validation_policy)]