import pytest
from dataclasses import dataclass
from typing import Any

from cecilia.models import Attachment, Message, Chat
from cecilia.use_cases import AttachmentUpdatePayload, AttachmentUpdateUseCase
from cecilia.extractors import FileMetadata
from tests.fixtures.files import FileData

# TODO: Separate the fixtures into different folders
