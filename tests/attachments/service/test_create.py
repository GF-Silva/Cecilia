from cecilia.core import exceptions
from cecilia.services import AttachmentService
import pytest
from cecilia.models.tables import Attachment

# TODO: Otimizar a criacao do service
def test_create_success(mocker, attachment_create, attachment, message):
    # Generations
    gen_attachment = attachment(id=1, message_id=1)
    gen_message = message()
    gen_attachment_create = attachment_create()

    # Mocks
    mock_attachment_repo = mocker.MagicMock()

    # Return values
    mock_attachment_repo.create.return_value = gen_attachment

    # Creating instances
    attachment_service = AttachmentService(
        attachment_repository=mock_attachment_repo
    )

    result = attachment_service.create(attachment=gen_attachment_create, is_user=gen_message.is_user)
    assert isinstance(result, Attachment)
    assert result == gen_attachment
    mock_attachment_repo.create.assert_called_once_with(gen_attachment_create)

def test_create_rejects_create_to_assistant_messages(mocker, attachment_create, attachment, message):
    # Generations
    gen_message = message(is_user=False)
    gen_attachment_create = attachment_create()

    # Mocks
    mock_attachment_repo = mocker.MagicMock()

    # Creating instances
    attachment_service = AttachmentService(
        attachment_repository=mock_attachment_repo
    )

    with pytest.raises(exceptions.RuleError):
        attachment_service.create(attachment=gen_attachment_create, is_user=gen_message.is_user)
    
    mock_attachment_repo.create.assert_not_called()

def test_create_list_success(mocker, attachment_create, attachment, message):
    # Generations
    gen_message = message()
    gen_attachments = [
        attachment(id=1, message_id=gen_message.id),
        attachment(id=2, message_id=gen_message.id),
        attachment(id=3, message_id=gen_message.id)
    ]

    gen_attachments_create = [
        attachment_create(message_id=gen_message.id),
        attachment_create(message_id=gen_message.id),
        attachment_create(message_id=gen_message.id)
    ]

    # Mocks 
    mock_attachment_repo = mocker.MagicMock()

    # Return values
    mock_attachment_repo.create_list.return_value = gen_attachments

    # Creating instances
    attachment_service = AttachmentService(
        attachment_repository=mock_attachment_repo
    )

    result = attachment_service.create_list(attachments=gen_attachments_create, is_user=gen_message.is_user)
    assert isinstance(result, list)
    assert all(isinstance(attachment, Attachment) for attachment in result)
    assert result == gen_attachments
    mock_attachment_repo.create_list.assert_called_once_with(gen_attachments_create)

def test_create_list_rejects_all_if_create_to_assistant_messages(mocker, attachment_create, message):
    # Generations
    gen_message = message(is_user=False)

    gen_attachments_create = [
        attachment_create(message_id=gen_message.id),
        attachment_create(message_id=gen_message.id),
        attachment_create(message_id=gen_message.id)
    ]

    # Mocks 
    mock_attachment_repo = mocker.MagicMock()

    # Creating instances
    attachment_service = AttachmentService(
        attachment_repository=mock_attachment_repo
    )

    with pytest.raises(exceptions.RuleError):
        attachment_service.create_list(attachments=gen_attachments_create, is_user=False)
        
    mock_attachment_repo.create_list.assert_not_called()
