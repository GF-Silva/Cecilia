import mimetypes
import fastpybase64 as base64
import uuid

from cecilia.models import (
    Reasoning, 
    Attachment as DBAttachment,
    Message as DBMessage
)
from cecilia.integrations.openrouter.types.messages import (
    Message as OpenrouterMessage, 
    TextContent, 
    AudioContent,
    Content,
    Audio,
    ImageUrl,
    ImageContent,
    TextReasoning,
    EncryptedReasoning,
    SummaryReasoning
)
from cecilia.integrations import R2
from cecilia.use_cases.attachments import AttachmentDeleteUseCase, AttachmentShowPayload

# TODO: Stop using it and the new builders instead. 
class DBToOpenrouterMessageBuilder:
    def __init__(
        self,
        r2_integration: R2,
        delete_use_case: AttachmentDeleteUseCase
    ):
        self.r2_integration = r2_integration
        self.delete_use_case = delete_use_case

    async def __call__(self, db_message: DBMessage, user_id: int):
        reasonings = [
            self._build_reasoning(reasoning)
            for reasoning in db_message.reasonings
            if reasoning.type in ['encrypted', 'summary', 'text']
        ] if db_message.reasonings else None

        message = OpenrouterMessage(
            role="user" if db_message.is_user else "assistant",
            content=await self._build_content(db_message, user_id),
            reasoning_details=reasonings
        ) 

        return message

    async def _build_content(self, db_message: DBMessage, user_id: int):
        content: list[Content] = []

        if db_message.text:
            content.append(TextContent(
                text=db_message.text
            ))

        attachments = [
            attachment
            for db_attachment in db_message.attachments
            if (attachment := await self._build_attachment(db_attachment, db_message.chat_id, user_id)) is not None
            if db_attachment.is_valid is not False
        ] if db_message.attachments else None
        if attachments: content += attachments

        return content

    async def _build_attachment(self, db_attachment: DBAttachment, chat_id: uuid.UUID, user_id: int) -> Content | None:
        assert db_attachment.id
        file_extension = mimetypes.guess_extension(db_attachment.mime_type)

        if not file_extension: print("mime"); return

        if db_attachment.mime_type.startswith("audio/"):
            try:
                file_data = await self.r2_integration.get_file_data(db_attachment.path)
            except FileNotFoundError:
                print('invalidating file')
                await self.delete_use_case(payload=AttachmentShowPayload(
                    attachment_id=db_attachment.id,
                    message_id=db_attachment.message_id,
                    chat_id=chat_id,
                    user_id=user_id
                ))
                return

            base64_file = base64.b64encode(file_data).decode('utf-8')

            return AudioContent(
                input_audio=Audio(
                    format=file_extension.lstrip('.'),
                    data=base64_file
                )
            )

        if db_attachment.mime_type.startswith("image/"):
            try:
                presigned_url = await self.r2_integration.generate_presigned_get_url(
                    path=db_attachment.path
                )
            except FileNotFoundError:
                print('invalidating file')
                await self.delete_use_case(payload=AttachmentShowPayload(
                    attachment_id=db_attachment.id,
                    message_id=db_attachment.message_id,
                    chat_id=chat_id,
                    user_id=user_id
                ))
                return

            if not presigned_url: return

            return ImageContent(
                image_url=ImageUrl(url=presigned_url)
            )

    def _build_reasoning(self, reasoning: Reasoning):
        reasoning_data = {
            "format": reasoning.format,
            "id": reasoning.reasoning_id,
            "index": reasoning.index
        }

        if reasoning.type == 'text':
            return TextReasoning(**reasoning_data, text=reasoning.text, signature=reasoning.signature)
        elif reasoning.type == 'summary':
            return SummaryReasoning(**reasoning_data, summary=reasoning.text or '')
        else:
            return EncryptedReasoning(**reasoning_data, data=reasoning.encrypted_data or '')