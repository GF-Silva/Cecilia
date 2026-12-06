from cecilia.integrations import R2, AudioContent, Audio, ImageContent, ImageUrl
from .errors import UnsupportedFileTypeError
import fastpybase64 as base64
import mimetypes

class OpenRouterAttachmentBuilder:
    def __init__(self, r2_integration: R2):
        self.r2_integration = r2_integration

    async def __call__(self, mime_type: str, file_path: str):
        file_extension = mimetypes.guess_extension(mime_type)
        if not file_extension: return # TODO: Raise `InvalidFileExtensionError`

        if mime_type.startswith('audio/'):
            file_data = await self.r2_integration.get_file_data(path=file_path)

            if not file_data: return # TODO: Exception `EmptyFileDataError` here
            
            return AudioContent(
                input_audio=Audio(
                    format=file_extension.lstrip('.'),
                    data=base64.b64encode(file_data).decode('utf-8')
                )
            )

        elif mime_type.startswith('image/'):
            presigned_url = await self.r2_integration.generate_presigned_get_url(path=file_path)
            return ImageContent(image_url=ImageUrl(url=presigned_url))

        raise UnsupportedFileTypeError(file_type=mime_type)