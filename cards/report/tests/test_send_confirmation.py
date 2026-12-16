from pathlib import Path

import pytest
import supabase

import api
from models import InsertLeadNotification

TEMPLATES = Path(__file__).parent.parent / "templates"


@pytest.fixture
def sent(monkeypatch):
    """Run send_confirmation offline and capture what it hands to Mailjet."""
    messages = []
    monkeypatch.setenv("WEBHOOK_SECRET", "s3cret")
    monkeypatch.setenv("SUPABASE_URL", "https://example.supabase.co")
    monkeypatch.setenv("SUPABASE_SERVICE_ROLE_KEY", "key")
    monkeypatch.setattr(api, "EMAIL_TEXT_PATH", TEMPLATES / "email_template.txt")
    monkeypatch.setattr(api, "EMAIL_HTML_PATH", TEMPLATES / "email_template.html")
    monkeypatch.setattr(supabase, "create_client", lambda url, key: None)
    monkeypatch.setattr(api, "send_mailjet", lambda msgs: messages.extend(msgs) or {})
    return messages


def notify(campaign=None):
    return InsertLeadNotification.model_validate({
        "type": "INSERT",
        "table": "leads",
        "schema": "public",
        "record": {"name": "Ann", "email": "ann@example.com", "lid": "abc123", "campaign": campaign},
        "old_record": None,
    })


def test_report_email_bccs_team(sent, monkeypatch):
    monkeypatch.setattr(api, "check_email_rate_limit", lambda client, email, lid: None)
    api.send_confirmation(notify(), x_webhook_secret="s3cret")
    [msg] = sent
    assert msg["To"] == [{"Email": "ann@example.com", "Name": "Ann"}]
    assert msg["Bcc"] == [{"Email": api.NOTIFY_EMAIL}]
    assert "/cards/report/abc123" in msg["TextPart"]


def test_over_limit_report_email_bccs_team(sent, monkeypatch):
    monkeypatch.setattr(api, "check_email_rate_limit", lambda client, email, lid: "prior9")
    api.send_confirmation(notify(), x_webhook_secret="s3cret")
    [msg] = sent
    assert msg["Bcc"] == [{"Email": api.NOTIFY_EMAIL}]
    assert "/cards/report/prior9" in msg["TextPart"]
