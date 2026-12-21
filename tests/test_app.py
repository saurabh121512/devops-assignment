from app.main import app

def test_health():
    r = app.test_client().get("/health")
    assert r.status_code == 200
    assert r.json == {"status": "ok"}

def test_message_from_env(monkeypatch):
    monkeypatch.setenv("APP_MESSAGE", "hi")
    assert app.test_client().get("/").json == {"message": "hi"}
