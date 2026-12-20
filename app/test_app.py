from unittest.mock import patch
import app as app_module


def test_shorten_rejects_bad_url():
    client = app_module.app.test_client()
    resp = client.post("/shorten", json={"url": "not-a-url"})
    assert resp.status_code == 400


def test_shorten_ok():
    client = app_module.app.test_client()
    with patch.object(app_module, "r") as fake_redis:
        resp = client.post("/shorten", json={"url": "https://example.com"})
    assert resp.status_code == 201
    assert "code" in resp.get_json()
    fake_redis.set.assert_called_once()
