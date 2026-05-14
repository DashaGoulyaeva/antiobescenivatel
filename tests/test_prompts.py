from core.prompts import SYSTEM_PROMPT, build_user_message


def test_system_prompt_is_substantial():
    assert len(SYSTEM_PROMPT) > 200


def test_system_prompt_contains_format_sections():
    assert "Для портфолио" in SYSTEM_PROMPT
    assert "Для резюме" in SYSTEM_PROMPT
    assert "Чтобы не обесценивать" in SYSTEM_PROMPT


def test_build_user_message_plain_text():
    msg = build_user_message("я написала пуш для приложения", source="text")
    assert msg == "я написала пуш для приложения"
    assert "OCR" not in msg


def test_build_user_message_image_source_adds_note():
    msg = build_user_message("распознанный текст", source="image")
    assert "OCR" in msg
    assert "распознанный текст" in msg


def test_build_user_message_strips_whitespace():
    msg = build_user_message("  текст с пробелами   ", source="text")
    assert msg == "текст с пробелами"


def test_build_user_message_image_has_two_parts():
    msg = build_user_message("что-то", source="image")
    parts = msg.split("\n\n")
    assert len(parts) == 2
