from cecilia.builders import OpenRouterAttachmentBuilder
from cecilia.integrations.openrouter import AudioContent, ImageContent
import fastpybase64 as base64
import uuid

async def test_accepts_audio(mocker, file):
    mock_r2_integration = mocker.AsyncMock()
    gen_file = next(file(
        mime_type='audio/mpeg',
        type='mp3'
    ))
    gen_file.data = gen_file.stream.read()
    mock_r2_integration.get_file_data.return_value = gen_file.data
    gen_file.path = f'{gen_file.mime_type}/{uuid.uuid7()}'
    
    builder = OpenRouterAttachmentBuilder(r2_integration=mock_r2_integration)
    result = await builder(
        mime_type=gen_file.mime_type,
        file_path=gen_file.path
    )
    assert isinstance(result, AudioContent)
    assert result.input_audio.data == base64.b64encode(gen_file.data).decode('utf-8')
    mock_r2_integration.get_file_data.assert_called_once_with(path=gen_file.path)
    mock_r2_integration.generate_presigned_get_url.assert_not_called()

async def test_accepts_image(mocker, file):
    mock_r2_integration = mocker.AsyncMock()
    mock_r2_integration.generate_presigned_get_url.return_value = 'fake_giant_url_from_r2'
    gen_file = next(file(
        mime_type='image/png',
        type='png'
    ))
    gen_file.path = f'{gen_file.mime_type}/{uuid.uuid7()}'
    
    builder = OpenRouterAttachmentBuilder(r2_integration=mock_r2_integration)
    result = await builder(
        mime_type=gen_file.mime_type,
        file_path=gen_file.path
    )
    assert isinstance(result, ImageContent)
    assert result.image_url.url == 'fake_giant_url_from_r2'
    mock_r2_integration.generate_presigned_get_url.assert_called_once_with(path=gen_file.path)
    mock_r2_integration.get_file_data.assert_not_called()