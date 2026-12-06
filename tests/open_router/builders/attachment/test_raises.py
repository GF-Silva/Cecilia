from cecilia.builders import OpenRouterAttachmentBuilder, UnsupportedFileTypeError
import pytest

async def test_raises_format_not_accepted(mocker):
    mock_r2_integration = mocker.AsyncMock()

    builder = OpenRouterAttachmentBuilder(r2_integration=mock_r2_integration)

    with pytest.raises(UnsupportedFileTypeError):
        await builder(
            mime_type='application/json',
            file_path='application/json/fake-path'
        )
    
    mock_r2_integration.generate_presigned_get_url.assert_not_called()
    mock_r2_integration.get_file_data.assert_not_called()