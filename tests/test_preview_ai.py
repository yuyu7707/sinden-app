"""見た目の確認用の仮の AI（SINDEN_FAKE_AI=1）。開発サーバー専用で、本番では使えない"""

import pytest

from sinden import create_app
from sinden.services import ai, preview_ai

BASE = {
    "TESTING": True,
    "SQLALCHEMY_DATABASE_URI": "sqlite:///:memory:",
    "RATELIMIT_ENABLED": False,
}


def test_preview_ai_is_used_in_debug_with_the_env_var(monkeypatch):
    monkeypatch.setenv("SINDEN_FAKE_AI", "1")
    app = create_app({**BASE, "DEBUG": True})
    assert app.extensions["ai"] is preview_ai
    # 何度でも試せるように、無料の回数が増えている
    assert app.config["MIRROR_FREE_PER_MONTH"] > 100


def test_preview_ai_is_not_used_without_the_env_var(monkeypatch):
    monkeypatch.delenv("SINDEN_FAKE_AI", raising=False)
    app = create_app({**BASE, "DEBUG": True})
    assert app.extensions["ai"] is ai
    assert app.config["MIRROR_FREE_PER_MONTH"] == 1


def test_preview_ai_refuses_to_start_outside_debug(monkeypatch):
    monkeypatch.setenv("SINDEN_FAKE_AI", "1")
    with pytest.raises(RuntimeError, match="SINDEN_FAKE_AI"):
        create_app({**BASE, "TESTING": False, "DEBUG": False, "SECRET_KEY": "x" * 32})


def test_preview_ai_gives_a_mirror_and_a_lamp_without_the_real_api():
    r = preview_ai.reflect("遅くて不安だった")
    assert "遅くて不安だった" in r.mirror
    assert r.lamp and not r.danger


def test_preview_ai_does_not_override_a_given_service(monkeypatch):
    monkeypatch.setenv("SINDEN_FAKE_AI", "1")
    sentinel = object()
    app = create_app({**BASE, "AI_SERVICE": sentinel})
    assert app.extensions["ai"] is sentinel
