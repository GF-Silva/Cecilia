from cecilia.repositories import AttachmentRepository
from cecilia.models.attachment_model import AttachmentCreate, AttachmentUpdate
from cecilia.models.tables import Attachment
from collections.abc import Sequence
from cecilia.core.exceptions import NotFoundError, RuleError

class AttachmentService:
    def __init__(self, attachment_repository: AttachmentRepository):
        self.attachment_repository = attachment_repository

    def show(self, id: int, message_id: int) -> Attachment:
        attachment = self.attachment_repository.show(id=id, message_id=message_id)

        if not attachment:
            raise NotFoundError(
                resource="attachment",
                item=id
            )

        return attachment

    def index(self, offset: int = 0, limit: int = 100) -> Sequence[Attachment]:
        return self.attachment_repository.index(offset, limit)

    def create(self, attachment: AttachmentCreate, is_user: bool) -> Attachment: # TODO: remove is_user field
        self.validate_message_role(is_user)
        return self.attachment_repository.create(attachment)

    def create_list(self, attachments: list[AttachmentCreate], is_user: bool) -> list[Attachment]:
        self.validate_message_role(is_user)
        return self.attachment_repository.create_list(attachments)

    # TODO: Remove from here and let just the policies validate this
    def validate_message_role(self, is_user: bool):
        if not is_user:
            raise RuleError(
                message = 'Attachments can only be added to user messages',
                values={
                    "message_role": 'user' if is_user else 'assistant'
                }
            )

    def delete(self, id: int, message_id: int):
        attachment = self.show(id, message_id)
        self.attachment_repository.delete(attachment)
        return True

    def update(self, id: int, message_id: int, attachment_update: AttachmentUpdate):
        attachment = self.show(id=id, message_id=message_id)
        return self.attachment_repository.update(db_attachment=attachment, attachment_update=attachment_update)

    def invalidate(self, id: int, message_id: int):
        attachment = self.show(id, message_id)
        return self.attachment_repository.update(
            db_attachment=attachment, 
            attachment_update=AttachmentUpdate(is_valid=False)
        )
