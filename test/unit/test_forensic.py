"""Unit tests for forensic audit log model and options in wElasticsearch."""

import pytest
from unittest.mock import MagicMock, patch
from wElasticsearch import WElasticsearch, ForensicModel


def test_forensic_model_fields():
    fm = ForensicModel(
        table_name="logs",
        action="INDEX",
        before=None,
        after='{"id": "doc123", "msg": "test"}',
        created_at="2026-09-28T08:00:00Z",
    )
    assert fm.__tablename__ == "_forensic_audit_log"
    assert fm.table_name == "logs"
    assert fm.action == "INDEX"


@patch("wElasticsearch.core.repository.ConnectionManager")
@patch("wElasticsearch.core.repository.IndexManager")
def test_welasticsearch_forensic_mode(mock_im, mock_cm):
    client = WElasticsearch(hosts="http://localhost:9200", forensic=True)
    assert client.forensic is True

    client_disabled = WElasticsearch(hosts="http://localhost:9200", forensic=False)
    assert client_disabled.forensic is False
