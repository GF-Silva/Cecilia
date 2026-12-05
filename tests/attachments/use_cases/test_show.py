from cecilia.models import AttachmentPublic
from cecilia.core.exceptions import SimulatedError
import pytest

def test_access_success(attachment_show_use_case):
    show_use_case = attachment_show_use_case()
    show_use_case.attachment_show_facade.return_value = show_use_case.gen_attachment
    result = show_use_case.show_use_case(show_use_case.payload)
    assert result == show_use_case.gen_attachment_public
    assert isinstance(result, AttachmentPublic)
    show_use_case.attachment_show_facade.assert_called_once_with(
        chat_id=show_use_case.gen_chat.id,
        message_id=show_use_case.gen_message.id,
        user_id=show_use_case.gen_chat.user_id,
        attachment_id=show_use_case.gen_attachment.id
    )

def test_access_stops_if_facade_error(attachment_show_use_case):
    show_use_case=attachment_show_use_case()
    show_use_case.attachment_show_facade.side_effect = SimulatedError()

    with pytest.raises(SimulatedError):
        show_use_case.show_use_case(show_use_case.payload)

    show_use_case.attachment_show_facade.assert_called_once_with(
        chat_id=show_use_case.gen_chat.id,
        message_id=show_use_case.gen_message.id,
        user_id=show_use_case.gen_chat.user_id,
        attachment_id=show_use_case.gen_attachment.id
    )
