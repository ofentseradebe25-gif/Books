import pytest


@pytest.fixture
def client(tmp_path, monkeypatch):
    monkeypatch.setenv("HYMNBOOK_DB", str(tmp_path / "test.db"))
    import init_db
    init_db.main()
    from app import app
    app.config["TESTING"] = True
    return app.test_client()


def test_home_lists_hymns(client):
    r = client.get("/")
    assert r.status_code == 200
    assert b"O for a thousand tongues to sing" in r.data


def test_search_by_number(client):
    r = client.get("/?q=2")
    assert b"Love divine" in r.data


def test_hymn_page(client):
    assert client.get("/hymn/1").status_code == 200


def test_missing_hymn_is_404(client):
    assert client.get("/hymn/999").status_code == 404


def test_health(client):
    assert client.get("/health").get_json() == {"status": "ok"}
